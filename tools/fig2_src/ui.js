/* Fig. 2: compact card (the dictionary in one picture) and the detailed view that opens out of it:
   six entries of the dictionary, each with one parameter that the explorer sweeps and the reader can drag. */
(function () {
  var card = document.getElementById('f2x'), ov = document.getElementById('f2d');
  if (!card || !ov) return;
  document.body.appendChild(ov);                        // out of every transformed or size-contained ancestor
  var SPEC = __SPEC__, RT = __RT6__, K = __K__;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var LANG = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase(), LOC = (__I18N__)[LANG] || null;
  var q = function (s) { return ov.querySelector(s); }, qa = function (s) { return [].slice.call(ov.querySelectorAll(s)); };
  var R = function (el) { return el.getBoundingClientRect(); };

  /* ---------- card header: title, subtitle and the Details button on one line where they fit ---------- */
  var hd = card.querySelector('.diagram-header'), hdW = -1;
  var fitHead = function (force) {
    if (!hd) return;
    var w = hd.clientWidth; if (!force && w === hdW) return; hdW = w;
    hd.classList.remove('is-stack'); hd.classList.add('is-row');
    if (hd.scrollWidth > hd.clientWidth + 0.5) { hd.classList.remove('is-row'); hd.classList.add('is-stack'); }
  };
  fitHead(true);
  if ('ResizeObserver' in window) new ResizeObserver(function () { requestAnimationFrame(function () { fitHead(false); }); }).observe(hd || card);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { fitHead(true); });

  /* ---------- texts (one place, for translation) ---------- */
  var EQ = '<span class="f2d-ar">⟷</span>';
  var CH = [
    { t: 'Coupling' + EQ + 'Curvature', rail: 'Coupling', x: '<i>λ</i>',
      sub: 'Planar Limit · <i>g</i><sub>s</sub> = <i>λ</i> / 4π<i>N</i> → 0',
      beats: [
        { at: 0, t: 'Weak Coupling', say: 'For <i>λ</i> ≪ 1 the gauge theory is computed with Feynman diagrams. In the bulk the string is as large as the curvature radius, <i>ℓ</i><sub>s</sub> / <i>R</i> = <i>λ</i><sup>−1/4</sup> &gt; 1: no geometry can be trusted.' },
        { at: 1, t: 'Neither Side Is Simple', say: 'Around <i>λ</i> ∼ 1 both expansions fail. Exact results here come from methods that hold at every coupling: supersymmetric localization and integrability.' },
        { at: 30, t: 'Classical Gravity', say: 'For <i>λ</i> ≫ 1 the string is far smaller than the curvature radius and moves like a point particle: classical supergravity on AdS<sub>5</sub> × S<sup>5</sup> computes the strongly coupled gauge theory, with corrections in powers of <i>λ</i><sup>−1/2</sup>.' }],
      tag: ['String Length', '<i>ℓ</i><sub>s</sub> / <i>R</i> = <i>λ</i><sup>−1/4</sup>', 'Drawn To Scale Against One AdS Radius'],
      nums: [['<i>λ</i>', ''], ['<i>R</i> / <i>ℓ</i><sub>s</sub>', ''], ['<i>α</i>′ / <i>R</i>²', '']] },
    { t: 'Energy' + EQ + 'Depth', rail: 'Depth', x: '<i>z</i> / <i>z</i><sub>0</sub>',
      sub: 'Pure AdS<sub>5</sub> · <i>ds</i>² = <i>R</i>²(<i>dz</i>² + <i>dx</i>²) / <i>z</i>²',
      beats: [
        { at: 0, t: 'Ultraviolet', say: 'Near the boundary the warp factor <i>R</i>/<i>z</i> is large: a bulk object of fixed proper size is a small, high-energy excitation of the gauge theory.' },
        { at: 0.9, t: 'Same Ball, Larger Image', say: 'The ball keeps its proper radius, 0.6 <i>R</i>, and covers the same few cells of the tiling at every depth. Its image on the boundary grows like <i>z</i>, its energy falls like 1/<i>z</i>.' },
        { at: 1.9, t: 'Infrared', say: 'Deep in the bulk lie long distances and low energies. The radial direction is the energy scale of the gauge theory: moving inward runs from the ultraviolet to the infrared.' }],
      tag: ['Energy Scale', '<i>μ</i> ∝ 1 / <i>z</i>', 'Every Cell Of The Tiling Has The Same Proper Size'],
      nums: [['<i>z</i> / <i>z</i><sub>0</sub>', ''], ['<i>μ</i> / <i>μ</i><sub>0</sub>', ''], ['Image / <i>z</i><sub>0</sub>', '']] },
    { t: 'Operator' + EQ + 'Field', rail: 'Fields', x: '<i>Δ</i>',
      sub: 'Scalar Field · <i>K</i><sub><i>Δ</i></sub> ∝ (<i>z</i> / (<i>z</i>² + <i>x</i>²))<sup><i>Δ</i></sup>',
      beats: [
        { at: 0, t: 'Alternative Quantization', say: 'For −4 ≤ <i>m</i>²<i>R</i>² &lt; −3 both falloffs of the field near the boundary are normalizable, and either one can act as the source: dimensions 1 ≤ <i>Δ</i> &lt; 2 are allowed, down to the unitarity bound <i>Δ</i> = 1.' },
        { at: 2, t: 'Above The BF Bound', say: 'In AdS a negative mass squared is stable down to the Breitenlohner–Freedman bound, <i>m</i>²<i>R</i>² = −4. The chiral primaries Tr&#8201;<i>X</i><sup><i>k</i></sup> have <i>Δ</i> = <i>k</i>; the lightest, <i>Δ</i> = 2, sits exactly on the bound.' },
        { at: 4, t: 'Marginal And Irrelevant', say: 'At <i>Δ</i> = 4 the field is massless, like the dilaton paired with Tr&#8201;<i>F</i>². The larger <i>Δ</i>, the more tightly the field hugs its source, and correlations fall off as 1/|<i>x</i>|<sup>2<i>Δ</i></sup>.' }],
      tag: ['Mass ⟷ Dimension', '<i>m</i>²<i>R</i>² = <i>Δ</i>(<i>Δ</i> − 4)', 'Level Spheres Of The Bulk-To-Boundary Propagator'],
      nums: [['<i>Δ</i>', ''], ['<i>m</i>²<i>R</i>²', ''], ['<i>ν</i> = |<i>Δ</i> − 2|', '']] },
    { t: 'Wilson Loop' + EQ + 'String', rail: 'Wilson Loops', x: '<i>λ</i>',
      sub: 'Circular Loop · Exact At Every <i>λ</i>, <i>N</i> → ∞',
      beats: [
        { at: 0, t: 'Rainbow Diagrams', say: 'At weak coupling the loop is dressed by gluon and scalar propagators that end on it. For the circle only the planar rainbow diagrams contribute: ⟨<i>W</i>⟩ = 1 + <i>λ</i>/8 + <i>λ</i>²/192 + …' },
        { at: 1, t: 'Summed To All Orders', say: 'The rainbows form a Gaussian matrix model, solved exactly: ⟨<i>W</i>⟩ = 2<i>I</i><sub>1</sub>(√<i>λ</i>) / √<i>λ</i>. On average its terms carry ⟨<i>n</i>⟩ propagators, about √<i>λ</i>/2 at large <i>λ</i>: diagrams with ever more chords fill the disc.' },
        { at: 30, t: 'The String Worldsheet', say: 'At strong coupling the loop bounds a string worldsheet, the hemisphere <i>x</i>² + <i>z</i>² = <i>a</i>². Its regularized area gives ⟨<i>W</i>⟩ ≈ e<sup>√<i>λ</i></sup>, the large-<i>λ</i> limit of the exact result.' }],
      tag: ['Circular Loop', '⟨<i>W</i>⟩ = 2<i>I</i><sub>1</sub>(√<i>λ</i>) / √<i>λ</i>', 'Chords: ⟨<i>n</i>⟩, The Mean Number Of Propagators'],
      nums: [['<i>λ</i>', ''], ['ln⟨<i>W</i>⟩', ''], ['⟨<i>n</i>⟩', '']] },
    { t: 'Temperature' + EQ + 'Horizon', rail: 'Temperature', x: '<i>T</i> / <i>T</i><sub>0</sub>',
      sub: 'Planar Black Brane · <i>f</i>(<i>z</i>) = 1 − <i>z</i>⁴ / <i>z</i><sub>h</sub>⁴',
      beats: [
        { at: 0, t: 'Hawking Temperature', say: 'At finite temperature the bulk ends on a planar horizon, and its Hawking temperature is the temperature of the gauge theory: <i>T</i> = 1/π<i>z</i><sub>h</sub>. The hotter the plasma, the closer the horizon comes to the boundary.' },
        { at: 1.4, t: 'Entropy Is Area', say: 'The entropy density is the horizon area per boundary volume over 4<i>G</i><sub>5</sub>: (<i>R</i>/<i>z</i><sub>h</sub>)³ / 4<i>G</i><sub>5</sub> = (π²/2)<i>N</i>²<i>T</i>³. The cells on the floor have a fixed proper size; as the horizon rises, more of them fit.' },
        { at: 2.2, t: 'Three Quarters', say: 'A free gas of the same fields has (2π²/3)<i>N</i>²<i>T</i>³: the strongly coupled plasma carries ¾ of it. Its shear viscosity is <i>η</i>/<i>s</i> = 1/4π, that of a nearly perfect fluid.' }],
      tag: ['Black Brane', '<i>T</i> = 1 / π<i>z</i><sub>h</sub>', '<i>s</i> = (π²/2)<i>N</i>²<i>T</i>³ · <i>η</i> / <i>s</i> = 1/4π'],
      nums: [['<i>T</i> / <i>T</i><sub>0</sub>', ''], ['<i>z</i><sub>h</sub> / <i>z</i><sub>h,0</sub>', ''], ['<i>s</i> / <i>N</i>²<i>T</i><sub>0</sub>³', '']] },
    { t: 'Entanglement' + EQ + 'Area', rail: 'Entanglement', x: '<i>ℓT</i>',
      sub: 'Strip Of Width <i>ℓ</i> · Black Brane At Temperature <i>T</i>',
      beats: [
        { at: 0, t: 'Small Region', say: 'A narrow strip probes short distances: its minimal surface stays near the boundary, where the geometry is pure AdS<sub>5</sub>. The temperature adds only Δ<i>S</i> ∝ <i>ℓ</i>², the first law of entanglement.' },
        { at: 0.15, t: 'Reaching The Horizon', say: 'As the strip widens, the surface reaches deeper, <i>z</i><sub>*</sub> → <i>z</i><sub>h</sub>. It never crosses the horizon: in a static black brane, minimal surfaces stay outside.' },
        { at: 0.6, t: 'Volume Law', say: 'A wide surface runs along the horizon and its area grows with the width: the part of <i>S</i><sub><i>A</i></sub> added by the temperature approaches the thermal entropy <i>s</i>&#8201;Vol(<i>A</i>).' }],
      tag: ['Ryu–Takayanagi', '<i>S</i><sub><i>A</i></sub> = Area(<i>γ</i><sub><i>A</i></sub>) / 4<i>G</i><sub>N</sub>', 'Exact Minimal Surface In The AdS<sub>5</sub> Black Brane'],
      nums: [['<i>ℓT</i>', ''], ['<i>z</i><sub>*</sub> / <i>z</i><sub>h</sub>', ''], ['Δ<i>S</i> / <i>s</i>&#8201;Vol', '']] }
  ];
  var TIP = [
    [['<i>ℓ</i><sub>s</sub> / <i>R</i>'], ['<i>R</i> / <i>ℓ</i><sub>s</sub>']],
    [['<i>μ</i> / <i>μ</i><sub>0</sub>'], ['Image / <i>z</i><sub>0</sub>']],
    [['<i>m</i>²<i>R</i>²'], ['<i>ν</i>']],
    [['Exact'], ['Weak · <i>λ</i>/8'], ['Strong']],
    [['Horizon'], ['Free Gas'], ['Ratio']],
    [['Δ<i>S</i> / <i>s</i>&#8201;Vol'], ['<i>z</i><sub>*</sub> / <i>z</i><sub>h</sub>']]
  ];
  var STEPF = 'Step {i} Of {n}';
  var TXT = { playing: 'Playing', paused: 'Paused', pause: 'Pause the explorer', play: 'Play the explorer' };
  var DEC = '.';
  if (LOC) {
    CH.forEach(function (c, i) { var L = LOC.CH[i]; c.t = L.t.replace('{EQ}', EQ); c.rail = L.rail; c.sub = L.sub; c.tag = L.tag;
      c.beats.forEach(function (b, j) { b.t = L.beats[j][0]; b.say = L.beats[j][1]; }); c.nums.forEach(function (n, j) { n[0] = L.nums[j]; }); });
    TIP = LOC.TIP; STEPF = LOC.STEPF; for (var tk in LOC.TXT) TXT[tk] = LOC.TXT[tk]; DEC = LOC.DEC || '.';
    // lettering inside the graphics (the page translation does not reach into SVG): each piece of text between the
    // italic symbols is translated on its own, so that the symbols keep their style; decimals take the sign of the page
    [card, ov].forEach(function (root) {
      [].forEach.call(root.querySelectorAll('svg text, svg tspan'), function (el) {
        [].forEach.call(el.childNodes, function (n) {
          if (n.nodeType !== 3) return;
          var k = n.nodeValue.trim();
          if (LOC.SVG && LOC.SVG[k]) n.nodeValue = n.nodeValue.replace(k, LOC.SVG[k]);
          if (DEC !== '.' && /\d\.\d/.test(n.nodeValue)) n.nodeValue = n.nodeValue.replace(/(\d)\.(\d)/g, '$1' + DEC + '$2');
        });
      });
    });
    // numbers that stand alone in the markup (axis ticks, plot limits) take the same decimal sign; everything that contains
    // a word is translated with the page
    if (DEC !== '.') [card, ov].forEach(function (root) {
      var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), n, list = [];
      while ((n = w.nextNode())) {
        var pe = n.parentNode;
        if (/\d\.\d/.test(n.nodeValue) && !/[A-Za-z\u00C0-\u024F]/.test(n.nodeValue) && !(pe.closest && pe.closest('svg, script, style, [data-v]'))) list.push(n);
      }
      list.forEach(function (n) { n.nodeValue = n.nodeValue.replace(/(\d)\.(\d)/g, '$1' + DEC + '$2'); });
    });
  }
  var nf = function (x, n) { var v = x.toFixed(n); return DEC === '.' ? v : v.replace('.', DEC); };
  var fl = function (l) { return l < 10 ? nf(l, 2) : l < 100 ? nf(l, 1) : nf(l, 0); };
  CH.forEach(function (c) { c.beats.forEach(function (b, j) { b.i = j + 1; b.n = c.beats.length; b.say = b.say.replace(/(<\/i>|<\/sub>|<\/sup>) = /g, '$1\u00a0=\u00a0').replace(/ %/g, '\u202f%'); }); });

  /* ---------- physics: the six plotted functions ---------- */
  var I1 = function (x) { var s = 0, t = x / 2, k = 0; while (true) { s += t; k++; t *= (x / 2) * (x / 2) / (k * (k + 1)); if (t < 1e-16 * s) return s; } };
  var lnW = function (l) { var x = Math.sqrt(l); return x === 0 ? 0 : Math.log(2 * I1(x) / x); };
  var I0 = function (x) { var s = 0, t = 1, k = 0; while (true) { s += t; k++; t *= (x / 2) * (x / 2) / (k * k); if (t < 1e-16 * s) return s; } };
  // mean number of propagators in the rainbow sum: <n> = lambda d ln<W>/d lambda = sqrt(l) I0 / (2 I1) - 1
  var nmean = function (l) { var x = Math.sqrt(l); return x < 1e-6 ? l / 8 : x * I0(x) / (2 * I1(x)) - 1; };
  var rtRow = function (lt) {         // interpolation in the table of exact strip surfaces (equal steps in lT)
    var L = RT.lt, a = (lt - L[0]) / (L[L.length - 1] - L[0]) * (L.length - 1);
    var i = Math.max(0, Math.min(L.length - 2, Math.floor(a))), w = Math.min(1, Math.max(0, a - i));
    return { i: i, w: w, q: RT.q[i] * (1 - w) + RT.q[i + 1] * w, r: RT.r[i] * (1 - w) + RT.r[i + 1] * w };
  };
  var FN = [
    function (l) { return Math.pow(l, -0.25); },
    function (z) { return 1 / z; },
    function (d) { return d * (d - 4); },
    lnW,
    function (t) { return Math.PI * Math.PI / 2 * t * t * t; },
    function (lt) { return rtRow(lt).r; }
  ];
  var Xs = function (c, p) { var x = SPEC[c].x; return x.log ? Math.log(p / x.lo) / Math.log(x.hi / x.lo) : (p - x.lo) / (x.hi - x.lo); };
  var Ps = function (c, s) { var x = SPEC[c].x; return x.log ? x.lo * Math.pow(x.hi / x.lo, s) : x.lo + (x.hi - x.lo) * s; };
  var Ys = function (c, y) { var o = SPEC[c].y; return o.log ? Math.log(y / o.lo) / Math.log(o.hi / o.lo) : (y - o.lo) / (o.hi - o.lo); };

  /* ---------- stage ---------- */
  var svg = q('.f2s-svg'), S = {};
  [].forEach.call(svg.querySelectorAll('[data-s]'), function (n) { S[n.getAttribute('data-s')] = n; });
  var chg = [].slice.call(svg.querySelectorAll('.f2s-ch'));
  var chords = []; for (var ci = 0; S['c4c' + ci]; ci++) chords.push(S['c4c' + ci]);
  var YB = K.YB, KX = K.KX, KY = K.KY, DV = K.DV, U0 = K.U0, U1 = K.U1, UC = K.UC, VC = K.VC;
  var P = function (u, v, w) { return [u + KX * v, YB - KY * v + w]; };
  var r1 = function (x) { return Math.round(x * 10) / 10; };
  var pd = function (a, close) { var s = ''; for (var i = 0; i < a.length; i++) s += (i ? 'L' : 'M') + r1(a[i][0]) + ' ' + r1(a[i][1]); return close ? s + 'Z' : s; };
  var set = function (n, k, v) { if (n && n['_' + k] !== v) { n['_' + k] = v; n.setAttribute(k, v); } };
  var setD = function (n, d) { set(n, 'd', d); };
  var setO = function (n, v) { if (n && n._o !== v) { n._o = v; n.style.opacity = v; } };     // style, so that it wins over the stylesheet
  var base = { D: K.DPURE, hor: 0 };
  var drawBase = function (D, hor, grid) {
    var y = YB + D, fr = P(U1, 0, 0), br = P(U1, DV, 0), bl = P(U0, DV, 0);
    var front = 'M' + U0 + ' ' + YB + 'H' + U1 + 'V' + r1(y) + 'H' + U0 + 'Z';
    setD(S.front, front); setD(S.frontT, front); setD(S.clipf, front);
    setO(S.front, (1 - hor).toFixed(3)); setO(S.frontT, hor.toFixed(3));
    setD(S.side, pd([fr, br, [br[0], br[1] + D], [fr[0], fr[1] + D]], true));
    setD(S.edges, 'M' + r1(fr[0]) + ' ' + r1(fr[1]) + 'V' + r1(fr[1] + D) + 'M' + r1(br[0]) + ' ' + r1(br[1]) + 'V' + r1(br[1] + D) + 'M' + U0 + ' ' + YB + 'V' + r1(y));
    set(S.edge1, 'stop-opacity', (0.3 * hor).toFixed(3));
    set(S.clipt, 'height', r1(D));
    setO(S.hor, hor.toFixed(3));
    if (hor > 0.001) {
      setD(S.heat, 'M' + U0 + ' ' + r1(y - 64) + 'H' + U1 + 'V' + r1(y) + 'H' + U0 + 'Z');
      setD(S.floor, pd([P(U0, 0, D), P(U1, 0, D), P(U1, DV, D), P(U0, DV, D)], true));
      setD(S.floorl, pd([P(U0, 0, D), P(U1, 0, D), P(U1, DV, D)]));
      var g = '', sp = grid * D;
      if (sp > 4) {
        for (var u = U0 + sp; u < U1 - 1; u += sp) { var a = P(u, 0, D), b = P(u, DV, D); g += 'M' + r1(a[0]) + ' ' + r1(a[1]) + 'L' + r1(b[0]) + ' ' + r1(b[1]); }
        for (var v = sp; v < DV - 1; v += sp) { var c = P(U0, v, D), e = P(U1, v, D); g += 'M' + r1(c[0]) + ' ' + r1(c[1]) + 'L' + r1(e[0]) + ' ' + r1(e[1]); }
      }
      setD(S.fgrid, g);
    }
    set(S.lbulk, 'x', U0 + 8); set(S.lbulk, 'y', r1(y - 10)); setO(S.lbulk, (1 - hor).toFixed(2));
    set(S.lhor, 'x', U1 - 8); set(S.lhor, 'y', r1(y - 10)); setO(S.lhor, hor.toFixed(2));
    setD(S.ax, 'M12 ' + YB + 'V' + r1(y - 4)); setD(S.axh, 'M8.5 ' + r1(y - 9) + 'L12 ' + r1(y - 2) + 'L15.5 ' + r1(y - 9));
    set(S.axz, 'y', r1(YB + D / 2)); set(S.axir, 'y', r1(y + 12));
  };
  // depth of the bulk drawn and presence of the horizon for each entry (01-04 pure AdS, 05-06 black brane)
  var target = function (c, p) { return c === 4 ? { D: 120 / p, hor: 1, g: 0.5 } : c === 5 ? { D: 100, hor: 1, g: 0.5 } : { D: K.DPURE, hor: 0, g: 0.5 }; };
  var GR = [1, 0, 0, 0, 1, 0.45];
  var drawCh = function (c, p, t) {
    var i, a, pts;
    if (c === 0) {
      var rho = 0.5 * Math.pow(p, -0.25), wc = K.Z1 * Math.cosh(rho), rr = K.Z1 * Math.sinh(rho);
      pts = [];
      for (i = 0; i <= 120; i++) {
        a = 2 * Math.PI * i / 120;
        var rq = rr * (1 + 0.1 * Math.sin(3 * a + 1.9 * t) + 0.06 * Math.sin(5 * a - 2.6 * t + 1) + 0.035 * Math.sin(8 * a + 3.3 * t));
        pts.push(P(UC + rq * Math.cos(a), VC, wc + rq * Math.sin(a)));
      }
      var dS = pd(pts, true); setD(S.c1s, dS); setD(S.c1g, dS);
      var cp = P(UC, VC, wc); set(S.c1p, 'cx', r1(cp[0])); set(S.c1p, 'cy', r1(cp[1]));
      set(S.c1p, 'r', r1(Math.max(0, Math.min(1, (14 - rr) / 9)) * 12));
      var lp = P(UC + rr * 0.72 + 7, VC, wc - rr * 0.72 - 3); set(S.c1l, 'x', r1(lp[0])); set(S.c1l, 'y', r1(lp[1]));
    } else if (c === 1) {
      var zc = 28 * p, cw = zc * Math.cosh(0.6), rb = zc * Math.sinh(0.6), cb = P(UC, VC, cw);
      [S.c2b, S.c2o].forEach(function (n) {
        set(n, 'cx', r1(cb[0])); set(n, 'cy', r1(cb[1])); set(n, 'rx', r1(1.1166 * rb)); set(n, 'ry', r1(rb));
        set(n, 'transform', 'rotate(-40.1 ' + r1(cb[0]) + ' ' + r1(cb[1]) + ')');
      });
      pts = []; for (i = 0; i <= 48; i++) { a = 2 * Math.PI * i / 48; pts.push(P(UC + rb * Math.cos(a), VC + rb * Math.sin(a), 0)); }
      setD(S.c2sh, pd(pts, true));
      var top = P(UC, VC, 0), bot = P(UC, VC, Math.max(0, cw - rb)); setD(S.c2d, 'M' + r1(top[0]) + ' ' + r1(top[1]) + 'V' + r1(bot[1]));
      set(S.c2l, 'x', r1(cb[0] + 1.12 * rb + 8)); set(S.c2l, 'y', r1(cb[1] + 4));
      var ep = P(UC + rb, VC - rb * 0.2, 0); set(S.c2e, 'x', r1(ep[0] + 7)); set(S.c2e, 'y', r1(ep[1] + 4));
    } else if (c === 2) {
      var x0 = P(UC, VC, 0), LV = [0.5, 0.22, 0.1, 0.045, 0.02], OP = [0.95, 0.75, 0.55, 0.38, 0.24], ak;
      for (i = 0; i < 5; i++) {
        ak = 23 * Math.pow(LV[i], -1 / p);
        set(S['c3r' + i], 'cy', r1(x0[1] + ak)); set(S['c3r' + i], 'r', r1(ak)); set(S['c3r' + i], 'stroke-opacity', OP[i]);
        set(S['c3f' + i], 'cy', r1(x0[1] + ak)); set(S['c3f' + i], 'r', r1(ak));
      }
      var BR = [0.5, 0.15, 0.04];
      for (i = 0; i < 3; i++) { var Rr = 10 * Math.pow(BR[i], -1 / (2 * p)); set(S['c3e' + i], 'rx', r1(1.0762 * Rr)); set(S['c3e' + i], 'ry', r1(0.2977 * Rr)); set(S['c3e' + i], 'stroke-opacity', [0.8, 0.5, 0.28][i]); }
      var a2 = 23 * Math.pow(LV[2], -1 / p);
      set(S.c3l, 'x', r1(Math.min(560, x0[0] + a2 * 0.94 + 8))); set(S.c3l, 'y', r1(Math.min(236, x0[1] + a2 + a2 * 0.34 + 4)));
    } else if (c === 3) {
      var sg = Math.max(0, Math.min(1, Math.log(Math.max(p, 1)) / Math.log(40)));
      setO(S.c4h, (0.07 + 0.93 * sg).toFixed(3));
      var nm = nmean(p);
      for (i = 0; i < chords.length; i++) setO(chords[i], (0.85 * Math.max(0, Math.min(1, nm - i))).toFixed(3));
    } else if (c === 4) {
      var Dh = 120 / p, hx = P(470, VC, 0), hb = P(470, VC, Dh);
      setD(S.c5d, 'M' + r1(hx[0]) + ' ' + r1(hx[1] + 3) + 'V' + r1(hb[1] - 2));
      set(S.c5l, 'x', r1(hx[0] + 7)); set(S.c5l, 'y', r1((hx[1] + hb[1]) / 2 + 4));
      setO(S.tint, (0.02 + 0.1 * (p - 0.75) / 2.25).toFixed(3));
    } else if (c === 5) {
      var row = rtRow(p), A = RT.xs[row.i], B = RT.xs[row.i + 1], w = row.w, Dz = 100, half = p * Math.PI * Dz / 2, prof = [];
      for (i = 0; i < RT.S.length; i++) prof.push([(A[i] * (1 - w) + B[i] * w) * half, row.q * RT.S[i] * Dz]);
      var curve = function (v) { var o = [], j; for (j = 0; j < prof.length; j++) o.push(P(UC - prof[j][0], v, prof[j][1])); for (j = prof.length - 1; j >= 0; j--) o.push(P(UC + prof[j][0], v, prof[j][1])); return o; };
      var fr0 = curve(12), bk = curve(116);
      setD(S.c6c, pd(fr0)); setD(S.c6k, pd(bk));
      setD(S.c6f, pd([fr0[0]].concat(bk, [fr0[fr0.length - 1]], fr0.slice().reverse()), true));
      setD(S.c6b, pd([P(UC - half, 12, 0), P(UC + half, 12, 0), P(UC + half, 116, 0), P(UC - half, 116, 0)], true));
      var g6 = '';
      [0, 20, 32, 40].forEach(function (j) { [-1, 1].forEach(function (sg) { var m = P(UC + sg * prof[j][0], 12, prof[j][1]), n = P(UC + sg * prof[j][0], 116, prof[j][1]);
        g6 += 'M' + r1(m[0]) + ' ' + r1(m[1]) + 'L' + r1(n[0]) + ' ' + r1(n[1]); }); });
      setD(S.c6g, g6);
      var la = P(UC, 116, 0); set(S.c6a, 'x', r1(la[0] + 6)); set(S.c6a, 'y', r1(la[1] - 5));
      var gm = P(UC + prof[26][0], 12, prof[26][1]); set(S.c6l, 'x', r1(gm[0] + 9)); set(S.c6l, 'y', r1(gm[1] + 5));
      setO(S.tint, '0.03');
    }
  };
  var stageCh = -1;
  var showCh = function (c) {
    if (c === stageCh) return; stageCh = c;
    chg.forEach(function (g, i) { g.classList.toggle('is-on', i === c); });
    svg.setAttribute('data-ch', String(c));
    if (c !== 4 && c !== 5) setO(S.tint, '0');
  };

  /* ---------- the explorer clock: per entry a hold, a sweep and a hold ---------- */
  var DUR = 10, H0 = 0.09, H1 = 0.83;
  var ease = function (x) { return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
  var sweep = function (s) { return s <= H0 ? 0 : s >= H1 ? 1 : ease((s - H0) / (H1 - H0)); };
  var unsweep = function (y) { var lo = 0, hi = 1; for (var k = 0; k < 40; k++) { var m = (lo + hi) / 2; if (ease(m) < y) lo = m; else hi = m; } return H0 + (H1 - H0) * (lo + hi) / 2; };
  var st = { ch: 0, s: 0, x: 0, playing: false, hold: false };       // x: position of the parameter on its axis, 0..1
  var pOf = function () { return Ps(st.ch, st.x); };

  /* ---------- explorer and readout ---------- */
  var el = { ph: q('.f2d-ph'), dot: q('.f2d-ph-d'), pill: q('.f2d-ph-t'), box: q('.f2d-plotbox'), axis: q('.f2d-axis'), scrub: q('.f2d-scrub'),
             hov: q('.f2d-hov'), tip: q('.f2d-tip'), play: q('.f2d-play'), story: q('.f2d-story'), now: q('.f2d-now'), step: q('.f2d-step') };
  var V = {}; qa('[data-v]').forEach(function (n) { V[n.dataset.v] = n; });
  var put = function (k, s) { var n = V[k]; if (n && n._s !== s) { n._s = s; n.textContent = s; } };
  var putH = function (k, s) { var n = V[k]; if (n && n._s !== s) { n._s = s; n.innerHTML = s; } };
  var chb = qa('.f2d-chb'), bars = chb.map(function (b) { return b.querySelector('.f2d-chb-bar i'); }), drs = qa('.f2d-dr');
  var byCh = function (sel) { return qa(sel); };
  var PL = byCh('.f2d-pl'), GL = byCh('.f2d-g'), TK = byCh('.f2d-tks'), LG = byCh('.f2d-leg'), SR = qa('.f2d-src span');
  var TKS = TK.map(function (g) { return [].slice.call(g.querySelectorAll('.f2d-tk')).map(function (n) { n._x = parseFloat(n.style.left) / 100; return n; }); });
  var geo = { w: 1, h: 1, aw: 1 };
  var measure = function () { geo.w = el.box.clientWidth; geo.h = el.box.clientHeight; geo.aw = el.axis.clientWidth; };
  if ('ResizeObserver' in window) new ResizeObserver(function () { if (!ov.hidden) { measure(); force = true; frame(); } }).observe(el.box);
  var COL = ['#e3e9ef', '#90c4ec', '#8ff0ea', '#e3f1fc', '#e98b72', '#f2bf45'];
  var last = { ch: -1, beat: -1, sl: -1 }, force = true, tickN = 0;
  var numsOf = function (c, p) {
    if (c === 0) return [fl(p), nf(Math.pow(p, 0.25), 2), nf(Math.pow(p, -0.5), 3)];
    if (c === 1) return [nf(p, 2), nf(1 / p, 2), nf(2 * Math.sinh(0.6) * p, 2)];
    if (c === 2) return [nf(p, 2), nf(p * (p - 4), 2), nf(Math.abs(p - 2), 2)];
    if (c === 3) return [fl(p), nf(lnW(p), 2), nf(nmean(p), 2)];
    if (c === 4) return [nf(p, 2), nf(1 / p, 2), nf(FN[4](p), 1)];
    var row = rtRow(p); return [nf(p, 2), nf(row.q, 3), nf(row.r, 3)];
  };
  var pillOf = function (c, p) { return CH[c].x + ' = ' + (c === 0 || c === 3 ? fl(p) : nf(p, 2)); };
  var tagV = function (c, p) {
    if (c === 0) return '= ' + nf(Math.pow(p, -0.25), 2);
    if (c === 2) return '= ' + nf(p * (p - 4), 2);
    if (c === 3) { var lw = lnW(p); if (lw < Math.log(1000)) return '= ' + nf(Math.exp(lw), lw < Math.log(10) ? 3 : 1); var e = Math.floor(lw / Math.LN10); return '= ' + nf(Math.exp(lw - e * Math.LN10), 1) + ' × 10' + sup(e); }
    return '';
  };
  var SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹'; var sup = function (n) { return String(n).split('').map(function (d) { return SUP[+d]; }).join(''); };
  var beatOf = function (c, p) { var B = CH[c].beats, b = 0; for (var i = 1; i < B.length; i++) if (p >= B[i].at) b = i; return b; };
  var dotsOf = function (Z) { var s = ''; for (var i = 1; i <= Z.n; i++) s += '<i class="' + (i < Z.i ? 'is-done' : i === Z.i ? 'is-on' : '') + '"></i>'; return s; };
  var swapT = 0, shown = null;
  var fillStory = function (Z, dots) { putH('stk2', STEPF.replace('{i}', '<b>' + Z.i + '</b>').replace('{n}', '<b>' + Z.n + '</b>')); putH('dots2', dots); putH('stt2', Z.t); putH('say', Z.say); shown = Z; };
  var story = function (Z, dots) {
    clearTimeout(swapT);
    if (reduce || !shown || !st.playing) { el.story.classList.remove('is-swap'); fillStory(Z, dots); return; }
    el.story.classList.add('is-swap');
    swapT = setTimeout(function () { fillStory(Z, dots); el.story.classList.remove('is-swap'); }, 150);
  };
  var fitStory = function () {
    var say = V.say, w = say.clientWidth; if (!w) return;
    var probe = say.cloneNode(false); probe.removeAttribute('data-v');
    probe.style.cssText = 'position:absolute;visibility:hidden;left:0;top:0;min-height:0;margin:0;width:' + w + 'px';
    say.parentNode.appendChild(probe);
    var h = 0; CH.forEach(function (c) { c.beats.forEach(function (Z) { probe.innerHTML = Z.say; h = Math.max(h, probe.offsetHeight); }); });
    probe.remove(); say.style.minHeight = h + 'px';
  };
  if ('ResizeObserver' in window) new ResizeObserver(function () { if (!ov.hidden) fitStory(); }).observe(el.now);

  var t0 = performance.now(), tNow = 0;
  var render = function () {
    var c = st.ch, p = pOf(), C = CH[c];
    if (c !== last.ch) {
      last.ch = c; last.beat = -1; force = true;
      showCh(c);
      [PL, GL, TK, LG, SR].forEach(function (L) { L.forEach(function (n, i) { n.classList.toggle('is-on', i === c); }); });
      chb.forEach(function (b, i) { b.classList.toggle('is-on', i === c); b.setAttribute('aria-pressed', i === c ? 'true' : 'false'); });
      drs.forEach(function (b, i) { b.classList.toggle('is-on', i === c); });
      ov.style.setProperty('--c', COL[c]);
      put('chn', ['01', '02', '03', '04', '05', '06'][c]); putH('cht', C.t); putH('sub', C.sub);
      putH('tagk', C.tag[0]); putH('tagf', C.tag[1]); putH('tagn', C.tag[2]);
      for (var j = 0; j < 3; j++) putH('n' + j + 'k', C.nums[j][0]);
      el.scrub.setAttribute('aria-label', C.rail + ': ' + C.x.replace(/<[^>]+>/g, ''));
    }
    var b = beatOf(c, p);
    if (b !== last.beat) {
      last.beat = b; var Z = C.beats[b], dots = dotsOf(Z);
      put('stch', ['01', '02', '03', '04', '05', '06'][c] + ' ' + C.rail);
      putH('stk', STEPF.replace('{i}', '<b>' + Z.i + '</b>').replace('{n}', '<b>' + Z.n + '</b>')); putH('stt', Z.t); putH('dots', dots);
      story(Z, dots);
    }
    // rail progress, playhead, marker on the curve (compositor only)
    for (var k = 0; k < 6; k++) { var f = k < c ? 1 : k > c ? 0 : st.s; if (bars[k]._f !== f) { bars[k]._f = f; bars[k].style.transform = 'scaleX(' + f.toFixed(4) + ')'; } }
    var x = Xs(c, p), yv = Ys(c, FN[c](p));
    el.ph.style.transform = 'translate3d(' + (x * geo.w).toFixed(2) + 'px,0,0)';
    el.dot.style.transform = 'translateY(' + (geo.h * (1 - Math.max(-0.02, Math.min(1.02, yv)))).toFixed(1) + 'px)';
    var pw = el.pill.offsetWidth || 60, px = Math.max(0, Math.min(geo.aw - pw, x * geo.aw - pw / 2));
    el.pill.style.transform = 'translate3d(' + px.toFixed(1) + 'px,0,0)';
    // the bulk: depth eases towards that of the entry (smooth across a change of entry)
    var T = target(c, p), dt = Math.min(0.1, tNow - (base.t || tNow)); base.t = tNow;
    var kk = dt > 0 ? 1 - Math.exp(-dt / 0.16) : 1;
    if (force && last.snap) { kk = 1; last.snap = false; }
    base.D += (T.D - base.D) * kk; base.hor += (T.hor - base.hor) * kk;
    if (Math.abs(T.D - base.D) < 0.05) base.D = T.D; if (Math.abs(T.hor - base.hor) < 0.002) base.hor = T.hor;
    drawBase(base.D, base.hor, T.g);
    setO(S.fgrid, String(GR[c]));
    drawCh(c, p, tNow);
    // numbers: refreshed on every second frame while playing
    if (st.playing && !force && (++tickN % 2)) return;
    force = false;
    var N = numsOf(c, p); for (var j2 = 0; j2 < 3; j2++) put('n' + j2, N[j2]);
    putH('tagv', tagV(c, p));
    var ps = pillOf(c, p); if (el.pill._s !== ps) { el.pill._s = ps; el.pill.innerHTML = ps; }
    var tk = TKS[c], pc = px + pw / 2;
    for (var ti = 0; ti < tk.length; ti++) { var hid = Math.abs(tk[ti]._x * geo.aw - pc) < pw / 2 + 12; if (tk[ti]._h !== hid) { tk[ti]._h = hid; tk[ti].style.opacity = hid ? '0' : ''; } }
    var sv = Math.round(x * 100);
    if (sv !== last.sl) { last.sl = sv; el.scrub.setAttribute('aria-valuenow', String(sv)); el.scrub.setAttribute('aria-valuetext', ps.replace(/<[^>]+>/g, '') + ', ' + C.beats[b].t); }
  };
  var settled = function () { return Math.abs(target(st.ch, pOf()).D - base.D) < 0.05 && Math.abs(target(st.ch, pOf()).hor - base.hor) < 0.002; };
  var raf = 0, prevT = 0;
  var loop = function (now) {
    raf = 0; if (ov.hidden) return;
    var dt = Math.min(0.1, (now - (prevT || now)) / 1000); prevT = now; tNow = (now - t0) / 1000;
    if (st.playing && !st.hold) {
      st.s += dt / DUR;
      if (st.s >= 1) { st.s -= 1; st.ch = (st.ch + 1) % 6; }
      st.x = sweep(st.s);
    }
    render();
    if (st.playing || (st.ch === 0 && !reduce) || !settled()) raf = requestAnimationFrame(loop);     // the string of 01 keeps vibrating
    else prevT = 0;
  };
  var frame = function () { if (!raf && !ov.hidden) { prevT = 0; raf = requestAnimationFrame(loop); } };
  var setPlay = function (on) {
    st.playing = !!on; ov.classList.toggle('is-paused', !on);
    el.play.setAttribute('aria-label', on ? TXT.pause : TXT.play); put('state', on ? TXT.playing : TXT.paused);
    force = true; frame();
  };
  var goCh = function (c, x) {
    st.ch = c; st.x = x === undefined ? 0 : x; st.s = x === undefined ? 0 : (x <= 0 ? 0 : x >= 1 ? H1 : unsweep(x)); force = true; frame();
  };

  /* ---------- transport: play, entries, dragging, hover values, keys ---------- */
  el.play.addEventListener('click', function () { setPlay(!st.playing); });
  chb.forEach(function (b, i) { b.addEventListener('click', function () { goCh(i, reduce ? 0.5 : undefined); if (!reduce) setPlay(true); }); });
  drs.forEach(function (b, i) { b.addEventListener('click', function () { goCh(i, reduce ? 0.5 : undefined); if (!reduce) setPlay(true);
    if (!wide.matches) { var sc = scr(); sc.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); } }); });
  var xAt = function (e) { var r = R(el.box); return Math.min(1, Math.max(0, (e.clientX - r.left) / r.width)); };
  var dragging = false;
  el.scrub.addEventListener('pointerdown', function (e) {
    if (e.button !== undefined && e.button > 0) return;
    dragging = true; st.hold = true; el.hov.classList.remove('is-on');
    try { el.scrub.setPointerCapture(e.pointerId); } catch (_) {}
    goCh(st.ch, xAt(e)); e.preventDefault(); el.scrub.focus({ preventScroll: true });
  });
  var hovRaf = 0, hovE = null;
  var hover = function () {
    hovRaf = 0; if (!hovE || dragging) return;
    var x = xAt(hovE), c = st.ch, p = Ps(c, x), rows = [], T = TIP[c];
    var row = function (l, v) { rows.push('<span><u>' + l + '</u><em>' + v + '</em></span>'); };
    if (c === 0) { row(T[0][0], nf(Math.pow(p, -0.25), 3)); row(T[1][0], nf(Math.pow(p, 0.25), 3)); }
    else if (c === 1) { row(T[0][0], nf(1 / p, 3)); row(T[1][0], nf(2 * Math.sinh(0.6) * p, 3)); }
    else if (c === 2) { row(T[0][0], nf(p * (p - 4), 3)); row(T[1][0], nf(Math.abs(p - 2), 3)); }
    else if (c === 3) { row(T[0][0], nf(lnW(p), 3)); row(T[1][0], nf(p / 8, 3)); if (p >= 3) row(T[2][0], nf(Math.sqrt(p) - 0.75 * Math.log(p) + 0.5 * Math.log(2 / Math.PI), 3)); }
    else if (c === 4) { row(T[0][0], nf(FN[4](p), 2)); row(T[1][0], nf(2 * Math.PI * Math.PI / 3 * p * p * p, 2)); row(T[2][0], nf(0.75, 2)); }
    else { var rr = rtRow(p); row(T[0][0], nf(rr.r, 3)); row(T[1][0], nf(rr.q, 4)); }
    el.tip.innerHTML = '<b>' + pillOf(c, p) + '</b>' + rows.join('');
    el.hov.style.left = (x * 100).toFixed(2) + '%';
    el.hov.classList.toggle('is-flip', x > 0.6); el.hov.classList.add('is-on');
  };
  el.scrub.addEventListener('pointermove', function (e) {
    if (dragging) { goCh(st.ch, xAt(e)); return; }
    if (e.pointerType === 'touch') return;
    hovE = e; if (!hovRaf) hovRaf = requestAnimationFrame(hover);
  });
  el.scrub.addEventListener('pointerleave', function () { hovE = null; el.hov.classList.remove('is-on'); });
  var endDrag = function () { if (dragging) { dragging = false; st.hold = false; frame(); } };
  ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(function (t) { el.scrub.addEventListener(t, endDrag); });
  el.scrub.addEventListener('keydown', function (e) {
    var step = { ArrowRight: 0.01, ArrowUp: 0.01, ArrowLeft: -0.01, ArrowDown: -0.01, PageUp: 0.1, PageDown: -0.1 }[e.key];
    if (step !== undefined) { e.preventDefault(); setPlay(false); goCh(st.ch, Math.min(1, Math.max(0, st.x + step))); }
    else if (e.key === 'Home') { e.preventDefault(); setPlay(false); goCh(st.ch, 0); }
    else if (e.key === 'End') { e.preventDefault(); setPlay(false); goCh(st.ch, 1); }
  });

  /* ---------- section navigation ---------- */
  var shell = q('.f2d-shell'), bd = q('.f2d-bd'), body = q('.f2d-body'), right = q('.f2d-right'), stage = q('.f2d-stage'), btnClose = q('.f2d-close');
  var wide = window.matchMedia('(min-width: 1081px)');
  var scr = function () { return wide.matches ? right : body; };
  var navs = qa('.f2d-nav button');
  var secTop = function (id) { var sc = scr(), n = document.getElementById(id); return Math.max(0, sc.scrollTop + R(n).top - R(sc).top - 6); };
  navs.forEach(function (b) { b.addEventListener('click', function () {
    var sc = scr(); sc.scrollTo({ top: b.dataset.go === 'f2d-top' && wide.matches ? 0 : secTop(b.dataset.go), behavior: reduce ? 'auto' : 'smooth' });
  }); });
  var spy = function () {
    var sc = scr(), y = sc.scrollTop + sc.clientHeight * 0.35, cur = navs[0];
    navs.forEach(function (b) { if (secTop(b.dataset.go) <= y) cur = b; });
    if (sc.scrollTop + sc.clientHeight >= sc.scrollHeight - 4 && sc.scrollTop > 40) cur = navs[navs.length - 1];
    navs.forEach(function (b) { b.classList.toggle('is-on', b === cur); });
  };
  [body, right].forEach(function (n) { n.addEventListener('scroll', spy, { passive: true }); });

  /* ---------- opening and closing: the picture of the card becomes the stage ---------- */
  var board = card.querySelector('.f2c'), fig = board.querySelector('.f2c-svg'), btnOpen = card.querySelector('.f2x-open');
  var hits = [].slice.call(board.querySelectorAll('.f2c-hit, .f2c-dc'));
  var EASE = 'cubic-bezier(.22,.8,.16,1)', DURA = 760;
  var busy = false, back = null, opening = null, pendingClose = false, quietT = 0, hotT = 0;
  var quiet = function (on) {
    var de = document.documentElement; clearTimeout(quietT);
    if (on) { ov.classList.add('is-solid'); quietT = setTimeout(function () { if (!ov.hidden && ov.classList.contains('is-solid')) de.classList.add('f2d-on'); }, 440); }
    else { de.classList.remove('f2d-on'); ov.classList.remove('is-solid'); }
  };
  var inset = function (r, s, rad) { return 'inset(' + (r.top - s.top) + 'px ' + (s.right - r.right) + 'px ' + (s.bottom - r.bottom) + 'px ' + (r.left - s.left) + 'px round ' + rad + 'px)'; };
  var map = function (from, to) { return 'translate(' + (from.left - to.left) + 'px,' + (from.top - to.top) + 'px) scale(' + (from.width / to.width) + ')'; };
  var extras = function () { return qa('[data-in]'); };
  var lock = function (on) {
    var de = document.documentElement;
    if (on) { var w = window.innerWidth - de.clientWidth; de.style.overflow = 'hidden'; if (w > 0) de.style.paddingRight = w + 'px'; }
    else { de.style.overflow = ''; de.style.paddingRight = ''; }
  };
  var all = function (anims, done) { if (!anims.length) { done(); return; } Promise.all(anims.map(function (a) { return a.finished.catch(function () {}); })).then(done); };
  var hot = function (k) { if (k) board.setAttribute('data-hot', k); else board.removeAttribute('data-hot'); };
  var ghost = function (r) {
    // a copy of the picture in its own size container, so that every cqi length resolves exactly as in the card
    var w = document.createElement('div'); w.className = 'f2x-ghost'; w.setAttribute('aria-hidden', 'true');
    w.style.left = r.left + 'px'; w.style.top = r.top + 'px'; w.style.width = r.width + 'px';
    var g = fig.cloneNode(true); g.innerHTML = g.innerHTML.replace(/f2k-/g, 'f2g-');
    var box = document.createElement('div'); box.className = 'f2c'; box.style.margin = '0'; box.appendChild(g);
    w.appendChild(box); document.body.appendChild(w); return w;
  };
  var KEYS = ['', '', 'f', 'w', 't', 'r'];
  function open(c) {
    if (busy || !ov.hidden) return;
    busy = true; back = document.activeElement; clearTimeout(hotT);
    var r0 = R(fig), c0 = R(card);
    lock(true); ov.hidden = false; body.scrollTop = 0; right.scrollTop = 0; hot(null);
    last.ch = -1; last.snap = true; force = true; shown = null;
    measure(); fitStory();
    goCh(c, reduce ? 0.5 : undefined); base.D = target(c, pOf()).D; base.hor = target(c, pOf()).hor;
    setPlay(!reduce); render(); spy();
    btnClose.focus({ preventScroll: true });
    if (reduce) { busy = false; quiet(true); return; }
    var sh = R(shell), s1 = R(stage);
    var gh = ghost(r0);
    fig.style.visibility = 'hidden';
    var o = { duration: DURA, easing: EASE, fill: 'forwards' }, lin = { duration: DURA, easing: 'linear', fill: 'forwards' };
    var anims = [
      shell.animate([{ clipPath: inset(c0, sh, 16) }, { clipPath: 'inset(0px 0px 0px 0px round 22px)' }], { duration: DURA, easing: EASE }),
      shell.animate([{ opacity: 0 }, { opacity: 1, offset: 0.26 }, { opacity: 1 }], { duration: DURA, easing: 'linear' }),
      stage.animate([{ transform: map(r0, s1), transformOrigin: '0 0' }, { transform: 'none', transformOrigin: '0 0' }], { duration: DURA, easing: EASE }),
      stage.animate([{ opacity: 0 }, { opacity: 0, offset: 0.12 }, { opacity: 1, offset: 0.55 }, { opacity: 1 }], { duration: DURA, easing: 'linear' }),
      gh.animate([{ transform: 'none' }, { transform: map(s1, r0) }], o),
      gh.animate([{ opacity: 1 }, { opacity: 1, offset: 0.16 }, { opacity: 0, offset: 0.58 }, { opacity: 0 }], lin),
      bd.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 520, easing: 'ease-out' })
    ];
    extras().forEach(function (n, k) {
      anims.push(n.animate([{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }], { duration: 560, delay: 300 + Math.min(k, 9) * 45, easing: EASE, fill: 'backwards' }));
    });
    opening = anims;
    all(anims, function () { gh.remove(); busy = false; opening = null; if (pendingClose) { pendingClose = false; close(); } else quiet(true); });
  }
  function close() {
    if (opening) { pendingClose = true; opening.forEach(function (a) { try { a.finish(); } catch (e) {} }); return; }
    if (busy || ov.hidden) return;
    busy = true; quiet(false);
    var kh = KEYS[st.ch];
    var finish = function () {
      ov.hidden = true; fig.style.visibility = ''; lock(false); busy = false; setPlay(false);
      if (back && back.focus) back.focus({ preventScroll: true });
      if (kh && !reduce && !board.matches(':hover')) { hot(kh); hotT = setTimeout(function () { if (!board.matches(':hover')) hot(null); }, 900); }
    };
    if (reduce) { finish(); return; }
    st.playing = false;
    var fade = extras().map(function (n) { return n.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 170, easing: 'ease-in', fill: 'forwards' }); });
    all(fade, function () {
      var c0 = R(card), r0 = R(fig), sh = R(shell), s1 = R(stage);
      var seen = s1.bottom > sh.top + 40 && s1.top < sh.bottom - 40;
      var gh = ghost(r0);
      var o = { duration: 700, easing: EASE, fill: 'forwards' }, lin = { duration: 700, easing: 'linear', fill: 'forwards' };
      var anims = [
        shell.animate([{ clipPath: 'inset(0px 0px 0px 0px round 22px)' }, { clipPath: inset(c0, sh, 16) }], o),
        shell.animate([{ opacity: 1 }, { opacity: 1, offset: 0.72 }, { opacity: 0 }], lin),
        bd.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 620, easing: 'ease-in', fill: 'forwards' })
      ];
      if (seen) {
        gh.style.transform = map(s1, r0);
        anims.push(
          stage.animate([{ transform: 'none', transformOrigin: '0 0' }, { transform: map(r0, s1), transformOrigin: '0 0' }], o),
          stage.animate([{ opacity: 1 }, { opacity: 1, offset: 0.2 }, { opacity: 0, offset: 0.6 }, { opacity: 0 }], lin),
          gh.animate([{ transform: map(s1, r0) }, { transform: 'none' }], o),
          gh.animate([{ opacity: 0 }, { opacity: 0, offset: 0.18 }, { opacity: 1, offset: 0.6 }, { opacity: 1 }], lin));
      } else {
        anims.push(stage.animate([{ opacity: 1 }, { opacity: 0, offset: 0.3 }, { opacity: 0 }], lin), gh.animate([{ opacity: 0 }, { opacity: 0, offset: 0.4 }, { opacity: 1 }], lin));
      }
      all(anims, function () { finish(); anims.concat(fade).forEach(function (a) { a.cancel(); }); gh.remove(); });
    });
  }
  btnOpen.addEventListener('click', function () { open(0); });
  btnClose.addEventListener('click', close);
  bd.addEventListener('click', close);
  hits.forEach(function (h) {
    var k = h.dataset.k, c = parseInt(h.dataset.ch, 10);
    h.addEventListener('pointerenter', function () { clearTimeout(hotT); hot(k); });
    h.addEventListener('pointerleave', function () { hot(null); });
    h.addEventListener('focus', function () { clearTimeout(hotT); hot(k); });
    h.addEventListener('blur', function () { if (!busy) hot(null); });
    h.addEventListener('click', function () { open(c); });
  });
  document.addEventListener('keydown', function (e) {
    if (ov.hidden) return;
    if (e.key === 'Escape') { e.preventDefault(); close(); return; }
    var tag = e.target && e.target.tagName;
    if ((e.key === ' ' || e.key === 'k') && tag !== 'BUTTON' && tag !== 'A' && tag !== 'INPUT') { e.preventDefault(); setPlay(!st.playing); return; }
    if (e.key === 'Tab') {
      var f = qa('button, [href], [tabindex]:not([tabindex="-1"])').filter(function (n) { return n.getClientRects().length; });
      if (!f.length) return;
      var first = f[0], lastF = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); lastF.focus(); }
      else if (!e.shiftKey && document.activeElement === lastF) { e.preventDefault(); first.focus(); }
    }
  });
  // the page is hidden: nothing to draw
  document.addEventListener('visibilitychange', function () { if (document.hidden) { if (raf) cancelAnimationFrame(raf); raf = 0; } else frame(); });
})();
