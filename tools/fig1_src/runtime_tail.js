  // ---- exact data at a position of the cycle ----
  // phases: 0 vacuum · 1 sources placed, m = 0.5 ground state · 2 formation ramp · 3 m = 4 ground state (the quench starts
  // here, not from the end of the ramp) · 4 breaking quench · 5 quench end held · 6 sources removed
  const phaseOf = (u) => (u < C.INS0 ? 0 : u < C.UR0 ? 1 : u <= C.UR1 ? 2 : u < C.UQ0 ? 3 : u <= C.UQ1 ? 4 : u < C.WD0 ? 5 : 6);
  const CHAPTER = [0, 1, 2, 2, 3, 3, 4];
  const mOf = (u) => (u < C.UR0 ? 0.5 : u <= C.UR1 ? 0.5 + 3.5 * ((u - C.UR0) / (C.UR1 - C.UR0)) : u < C.UQ0 ? 4 : 0.5);
  const D = { conn: 0, f1: 0, f2: 0, f0: 0, tau: 0 };
  const dataAt = (u, out) => {
    if (u < C.INS1 || u > C.WD0) return null;
    let d, t;
    if (u <= C.UR1) { d = RT.r; t = Math.max(0, (4 * (u - C.UR0)) / (C.UR1 - C.UR0)); }
    else { d = RT.q; t = u < C.UQ0 ? 0 : Math.min(2, (2 * (u - C.UQ0)) / (C.UQ1 - C.UQ0)); }
    const n = d.conn.length, x = Math.min(t / 0.025, n - 1.0001), i = Math.floor(x), w = x - i;
    const g = (a) => a[i] * (1 - w) + a[i + 1] * w;
    const o = out || D;
    o.conn = g(d.conn); o.f1 = g(d.f1); o.f2 = g(d.f2); o.f0 = g(d.f0); o.tau = g(d.tau);
    return o;
  };
  const tOf = (u, ph) => (ph === 2 ? Math.max(0, (4 * (u - C.UR0)) / (C.UR1 - C.UR0)) : ph === 4 ? (2 * (u - C.UQ0)) / (C.UQ1 - C.UQ0) : ph === 5 ? 2 : null);
  const stepAt = (u) => { let k = 0; for (let i = 0; i < C.STEPS.length; i++) { if (u >= C.STEPS[i][1]) k = i; else break; } return k; };
  const drawnAt = (u) => { let c = null; for (const k of C.DRAWN) { if (u >= k[0]) c = k[1]; else break; } return c; };

  const tube = $('f1-tube');
  let u = 0;
  // playback speed per position in the cycle: slower where many things change at once, so every transition stays legible
  const SPEED = __SPEED__;
  const spd = (x) => { const n = SPEED.length, p = (((x % 1) + 1) % 1) * n, i = Math.floor(p) % n, f = p - Math.floor(p);
    return SPEED[i] + (SPEED[(i + 1) % n] - SPEED[i]) * f; };
  const S = { u: 0, phase: 0, chapter: 0, step: 0, t: null, m: 0.5, d: null, drawn: null, playing: false };
  const render = (uu) => {
    u = ((uu % 1) + 1) % 1;
    for (const t of tracks) { sample(t, u); apply(t); }
    if (olDirty) { olDirty = false; drawOutlines(); }
    const ph = phaseOf(u), d = dataAt(u);
    // the glow of the corridor follows the exact connection probability
    const to = (0.15 + 0.85 * (d ? d.conn : 0)).toFixed(3);
    if (tube && tube.style.opacity !== to) tube.style.opacity = to;
    S.u = u; S.phase = ph; S.chapter = CHAPTER[ph]; S.t = tOf(u, ph); S.m = mOf(u); S.d = d; S.drawn = drawnAt(u); S.step = stepAt(u);
    if (svg.f1Out) svg.f1Out(S);
  };

  const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let playing = false, visible = true, hold = false, last = null;
  const setPlaying = (p) => {
    playing = p; last = null; S.playing = p;
    svg.classList.toggle('is-paused', !p);
    if (svg.f1State) svg.f1State(p);
  };
  const frame = (ts) => {
    if (playing && visible && !hold) {
      if (last !== null) render(u + (Math.min(0.1, (ts - last) / 1000) / C.CYCLE) * spd(u));
      last = ts;
    } else last = null;
    requestAnimationFrame(frame);
  };
  render(reduce ? C.USTATIC : 0);
  svg.f1Seek = (x) => { setPlaying(false); render(x); };       // show a moment, paused
  svg.f1Render = (x) => render(x);                            // show a moment, playback state untouched
  svg.f1Play = (p) => setPlaying(!!p);
  svg.f1Hold = (h) => { hold = !!h; last = null; };           // while the playhead is dragged
  svg.f1U = () => u;
  svg.f1Playing = () => playing;
  svg.f1Data = (x, out) => dataAt(x, out);
  svg.f1Meta = { C, phaseOf, mOf, tOf, drawnAt, stepAt, CHAPTER, reduce };
  requestAnimationFrame(frame);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver((es) => { for (const e of es) visible = e.isIntersecting; }, { threshold: 0.02 }).observe(svg);
  }
})();
