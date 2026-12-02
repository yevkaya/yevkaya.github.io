/* Fig. 1: compact card (one strip, four moments) and the detailed view that opens out of it. */
(function () {
  var card = document.getElementById('f1x'), ov = document.getElementById('f1d');
  if (!card || !ov) return;
  var svg = ov.querySelector('svg.f1');
  if (!svg || !svg.f1Meta) return;
  document.body.appendChild(ov);                        // out of every transformed or size-contained ancestor
  var TL = __TL__, C = svg.f1Meta.C, reduce = svg.f1Meta.reduce;
  var LANG = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase(), LOC = (__I18N__)[LANG] || null;
  var q = function (s) { return ov.querySelector(s); }, qa = function (s) { return [].slice.call(ov.querySelectorAll(s)); };
  // card header: title, subtitle and the Details button on one line where they fit; otherwise the subtitle moves below (card.css)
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
  var shell = q('.f1d-shell'), bd = q('.f1d-bd'), body = q('.f1d-body'), right = q('.f1d-right'), stage = q('.f1-stage'), btnClose = q('.f1d-close');
  var wide = window.matchMedia('(min-width: 1081px)');
  var scr = function () { return wide.matches ? right : body; };       // two panes: the reading column scrolls; one column: everything does
  var board = card.querySelector('.f1c'), fig = board.querySelector('.f1c-svg'), btnOpen = card.querySelector('.f1x-open');
  var hits = [].slice.call(board.querySelectorAll('.f1c-hit'));
  var R = function (el) { return el.getBoundingClientRect(); };

  /* ---------- texts (one place, for translation) ---------- */
  var QB = '<span class="f1c-bar"><i>q</i></span>', QQ = '<i>Q</i> and <span class="f1c-bar"><i>Q</i></span>';
  // phases of the protocol (one line each) and steps of the storyboard (title, running text, kind of energy balance)
  var PH = [
    { n: '01', t: 'Vacuum', sub: 'No Sources · Drawn At <i>κ</i> &gt; 0', terms: ['mag'] },
    { n: '02', t: 'Static Charges', sub: 'Ground State At <i>m</i> = 0.5', terms: ['gauss', 'sec'] },
    { n: '03', t: 'Flux Tube', sub: 'Formation Ramp · <i>m</i>(<i>t</i>) = 0.5 + 3.5&#8201;<i>t</i>/4', terms: ['mass', 'el'] },
    { n: '03', t: 'Flux Tube', sub: 'Reference · Ground State At <i>m</i> = 4', terms: ['el'] },
    { n: '04', t: 'String Breaking', sub: 'Breaking Quench · <i>m</i>: 4 → 0.5', terms: ['hop', 'mass'] },
    { n: '04', t: 'String Breaking', sub: 'End Of The Window · <i>t</i> = 2', terms: ['hop'] },
    { n: '↺', t: 'Vacuum', sub: 'Sources Removed', terms: ['gauss', 'sec'] }
  ];
  var L = function (k) { return '<i>ℓ</i><sub>' + k + '</sub>'; };
  var ST = {
    vac: { ch: 0, t: 'Glueball Resonance',
      say: 'Every colour charge is paired. Six singlets around one hexagon swap between its two coverings: a glueball cluster, driven by the plaquette term, beside two matter clusters.' },
    ins: { ch: 1, t: 'Sources Placed', tone: 'src',
      say: 'Two classical sources, <i>q</i><sup>3</sup> = ±1, are placed at the two ends of the patch. This selects another Gauss sector; it is not a time step.' },
    gs: { ch: 1, t: 'Dressed Ground State',
      say: 'Ground state at <i>m</i> = 0.5. Light pairs dress the sources and flux rarely connects them: <i>P</i><sub>conn</sub> = 0.029, while with weight 0.64 exactly one source carries no flux.' },
    bulk: { ch: 2, t: 'Bulk Pairs Annihilate', e: 'bulkA',
      say: 'The mass starts to rise and every quark–antiquark pair now costs 2<i>m</i>. The pairs away from the corridor annihilate first.' },
    j8: { ch: 2, t: 'Pair Annihilation · ' + L(8), e: 'fuse',
      say: 'The quark and the antiquark between two singlet clusters meet on the link and annihilate. The clusters fuse and the string gains one link.' },
    j2: { ch: 2, t: 'Pair Annihilation · ' + L(2), e: 'fuse',
      say: 'The same step one junction further: the string grows from ' + '<span class="f1c-bar"><i>Q</i></span>' + ' towards <i>Q</i>. Each fusion trades 2<i>m</i> of mass energy for 3<i>g</i>²/8 of electric energy.' },
    j1: { ch: 2, t: 'Pair Annihilation · ' + L(1), e: 'fuse',
      say: 'The last pair annihilates next to <i>Q</i>, which until now carried no flux. From here one unbroken chain of singlets connects the sources.' },
    tube: { ch: 2, t: 'Flux Tube Formed', tone: 'gold',
      say: 'One unbroken chain of singlets now binds <i>Q</i> and ' + '<span class="f1c-bar"><i>Q</i></span>' + ': a confinement-like string. In the exact ramp the connected class reaches 0.477 at <i>t</i> = 4.' },
    gs4: { ch: 2, t: 'Ground State At <i>m</i> = 4', tone: 'gold',
      say: 'Reference state of the quench: the ground state at <i>m</i> = 4, the confinement-like string at full weight, <i>P</i><sub>conn</sub> = 0.932. The quench starts here, not at the end of the ramp.' },
    quench: { ch: 3, t: 'Mass Quench', e: 'q',
      say: 'At <i>t</i> = 0 the mass drops to 0.5. A pair now costs almost exactly what a link of flux releases, and hopping, <i>t</i><sub>h</sub> = 1 <i>J</i>, can create pairs on the string.' },
    b28: { ch: 3, t: 'Pair Creation · ' + L(2) + ', ' + L(8), e: 'cut', tone: 'vac',
      say: 'Two quark–antiquark pairs come out of the vacuum on corridor links and cut the chain into three colour-neutral pieces. The sources are no longer connected.' },
    b1: { ch: 3, t: 'Pair Creation · ' + L(1), e: 'cut', tone: 'vac',
      say: 'A third vacuum pair forms next to <i>Q</i>. Its quark stays on the source vertex: <i>Q</i> is left without flux, the leading outcome of the exact quench (<i>P</i><sub>1ff</sub> = 0.594 at <i>t</i> = 1.75).' },
    pairs: { ch: 3, t: 'Screening-Like Regime', e: 'bulkC', tone: 'vac',
      say: 'Vacuum quarks dress the sources and the connected flux stays away: <i>P</i><sub>conn</sub> = 0.04–0.13 up to <i>t</i> = 20. This is screening by light matter, not thermal deconfinement.' },
    wd: { ch: 4, t: 'Sources Removed',
      say: 'The sources are taken out again, which returns the patch to the vacuum sector.' },
    ret: { ch: 4, t: 'Vacuum Restored',
      say: 'The glueball cluster resonates as before.' }
  };
  var CHN = ['01 Vacuum', '02 Static Charges', '03 Flux Tube', '04 String Breaking', '↺ Vacuum'], STEPF = 'Step {i} Of {n}';
  var CLS = { conn: 'Connected', '1ff': 'One Flux-Free Endpoint', '2ff': 'Two Flux-Free Endpoints', '0ff': 'Disconnected, Neither' };
  var TXT = { playing: 'Playing', paused: 'Paused', pause: 'Pause the time evolution', play: 'Play the time evolution', vac: 'Vacuum', gs: 'Ground State',
              nodrawn: 'Vacuum · No Sources', nosrc: 'No Sources', conn: 'connected', gss: 'GS' };
  var DEC = '.';
  // Turkish and German pages: the same texts from the dictionary that tools/fig1.py builds into this file
  if (LOC) {
    PH.forEach(function (P, i) { P.t = LOC.PH[i][0]; P.sub = LOC.PH[i][1]; });
    Object.keys(ST).forEach(function (k) { ST[k].t0 = ST[k].t; ST[k].t = LOC.ST[k][0]; ST[k].say = LOC.ST[k][1]; });
    CHN = LOC.CHN; STEPF = LOC.STEPF; CLS = LOC.CLS; for (var tk in LOC.TXT) TXT[tk] = LOC.TXT[tk];
    DEC = LOC.DEC || '.';
  }
  // numbers written by the script use the decimal sign of the page language
  var nf = function (x, n) { var v = x.toFixed(n); return DEC === '.' ? v : v.replace('.', DEC); };
  if (LOC) {
    // lettering inside the graphics of the detailed view: the page translation does not reach into SVG
    if (LOC.SVG) [].forEach.call(ov.querySelectorAll('svg text'), function (n) { var k = n.textContent.trim(); if (LOC.SVG[k]) n.textContent = LOC.SVG[k]; });
    // numbers that stand alone in the markup (axis ticks, annotations, table cells) take the same decimal sign;
    // everything that contains a word is translated with the page, the sizes of the Hilbert space are grouped thousands
    if (DEC !== '.') [card, ov].forEach(function (root) {
      var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), n, list = [];
      while ((n = w.nextNode())) {
        var pe = n.parentNode;
        if (/\d\.\d/.test(n.nodeValue) && !/[A-Za-z\u00C0-\u024F]/.test(n.nodeValue) && !(pe.closest && pe.closest('svg, script, style, .f1d-fun-v, [data-v]'))) list.push(n);
      }
      list.forEach(function (n) { n.nodeValue = n.nodeValue.replace(/(\d)\.(\d)/g, '$1' + DEC + '$2'); });
    });
  }
  var STEPS = C.STEPS.map(function (k) { return ST[k[0]]; });
  STEPS.forEach(function (S_, i) {
    S_.i = STEPS.filter(function (o, j) { return j < i && o.ch === S_.ch; }).length + 1;
    S_.n = STEPS.filter(function (o) { return o.ch === S_.ch; }).length;
    // formulas inside the running text do not break across lines
    S_.say = S_.say.replace(/(<\/i>|<\/sub>|<\/sup>) = /g, '$1 = ').replace(/ %/g, ' %');
  });
  var KEYS = ['conn', '1ff', '2ff', '0ff'], FLD = { conn: 'conn', '1ff': 'f1', '2ff': 'f2', '0ff': 'f0' };

  /* ---------- timeline geometry: position in the cycle <-> fraction of the plot width ---------- */
  var XB = TL.XB;
  var X = function (u) { for (var i = 1; i < XB.length; i++) if (u <= XB[i][0]) return XB[i - 1][1] + (XB[i][1] - XB[i - 1][1]) * (u - XB[i - 1][0]) / (XB[i][0] - XB[i - 1][0]); return 1; };
  var U = function (x) { for (var i = 1; i < XB.length; i++) if (x <= XB[i][1]) return XB[i - 1][0] + (XB[i][0] - XB[i - 1][0]) * (x - XB[i - 1][1]) / (XB[i][1] - XB[i - 1][1]); return 0.9999; };

  var el = { ph: q('.f1d-ph'), fill: q('.f1d-rail-fill'), dp: q('.f1d-ph-dp'), dt: q('.f1d-ph-dt'), pt: q('.f1d-ph-t'), over: q('.f1d-over'), scrub: q('.f1d-scrub'),
             hov: q('.f1d-hov'), tip: q('.f1d-tip'), cbar: q('.f1d-cbar'), step: q('.f1d-step'), story: q('.f1d-story'), rowP: q('.f1d-row-p'), rowT: q('.f1d-row-t'), play: q('.f1d-play'), now: q('.f1d-now') };
  var V = {}, LI = {}, TERM = {};
  qa('[data-v]').forEach(function (n) { V[n.dataset.v] = n; });
  qa('.f1d-cl li').forEach(function (n) { LI[n.dataset.c] = n; });
  qa('.f1d-hr').forEach(function (n) { TERM[n.dataset.term] = n; });
  var chb = qa('.f1d-chb'), BR = __BR__, BM = { l: document.getElementById('f1d-bm-l'), d: document.getElementById('f1d-bm-d') };
  var put = function (k, s) { var n = V[k]; if (n && n._s !== s) { n._s = s; n.textContent = s; } };
  var putH = function (k, s) { var n = V[k]; if (n && n._s !== s) { n._s = s; n.innerHTML = s; } };
  var geo = { pTop: 0, pH: 1, tTop: 0, tH: 1, phTop: 33, w: 1 };
  var measure = function () {
    geo.phTop = el.ph.offsetTop; geo.w = el.over.clientWidth;
    geo.pTop = el.rowP.offsetTop - geo.phTop; geo.pH = el.rowP.offsetHeight;
    geo.tTop = el.rowT.offsetTop - geo.phTop; geo.tH = el.rowT.offsetHeight;
  };
  if ('ResizeObserver' in window) {
    new ResizeObserver(function () { if (!ov.hidden) { measure(); if (svg.f1Render) svg.f1Render(svg.f1U()); } }).observe(q('.f1d-tl-grid'));
    new ResizeObserver(function () { if (!ov.hidden) { fitStory(); fitTitle(); fitChap(); } }).observe(q('.f1d-now'));
  }

  /* ---------- live readout, fed by the figure runtime on every rendered frame ---------- */
  var last = { ph: -1, ch: -1, step: -1, drawn: '?', void_: null, slider: -1, bare: -1 }, tickN = 0, force = true;
  svg.f1Out = function (S) {
    if (ov.hidden) return;
    var x = X(S.u), d = S.d, P = PH[S.phase];
    // every frame, compositor-only: playhead, lit part of the rail, the two markers riding on the curves
    el.ph.style.transform = 'translate3d(' + (x * geo.w).toFixed(2) + 'px,0,0)';
    el.fill.style.transform = 'scaleX(' + x.toFixed(4) + ')';
    if (d) {
      el.dp.style.transform = 'translateY(' + (geo.pTop + geo.pH * (1 - d.conn)).toFixed(1) + 'px)';
      el.dt.style.transform = 'translateY(' + (geo.tTop + geo.tH * (1 - d.tau / TL.TAU_MAX)).toFixed(1) + 'px)';
    }
    if (S.phase !== last.ph) {
      last.ph = S.phase; force = true;
      put('chn', P.n); put('cht', P.t); putH('sub', P.sub);
      for (var k in TERM) TERM[k].classList.toggle('is-on', P.terms.indexOf(k) >= 0);
    }
    if (S.step !== last.step) {
      last.step = S.step; force = true;
      var Z = STEPS[S.step], dots = '';
      for (var di = 1; di <= Z.n; di++) dots += '<i class="' + (di < Z.i ? 'is-done' : di === Z.i ? 'is-on' : '') + '"></i>';
      put('stch', CHN[Z.ch]); putH('stk', STEPF.replace('{i}', '<b>' + Z.i + '</b>').replace('{n}', '<b>' + Z.n + '</b>')); putH('stt', Z.t); putH('dots', dots); if (fitTitle) fitTitle(Z);
      var tone = Z.tone || '';
      stage.classList.toggle('is-gold', tone === 'gold'); stage.classList.toggle('is-vac', tone === 'vac');
      el.step.setAttribute('data-tone', tone); el.now.setAttribute('data-tone', tone);
      story(Z, dots);
    }
    if (S.chapter !== last.ch) { last.ch = S.chapter; chb.forEach(function (b) { b.classList.toggle('is-on', +b.dataset.ch === S.chapter); }); }
    var isVoid = !d;
    if (isVoid !== last.void_) { last.void_ = isVoid; force = true; el.now.classList.toggle('is-void', isVoid); el.dp.style.display = el.dt.style.display = isVoid ? 'none' : ''; }
    var dk = S.drawn && d ? S.drawn : '';
    if (dk !== last.drawn) { last.drawn = dk; force = true; for (var c in LI) LI[c].classList.toggle('is-drawn', c === dk); }
    // numbers: three-decimal values are read, not watched, so while playing they are refreshed on every third frame
    if (S.playing && !force && (++tickN % 3)) return;
    force = false;
    var tNum = typeof S.t === 'number';
    var ts = tNum ? nf(S.t, 2) : (S.phase === 1 || S.phase === 3) ? TXT.gss : '—';
    put('t', ts); put('m', nf(S.m, 2)); put('hm', nf(S.m, 2));
    put('tau', d ? nf(d.tau, 3) : '—');
    var bare = (tNum ? 0 : 1) + (d ? 0 : 2);
    if (bare !== last.bare) { last.bare = bare; V.t.parentNode.parentNode.classList.toggle('is-bare', !tNum); V.tau.parentNode.parentNode.classList.toggle('is-bare', !d); }
    var pill = tNum ? 't = ' + ts : S.phase === 1 || S.phase === 3 ? TXT.gs : TXT.vac;
    if (el.pt._s !== pill) { el.pt._s = pill; el.pt.textContent = pill; }
    for (var i = 0; i < 4; i++) put('p' + KEYS[i], d ? nf(d[FLD[KEYS[i]]], 3) : '—');
    // class bar: three stops of one gradient (paint only, no layout)
    var a1 = d ? d.conn : 0.25, a2 = d ? a1 + d.f1 : 0.5, a3 = d ? a2 + d.f2 : 0.75;
    var bs = (a1 * 100).toFixed(1) + '|' + (a2 * 100).toFixed(1) + '|' + (a3 * 100).toFixed(1);
    if (el.cbar._s !== bs) {
      el.cbar._s = bs; var st = el.cbar.style;
      st.setProperty('--a', (a1 * 100).toFixed(1) + '%'); st.setProperty('--b', (a2 * 100).toFixed(1) + '%'); st.setProperty('--c', (a3 * 100).toFixed(1) + '%');
    }
    putH('drawn', dk ? CLS[dk] + '<em>' + nf(d[FLD[dk]], 2) + '</em>' : TXT.nodrawn);
    var ek = STEPS[S.step].e, d1 = 2 * S.m - 0.75, D1 = '<i>δ</i><sub>1</sub>', de = '';
    if (ek === 'fuse') de = 'Δ<i>E</i> = −' + D1 + ' = −' + nf(d1, 2) + ' <i>J</i>';
    else if (ek === 'cut') de = 'Δ<i>E</i> = +' + D1 + ' = +' + nf(d1, 2) + ' <i>J</i>';
    else if (ek === 'bulkA') de = 'Δ<i>E</i> = −(2<i>m</i> + 3<i>g</i>²/8) = −' + nf(2 * S.m + 0.75, 2) + ' <i>J</i>';
    else if (ek === 'bulkC') de = 'Δ<i>E</i> = 2<i>m</i> + 3<i>g</i>²/8 = +' + nf(2 * S.m + 0.75, 2) + ' <i>J</i>';
    else if (ek === 'q') de = D1 + ': ' + nf(7.25, 2) + ' → ' + nf(0.25, 2) + ' <i>J</i>';
    putH('de', de);
    var bm = S.m.toFixed(2);
    if (bm !== last.bm && BM.l) {
      last.bm = bm; var bx = BR.x0 + (BR.x1 - BR.x0) * S.m / BR.mmax, be = Math.min(3, 2 * S.m + 0.75, 4 * S.m);
      BM.l.setAttribute('transform', 'translate(' + bx.toFixed(1) + ' 0)'); BM.d.setAttribute('cx', bx.toFixed(1));
      BM.d.setAttribute('cy', (BR.y0 + (BR.y1 - BR.y0) * be / BR.emax).toFixed(1));
    }
    var sv = Math.round(S.u * 100);
    if (sv !== last.slider) {
      last.slider = sv; el.scrub.setAttribute('aria-valuenow', String(sv));
      el.scrub.setAttribute('aria-valuetext', P.n + ' ' + P.t + (tNum ? ', t = ' + ts : '') + ', m = ' + nf(S.m, 2) + (d ? ', ' + TXT.conn + ' ' + nf(d.conn, 3) : ''));
    }
  };
  // the running text changes with the step: it cross-fades, and its box is as tall as the longest text needs at this width
  var swapT = 0, shown = null;
  var fill = function (Z, dots) { putH('stk2', STEPF.replace('{i}', '<b>' + Z.i + '</b>').replace('{n}', '<b>' + Z.n + '</b>')); putH('dots2', dots); putH('stt2', Z.t); putH('say', Z.say); shown = Z; };
  var story = function (Z, dots) {
    clearTimeout(swapT);
    if (reduce || !shown || !svg.f1Playing()) { el.story.classList.remove('is-swap'); fill(Z, dots); return; }
    el.story.classList.add('is-swap');
    swapT = setTimeout(function () { fill(Z, dots); el.story.classList.remove('is-swap'); }, 150);
  };
  // the step title on the stage never runs into the lattice: a long translated title (German, Turkish) is set a little smaller
  var stageBox = q('.f1d-stagebox');
  // (the English titles are the reference the layout was drawn for: a translated title gets the room of its English one, or 28.5 % of the stage)
  var curZ = null, textW = function (n) { var r = document.createRange(); r.selectNodeContents(n); return r.getBoundingClientRect().width; };
  var fitTitle = function (Z) {
    var n = V.stt; Z = Z || curZ; curZ = Z;
    if (!n || !Z) return;
    n.style.fontSize = '';
    if (!Z.t0 || Z.t0 === Z.t || ov.hidden || !stageBox || getComputedStyle(el.step).position !== 'absolute') return;
    var w = textW(n), sw = stageBox.clientWidth;
    if (Z._at !== sw) { var keep = n.innerHTML; n.innerHTML = Z.t0; Z._w = textW(n); Z._at = sw; n.innerHTML = keep; }
    var max = Math.max(Z._w, sw * 0.285);
    if (w > max) n.style.fontSize = (parseFloat(getComputedStyle(n).fontSize) * Math.max(0.72, max / w)).toFixed(2) + 'px';
  };
  // chapter names above the timeline share one size; if one of them does not fit its segment, all of them step down together
  var chbT = qa('.f1d-chb-t');
  var fitChap = function () {
    var k = 1, base = 0;
    chbT.forEach(function (n) { n.style.fontSize = ''; });
    if (ov.hidden) return;
    for (var i = 0; i < chbT.length; i++) {
      var n = chbT[i], cs = getComputedStyle(n); if (cs.display === 'none') return;
      var b = n.parentNode, bs = getComputedStyle(b), room = b.clientWidth - parseFloat(bs.paddingLeft) - parseFloat(bs.paddingRight), w = n.scrollWidth;
      base = parseFloat(cs.fontSize);
      if (room > 0 && w > room) k = Math.min(k, room / w);
    }
    if (k < 1) chbT.forEach(function (n) { n.style.fontSize = (base * Math.max(0.7, k)).toFixed(2) + 'px'; });
  };
  var fitStory = function () {
    var say = V.say, w = say.clientWidth; if (!w) return;
    var probe = say.cloneNode(false); probe.removeAttribute('data-v');
    probe.style.cssText = 'position:absolute;visibility:hidden;left:0;top:0;min-height:0;margin:0;width:' + w + 'px';
    say.parentNode.appendChild(probe);
    var h = 0; STEPS.forEach(function (Z) { probe.innerHTML = Z.say; h = Math.max(h, probe.offsetHeight); });
    probe.remove(); say.style.minHeight = h + 'px';
  };
  svg.f1State = function (p) {
    ov.classList.toggle('is-paused', !p);
    el.play.setAttribute('aria-label', p ? TXT.pause : TXT.play);
    put('state', p ? TXT.playing : TXT.paused);
    if (!p && !ov.hidden) { force = true; svg.f1Render(svg.f1U()); }       // settle the numbers on the frame that is held
  };

  /* ---------- transport: play, chapters, scrubbing, hover values ---------- */
  var toggle = function () { svg.f1Play(!svg.f1Playing()); };
  el.play.addEventListener('click', toggle);
  chb.forEach(function (b) { b.addEventListener('click', function () { force = true; svg.f1Render(parseFloat(b.dataset.u)); svg.f1Play(!reduce); }); });
  var uAt = function (e) { var r = R(el.over); return U(Math.min(1, Math.max(0, (e.clientX - r.left) / r.width))); };
  var dragging = false;
  el.scrub.addEventListener('pointerdown', function (e) {
    if (e.button !== undefined && e.button > 0) return;
    dragging = true; svg.f1Hold(true); el.hov.classList.remove('is-on');
    try { el.scrub.setPointerCapture(e.pointerId); } catch (_) {}
    force = true; svg.f1Render(uAt(e)); e.preventDefault(); el.scrub.focus({ preventScroll: true });
  });
  var tmp = { conn: 0, f1: 0, f2: 0, f0: 0, tau: 0 }, hovRaf = 0, hovE = null;
  var hover = function () {
    hovRaf = 0; if (!hovE || dragging) return;
    var r = R(el.over), x = Math.min(1, Math.max(0, (hovE.clientX - r.left) / r.width)), u = U(x);
    var M = svg.f1Meta, ph = M.phaseOf(u), t = M.tOf(u, ph), d = svg.f1Data(u, tmp);
    var head = (typeof t === 'number' ? '<i>t</i> = ' + nf(t, 2) : ph === 1 || ph === 3 ? TXT.gs : TXT.vac) + ' · <i>m</i> = ' + nf(M.mOf(u), 2);
    var body = d ? KEYS.map(function (k) { return '<span><i class="f1d-sw f1d-sw-' + k + '"></i>' + CLS[k] + '<em>' + nf(d[FLD[k]], 3) + '</em></span>'; }).join('') +
      '<span><i class="f1d-sw" style="background:#b3d6f2;height:2px;border-radius:1px"></i><u><i>τ</i><sub>E</sub><sup>resp</sup></u><em>' + nf(d.tau, 3) + '</em></span>'
      : '<span>' + TXT.nosrc + '</span>';
    el.tip.innerHTML = '<b>' + head + '</b>' + body;
    el.hov.style.left = (x * 100).toFixed(2) + '%';
    el.hov.classList.toggle('is-flip', x > 0.62); el.hov.classList.add('is-on');
  };
  el.scrub.addEventListener('pointermove', function (e) {
    if (dragging) { force = true; svg.f1Render(uAt(e)); return; }      // while scrubbing every frame shows its own numbers
    if (e.pointerType === 'touch') return;
    hovE = e; if (!hovRaf) hovRaf = requestAnimationFrame(hover);
  });
  el.scrub.addEventListener('pointerleave', function () { hovE = null; el.hov.classList.remove('is-on'); });
  var endDrag = function () { if (dragging) { dragging = false; svg.f1Hold(false); } };
  ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(function (t) { el.scrub.addEventListener(t, endDrag); });
  el.scrub.addEventListener('keydown', function (e) {
    var step = { ArrowRight: 0.004, ArrowUp: 0.004, ArrowLeft: -0.004, ArrowDown: -0.004, PageUp: 0.05, PageDown: -0.05 }[e.key];
    if (step !== undefined) { e.preventDefault(); svg.f1Seek(Math.min(0.9999, Math.max(0, svg.f1U() + step))); }
    else if (e.key === 'Home') { e.preventDefault(); svg.f1Seek(0); }
    else if (e.key === 'End') { e.preventDefault(); svg.f1Seek(0.9999); }
  });

  /* ---------- section navigation ---------- */
  var navs = qa('.f1d-nav button');
  var secTop = function (id) { var sc = scr(), n = document.getElementById(id); return Math.max(0, sc.scrollTop + R(n).top - R(sc).top - 6); };
  navs.forEach(function (b) { b.addEventListener('click', function () {
    var sc = scr(); sc.scrollTo({ top: b.dataset.go === 'f1d-evo' && wide.matches ? 0 : secTop(b.dataset.go), behavior: reduce ? 'auto' : 'smooth' });
  }); });
  var spy = function () {
    var sc = scr(), y = sc.scrollTop + sc.clientHeight * 0.35, cur = navs[0];
    navs.forEach(function (b) { if (secTop(b.dataset.go) <= y) cur = b; });
    if (sc.scrollTop + sc.clientHeight >= sc.scrollHeight - 4 && sc.scrollTop > 40) cur = navs[navs.length - 1];
    navs.forEach(function (b) { b.classList.toggle('is-on', b === cur); });
  };
  [body, right].forEach(function (n) { n.addEventListener('scroll', spy, { passive: true }); });

  /* ---------- opening and closing: the strip of the card becomes the live lattice ---------- */
  var EASE = 'cubic-bezier(.22,.8,.16,1)', DUR = 780;
  var busy = false, back = null, hotT = 0, opening = null, pendingClose = false, quietT = 0;
  // fully open: the backdrop turns opaque, then the page behind is hidden so that it is no longer painted; undone first thing on closing
  var quiet = function (on) {
    var de = document.documentElement; clearTimeout(quietT);
    if (on) { ov.classList.add('is-solid'); quietT = setTimeout(function () { if (!ov.hidden && ov.classList.contains('is-solid')) de.classList.add('f1d-on'); }, 440); }
    else { de.classList.remove('f1d-on'); ov.classList.remove('is-solid'); }
  };
  var inset = function (r, s, rad) {
    return 'inset(' + (r.top - s.top) + 'px ' + (s.right - r.right) + 'px ' + (s.bottom - r.bottom) + 'px ' + (r.left - s.left) + 'px round ' + rad + 'px)';
  };
  var map = function (from, to) { return 'translate(' + (from.left - to.left) + 'px,' + (from.top - to.top) + 'px) scale(' + (from.width / to.width) + ')'; };
  var extras = function () { return qa('[data-in]'); };
  var lock = function (on) {
    var de = document.documentElement;
    if (on) { var w = window.innerWidth - de.clientWidth; de.style.overflow = 'hidden'; if (w > 0) de.style.paddingRight = w + 'px'; }
    else { de.style.overflow = ''; de.style.paddingRight = ''; }
  };
  var all = function (anims, done) {
    if (!anims.length) { done(); return; }
    Promise.all(anims.map(function (a) { return a.finished.catch(function () {}); })).then(done);
  };
  var hot = function (node, i) { if (i === null || i === undefined) node.removeAttribute('data-hot'); else node.setAttribute('data-hot', i); };
  var ghost = function (r, i) {
    // a copy of the strip in its own size container, so that every cqi length resolves exactly as in the card
    var w = document.createElement('div'); w.className = 'f1x-ghost'; w.setAttribute('aria-hidden', 'true');
    w.style.left = r.left + 'px'; w.style.top = r.top + 'px'; w.style.width = r.width + 'px';
    var g = board.cloneNode(true);
    g.innerHTML = g.innerHTML.replace(/f1k-/g, 'f1g-');
    g.removeAttribute('role'); g.style.margin = '0'; g.style.visibility = ''; hot(g, i);
    w.appendChild(g); document.body.appendChild(w); return w;
  };
  // The strip is drawn in the coordinates of the live lattice: its viewBox VB and the viewBox LV of the stage are two
  // windows onto the same drawing.  dx: per moment the strip is laid onto the patch shifted by whole hexagons (the
  // lattice is periodic), so that the two pictures agree where it matters: 01 the glueball ring, 02-04 the source Q.
  var VB = { x: -6, y: -4, w: 679, h: 246 }, LV = __LV__;
  var lat = function (s, dx) { var k = s.width / LV.w; return { left: s.left + (VB.x + dx - LV.x) * k, top: s.top + (VB.y - LV.y) * k, width: VB.w * k }; };
  var onFrame = function (r, dx) { var k = r.width / VB.w; return { left: r.left - (VB.x + dx - LV.x) * k, top: r.top - (VB.y - LV.y) * k, width: LV.w * k }; };
  var clipLat = function (s, dx) {
    var kx = s.width / LV.w, ky = s.height / LV.h, x0 = VB.x + dx - LV.x, y0 = VB.y - LV.y;
    return 'inset(' + (Math.max(0, y0) * ky) + 'px ' + (Math.max(0, LV.w - x0 - VB.w) * kx) + 'px ' + (Math.max(0, LV.h - y0 - VB.h) * ky) + 'px ' + (Math.max(0, x0) * kx) + 'px)';
  };
  var shift = function (i) { return parseFloat(hits[i].dataset.dx) || 0; };
  var track = function (b, r, L) {     // carries the strip (laid out at b) so that its drawing r lands on the lattice box L
    var k = L.width / r.width;
    return 'translate(' + (L.left - b.left - k * (r.left - b.left)) + 'px,' + (L.top - b.top - k * (r.top - b.top)) + 'px) scale(' + k + ')';
  };

  function open(i) {
    if (busy || !ov.hidden) return;
    busy = true; back = document.activeElement; clearTimeout(hotT);
    var u0 = parseFloat(reduce ? hits[i].dataset.us : hits[i].dataset.u), dx = shift(i);
    var c0 = R(card), b0 = R(board), r0 = R(fig);
    lock(true); ov.hidden = false; body.scrollTop = 0; right.scrollTop = 0; hot(board, null);
    last.ph = last.ch = last.step = -1; last.drawn = '?'; last.void_ = null; force = true;
    shown = null; measure(); fitStory(); fitChap(); svg.f1Render(u0); fitTitle(); svg.f1Play(!reduce); spy();
    var sh = R(shell), s1 = R(stage), L1 = lat(s1, dx);
    btnClose.focus({ preventScroll: true });
    if (reduce) { busy = false; quiet(true); return; }
    var gh = ghost(b0, i), gb = gh.firstChild;
    board.style.visibility = 'hidden';
    var o = { duration: DUR, easing: EASE, fill: 'forwards' }, lin = { duration: DUR, easing: 'linear', fill: 'forwards' };
    var anims = [
      shell.animate([{ clipPath: inset(c0, sh, 16) }, { clipPath: 'inset(0px 0px 0px 0px round 22px)' }], { duration: DUR, easing: EASE }),
      shell.animate([{ opacity: 0 }, { opacity: 1, offset: 0.26 }, { opacity: 1 }], { duration: DUR, easing: 'linear' }),
      stage.animate([{ transform: map(onFrame(r0, dx), s1), transformOrigin: '0 0', clipPath: clipLat(s1, dx) },
                     { transform: 'none', transformOrigin: '0 0', clipPath: 'inset(0px 0px 0px 0px)' }], { duration: DUR, easing: EASE }),
      stage.animate([{ opacity: 0 }, { opacity: 0, offset: 0.1 }, { opacity: 1, offset: 0.5 }, { opacity: 1 }], { duration: DUR, easing: 'linear' }),
      gh.animate([{ transform: 'none' }, { transform: track(b0, r0, L1) }], o),
      gb.querySelector('.f1c-svg').animate([{ opacity: 1 }, { opacity: 1, offset: 0.14 }, { opacity: 0, offset: 0.56 }, { opacity: 0 }], lin),
      gb.querySelector('.f1c-head').animate([{ opacity: 1 }, { opacity: 0, offset: 0.22 }, { opacity: 0 }], lin),
      gb.querySelector('.f1c-desc').animate([{ opacity: 1 }, { opacity: 0, offset: 0.22 }, { opacity: 0 }], lin),
      bd.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 520, easing: 'ease-out' })
    ];
    extras().forEach(function (n, k) {
      anims.push(n.animate([{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }],
        { duration: 560, delay: 300 + Math.min(k, 9) * 45, easing: EASE, fill: 'backwards' }));
    });
    opening = anims;
    all(anims, function () {
      gh.remove(); busy = false; opening = null;
      if (pendingClose) { pendingClose = false; close(); } else quiet(true);
    });
  }

  function close() {
    // a close asked for while the view is still opening: the opening jumps to its end, then the view closes
    if (opening) { pendingClose = true; opening.forEach(function (a) { try { a.finish(); } catch (e) {} }); return; }
    if (busy || ov.hidden) return;
    busy = true; quiet(false);
    var j = [0, 1, 2, 3, 0][svg.f1Meta.CHAPTER[svg.f1Meta.phaseOf(svg.f1U())]];
    var finish = function () {
      ov.hidden = true; board.style.visibility = ''; lock(false); busy = false;
      svg.f1Play(false);
      if (back && back.focus) back.focus({ preventScroll: true });
      // the moment the view closed on stays lit for a breath
      if (!reduce && !board.matches(':hover')) { hot(board, j); hotT = setTimeout(function () { if (!board.matches(':hover')) hot(board, null); }, 900); }
    };
    if (reduce) { finish(); return; }
    svg.f1Play(false);
    var fade = extras().map(function (n) { return n.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 170, easing: 'ease-in', fill: 'forwards' }); });
    all(fade, function () {
      var dx = shift(j), c0 = R(card), b0 = R(board), r0 = R(fig), sh = R(shell), s1 = R(stage), L1 = lat(s1, dx);
      var seen = s1.bottom > sh.top + 40 && s1.top < sh.bottom - 40;      // scrolled away: nothing to fly back, the view just folds up
      var gh = ghost(b0, j), gb = gh.firstChild;
      var o = { duration: 720, easing: EASE, fill: 'forwards' }, lin = { duration: 720, easing: 'linear', fill: 'forwards' };
      var anims = [
        shell.animate([{ clipPath: 'inset(0px 0px 0px 0px round 22px)' }, { clipPath: inset(c0, sh, 16) }], o),
        shell.animate([{ opacity: 1 }, { opacity: 1, offset: 0.72 }, { opacity: 0 }], lin),
        bd.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 640, easing: 'ease-in', fill: 'forwards' })
      ];
      if (seen) {
        gh.style.transform = track(b0, r0, L1);
        anims.push(
          stage.animate([{ transform: 'none', transformOrigin: '0 0', clipPath: 'inset(0px 0px 0px 0px)' },
                         { transform: map(onFrame(r0, dx), s1), transformOrigin: '0 0', clipPath: clipLat(s1, dx) }], o),
          stage.animate([{ opacity: 1 }, { opacity: 1, offset: 0.2 }, { opacity: 0, offset: 0.62 }, { opacity: 0 }], lin),
          gh.animate([{ transform: track(b0, r0, L1) }, { transform: 'none' }], o),
          gb.querySelector('.f1c-svg').animate([{ opacity: 0 }, { opacity: 0, offset: 0.16 }, { opacity: 1, offset: 0.6 }, { opacity: 1 }], lin),
          gb.querySelector('.f1c-head').animate([{ opacity: 0 }, { opacity: 0, offset: 0.55 }, { opacity: 1 }], lin),
          gb.querySelector('.f1c-desc').animate([{ opacity: 0 }, { opacity: 0, offset: 0.55 }, { opacity: 1 }], lin));
      } else {
        anims.push(stage.animate([{ opacity: 1 }, { opacity: 0, offset: 0.3 }, { opacity: 0 }], lin),
                   gh.animate([{ opacity: 0 }, { opacity: 0, offset: 0.4 }, { opacity: 1 }], lin));
      }
      all(anims, function () {
        finish();
        anims.concat(fade).forEach(function (a) { a.cancel(); });
        gh.remove();
      });
    });
  }

  btnOpen.addEventListener('click', function () { open(0); });
  btnClose.addEventListener('click', close);
  bd.addEventListener('click', close);
  hits.forEach(function (h) {
    var i = parseInt(h.dataset.i, 10);
    h.addEventListener('pointerenter', function () { clearTimeout(hotT); hot(board, i); });
    h.addEventListener('pointerleave', function () { hot(board, null); });
    h.addEventListener('focus', function () { clearTimeout(hotT); hot(board, i); });
    h.addEventListener('blur', function () { if (!busy) hot(board, null); });
    h.addEventListener('click', function () { open(i); });
  });
  document.addEventListener('keydown', function (e) {
    if (ov.hidden) return;
    if (e.key === 'Escape') { e.preventDefault(); close(); return; }
    var tag = e.target && e.target.tagName;
    if ((e.key === ' ' || e.key === 'k') && tag !== 'BUTTON' && tag !== 'A' && tag !== 'INPUT') { e.preventDefault(); toggle(); return; }
    if (e.key === 'Tab') {
      var f = qa('button, [href], [tabindex]:not([tabindex="-1"])').filter(function (n) { return n.getClientRects().length; });
      if (!f.length) return;
      var first = f[0], lastF = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); lastF.focus(); }
      else if (!e.shiftKey && document.activeElement === lastF) { e.preventDefault(); first.focus(); }
    }
  });
})();
