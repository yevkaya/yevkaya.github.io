const $ = (id) => document.getElementById(id);
  const ease = (x) => 0.5 - 0.5 * Math.cos(Math.PI * x);
  // Allocation-free sampling: each track keeps its value buffer, the last applied value and its current segment.
  const tracks = [];
  for (const t of RAW) {
    if (t.t === 'bi' || t.t === 'bw') {
      const n = t.k[0].length - 1;
      tracks.push({ el: null, type: t.t, s: t.s, k: t.k, e: t.e !== 0, v: new Float64Array(n), pv: new Float64Array(n).fill(NaN), seg: 0 });
      continue;
    }
    const el = $(t.id);
    if (!el) continue;
    const n = t.k[0].length - 1;
    const tr = { el, type: t.t, k: t.k, e: t.e !== 0, v: new Float64Array(n), pv: new Float64Array(n).fill(NaN), seg: 0, hidden: false };
    if (t.t === 'ln') tr.paths = Array.from(el.querySelectorAll('path'));
    if (t.t === 'occ') { tr.fill = el.querySelector('.f1-sf'); tr.halo = el.querySelector('.f1-sh'); }
    if (t.t === 'burst') tr.circles = el.tagName.toLowerCase() === 'g' ? Array.from(el.querySelectorAll('circle')) : [el];
    tracks.push(tr);
  }
  const sample = (t, u) => {
    const k = t.k, v = t.v, n = v.length, last = k.length - 1;
    if (u <= k[0][0]) { for (let j = 0; j < n; j++) v[j] = k[0][j + 1]; return; }
    let i = t.seg;
    if (i >= last || u < k[i][0]) i = 0;
    while (i < last && u > k[i + 1][0]) i++;
    t.seg = i;
    if (i >= last) { for (let j = 0; j < n; j++) v[j] = k[last][j + 1]; return; }
    const a = k[i], b = k[i + 1], span = b[0] - a[0];
    let p = span > 0 ? (u - a[0]) / span : 1;
    if (t.e) p = ease(p);
    for (let j = 0; j < n; j++) v[j] = a[j + 1] + (b[j + 1] - a[j + 1]) * p;
  };
  const changed = (t, eps) => {
    const v = t.v, pv = t.pv; let c = false;
    for (let j = 0; j < v.length; j++) if (!(Math.abs(v[j] - pv[j]) <= eps)) c = true;
    if (c) pv.set(v);
    return c;
  };
  const show = (t, on) => { if (on === t.hidden) { t.el.style.visibility = on ? '' : 'hidden'; t.hidden = !on; } };
  const apply = (t) => {
    const v = t.v;
    switch (t.type) {
      case 'op':
        if (!changed(t, 0.002)) return;
        if (v[0] < 0.003) show(t, false); else { show(t, true); t.el.style.opacity = v[0].toFixed(3); }
        break;
      case 'occ': {
        if (!changed(t, 0.002)) return;
        const o = Math.max(0, Math.min(2, v[0]));
        t.fill.style.opacity = (o <= 1 ? o : 1 - 0.45 * (o - 1)).toFixed(3);
        t.halo.style.opacity = Math.max(0, o - 1).toFixed(3);
        break;
      }
      case 'ln': {
        if (!changed(t, 0.01)) return;
        const d = 'M' + v[0].toFixed(2) + ' ' + v[1].toFixed(2) + 'L' + v[2].toFixed(2) + ' ' + v[3].toFixed(2);
        for (const p of t.paths) p.setAttribute('d', d);
        break;
      }
      case 'tr':
        if (!changed(t, 0.01)) return;
        t.el.setAttribute('transform', 'translate(' + v[0].toFixed(2) + ' ' + v[1].toFixed(2) + ')');
        break;
      case 'burst':
        if (!changed(t, 0.003)) return;
        if (v[1] < 0.003) show(t, false);
        else { show(t, true); const r = v[0].toFixed(2); for (const c of t.circles) c.setAttribute('r', r); t.el.style.opacity = v[1].toFixed(3); }
        break;
      case 'bi':
        if (!changed(t, 1e-4)) return;
        bp[t.s] = v[0]; bq[t.s] = v[1]; olDirty = true;
        break;
      case 'bw':
        if (!changed(t, 1e-4)) return;
        bw[t.s] = v[0]; olDirty = true;
        break;
    }
  };

  // Colour-singlet outlines (mirrors ol_loops / ol_d in tools/fig1.py): a Gaussian convolution field along the visible
  // half-segments, sampled on a fixed lattice, contoured by marching squares; recomputed only on frames where a
  // half-segment moves or fades.
  const BG = C.BG, NBS = BG.length;
  const bp = new Float64Array(NBS), bq = new Float64Array(NBS), bw = new Float64Array(NBS);
  const SIG = C.SIG, LEV = C.LEV, GR = C.GRID, GX0 = C.GX0, GY0 = C.GY0, GNX = C.GNX, GNY = C.GNY;
  const REACH = 3 * SIG, R2 = REACH * REACH, S2 = SIG * SIG, SQ = (Math.sqrt(Math.PI) * SIG) / 2, STEP2 = C.STEP * C.STEP;
  const FLD = new Float32Array(GNX * GNY);
  const NE = 2 * GNX * GNY;
  const PX = new Float32Array(NE), PY = new Float32Array(NE), NA = new Int32Array(NE), NBR = new Int32Array(NE);
  const EG = new Uint32Array(NE), VIS = new Uint32Array(NE);
  const touched = [], act = [], lx = [], ly = [];
  // each half-segment keeps its own (unweighted) field patch; it is recomputed only when the segment moves
  const CW = 64, PATCH = BG.map(() => ({ arr: new Float32Array(CW * CW), ax: NaN, ay: NaN, bx: NaN, by: NaN, i0: 0, j0: 0, ni: 0, nj: 0 }));
  const patch = (s, ax, ay, bx, by) => {
    const c = PATCH[s];
    if (c.ax === ax && c.ay === ay && c.bx === bx && c.by === by) return c;
    c.ax = ax; c.ay = ay; c.bx = bx; c.by = by;
    const L = Math.hypot(bx - ax, by - ay), ux = (bx - ax) / L, uy = (by - ay) / L;
    c.i0 = Math.max(0, Math.floor((Math.min(ax, bx) - REACH - GX0) / GR)); const i1 = Math.min(GNX - 1, Math.ceil((Math.max(ax, bx) + REACH - GX0) / GR));
    c.j0 = Math.max(0, Math.floor((Math.min(ay, by) - REACH - GY0) / GR)); const j1 = Math.min(GNY - 1, Math.ceil((Math.max(ay, by) + REACH - GY0) / GR));
    c.ni = Math.min(CW, i1 - c.i0 + 1); c.nj = Math.min(CW, j1 - c.j0 + 1);
    const arr = c.arr;
    for (let jj = 0; jj < c.nj; jj++) {
      const dy = GY0 + (c.j0 + jj) * GR - ay, row = jj * CW;
      for (let ii = 0; ii < c.ni; ii++) {
        const dx = GX0 + (c.i0 + ii) * GR - ax, t = dx * ux + dy * uy, h = dx * uy - dy * ux;
        arr[row + ii] = h * h > R2 || t < -REACH || t > L + REACH ? 0 : gau((h * h) / S2) * (erf((L - t) / SIG) + erf(t / SIG));
      }
    }
    return c;
  };
  let gen = 0, olDirty = true;
  const olG = $('f1-ol-g'), olP = $('f1-ol-p');
  // erf and the Gaussian are read from tables (linear interpolation, error < 1e-5): the field costs a few lookups per sample
  const TN = 512, ERF_X = 3.5, ERF_T = new Float32Array(Math.ceil(ERF_X * TN) + 2), GAU_T = new Float32Array(9 * TN + 2);
  for (let k = 0; k < ERF_T.length; k++) {
    const x = k / TN, t = 1 / (1 + 0.3275911 * x);
    ERF_T[k] = 1 - ((((1.061405429 * t - 1.453152027) * t + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x);
  }
  for (let k = 0; k < GAU_T.length; k++) GAU_T[k] = Math.exp(-k / TN);
  const erf = (x) => {
    const a = (x < 0 ? -x : x) * TN;
    if (a >= ERF_X * TN) return x < 0 ? -1 : 1;
    const k = a | 0, f = a - k, y = ERF_T[k] + (ERF_T[k + 1] - ERF_T[k]) * f;
    return x < 0 ? -y : y;
  };
  const gau = (z) => { const a = z * TN, k = a | 0, f = a - k; return GAU_T[k] + (GAU_T[k + 1] - GAU_T[k]) * f; };
  const ept = (e) => {
    if (EG[e] === gen) return;
    EG[e] = gen; NA[e] = -1; NBR[e] = -1; touched.push(e);
    const ij = e >> 1, i = ij % GNX, j = (ij - i) / GNX;
    if ((e & 1) === 0) { const a = FLD[ij], b = FLD[ij + 1]; PX[e] = GX0 + (i + (LEV - a) / (b - a)) * GR; PY[e] = GY0 + j * GR; }
    else { const a = FLD[ij], b = FLD[ij + GNX]; PX[e] = GX0 + i * GR; PY[e] = GY0 + (j + (LEV - a) / (b - a)) * GR; }
  };
  const lk = (a, b) => {
    ept(a); ept(b);
    if (NA[a] < 0) NA[a] = b; else NBR[a] = b;
    if (NA[b] < 0) NA[b] = a; else NBR[b] = a;
  };
  const loopPath = () => {
    const n0 = lx.length;
    let area = 0;
    for (let k = 0; k < n0; k++) { const k1 = (k + 1) % n0; area += lx[k] * ly[k1] - lx[k1] * ly[k]; }
    if (area < 0) { lx.reverse(); ly.reverse(); }
    let k0 = 0, best = Infinity;
    for (let k = 0; k < n0; k++) { const s = 0.8 * lx[k] + 0.6 * ly[k]; if (s < best) { best = s; k0 = k; } }
    const xs = [lx[k0]], ys = [ly[k0]];
    for (let m = 1; m < n0; m++) {
      const k = (k0 + m) % n0, dx = lx[k] - xs[xs.length - 1], dy = ly[k] - ys[ys.length - 1];
      if (dx * dx + dy * dy >= 0.0625) { xs.push(lx[k]); ys.push(ly[k]); }
    }
    const n = xs.length;
    if (n < 3) return '';
    const r1 = (x) => Math.round(x * 10) / 10;
    let d = 'M' + r1((xs[n - 1] + xs[0]) / 2) + ' ' + r1((ys[n - 1] + ys[0]) / 2);
    for (let k = 0; k < n; k++) {
      const k1 = k + 1 < n ? k + 1 : 0;
      d += 'Q' + r1(xs[k]) + ' ' + r1(ys[k]) + ' ' + r1((xs[k] + xs[k1]) / 2) + ' ' + r1((ys[k] + ys[k1]) / 2);
    }
    return d + 'Z';
  };
  const drawOutlines = () => {
    act.length = 0;
    let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    for (let s = 0; s < NBS; s++) {
      const w = bw[s], p = bp[s], q = bq[s];
      if (w < 0.004 || q - p < 1e-4) continue;
      const g = BG[s];
      const ax = g[0] + (g[2] - g[0]) * p, ay = g[1] + (g[3] - g[1]) * p, bx = g[0] + (g[2] - g[0]) * q, by = g[1] + (g[3] - g[1]) * q;
      act.push(ax, ay, bx, by, w, s);
      x0 = Math.min(x0, ax, bx); x1 = Math.max(x1, ax, bx); y0 = Math.min(y0, ay, by); y1 = Math.max(y1, ay, by);
    }
    let d = '';
    if (act.length) {
      gen += 1; touched.length = 0;
      const i0 = Math.max(0, Math.floor((x0 - REACH - GX0) / GR)), i1 = Math.min(GNX - 1, Math.ceil((x1 + REACH - GX0) / GR));
      const j0 = Math.max(0, Math.floor((y0 - REACH - GY0) / GR)), j1 = Math.min(GNY - 1, Math.ceil((y1 + REACH - GY0) / GR));
      for (let j = j0; j <= j1; j++) FLD.fill(0, j * GNX + i0, j * GNX + i1 + 1);
      for (let k = 0; k < act.length; k += 6) {
        const c = patch(act[k + 5], act[k], act[k + 1], act[k + 2], act[k + 3]), w = act[k + 4] * SQ, arr = c.arr;
        for (let jj = 0; jj < c.nj; jj++) {
          const row = (c.j0 + jj) * GNX + c.i0, prow = jj * CW;
          for (let ii = 0; ii < c.ni; ii++) FLD[row + ii] += w * arr[prow + ii];
        }
      }
      for (let j = j0; j < j1; j++) {
        for (let i = i0; i < i1; i++) {
          const o = j * GNX + i, v0 = FLD[o], v1 = FLD[o + 1], v2 = FLD[o + GNX + 1], v3 = FLD[o + GNX];
          const c = (v0 > LEV ? 1 : 0) | (v1 > LEV ? 2 : 0) | (v2 > LEV ? 4 : 0) | (v3 > LEV ? 8 : 0);
          if (c === 0 || c === 15) continue;
          const e0 = 2 * o, e1 = 2 * (o + 1) + 1, e2 = 2 * (o + GNX), e3 = 2 * o + 1;
          switch (c) {
            case 1: case 14: lk(e3, e0); break;
            case 2: case 13: lk(e0, e1); break;
            case 3: case 12: lk(e3, e1); break;
            case 4: case 11: lk(e1, e2); break;
            case 6: case 9: lk(e0, e2); break;
            case 7: case 8: lk(e3, e2); break;
            case 5: if ((v0 + v1 + v2 + v3) / 4 > LEV) { lk(e0, e1); lk(e2, e3); } else { lk(e3, e0); lk(e1, e2); } break;
            case 10: if ((v0 + v1 + v2 + v3) / 4 > LEV) { lk(e3, e0); lk(e1, e2); } else { lk(e0, e1); lk(e2, e3); } break;
          }
        }
      }
      for (const e of touched) {
        if (VIS[e] === gen) continue;
        lx.length = 0; ly.length = 0;
        let prev = -1, cur = e;
        while (cur >= 0 && VIS[cur] !== gen) {
          VIS[cur] = gen; lx.push(PX[cur]); ly.push(PY[cur]);
          const nx = NA[cur] !== prev ? NA[cur] : NBR[cur];
          prev = cur; cur = nx;
        }
        d += loopPath();
      }
    }
    olG.setAttribute('d', d); olP.setAttribute('d', d);
  };
