"""Markup of the detailed view of Fig. 2 (dialog): live stage, explorer (one parameter per entry of the dictionary,
plotted exactly), live readout, the dictionary, and sections on the correspondence, its regimes and the exact checks."""
import math
import chap as C
import stage as S

ICON_CLOSE = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 3.5l9 9M12.5 3.5l-9 9"/></svg>'
ICON_PLAY = ('<svg class="f2d-ic-pause" viewBox="0 0 16 16" aria-hidden="true"><path d="M4.5 3h2.4v10H4.5zM9.1 3h2.4v10H9.1z"/></svg>'
             '<svg class="f2d-ic-play" viewBox="0 0 16 16" aria-hidden="true"><path d="M5 2.8v10.4L13.2 8z"/></svg>')

# ---------------- the dictionary: one row per chapter ----------------
DICT = [
    ("’t Hooft Coupling", 'Curvature In String Units', '<i>λ</i> = <i>R</i>⁴ / <i>α</i>′²'),
    ('Energy Scale', 'Radial Depth', '<i>μ</i> ∝ 1 / <i>z</i>'),
    ('Operator <i>O</i><sub><i>Δ</i></sub>', 'Field Of Mass <i>m</i>', '<i>m</i>²<i>R</i>² = <i>Δ</i>(<i>Δ</i> − 4)'),
    ('Wilson Loop', 'String Worldsheet', '⟨<i>W</i>(<i>C</i>)⟩ = e<sup>−<i>S</i><sub>NG</sub>[<i>Σ</i>]</sup>'),
    ('Temperature', 'Horizon', '<i>T</i> = 1 / π<i>z</i><sub>h</sub>'),
    ('Entanglement', 'Minimal Surface', '<i>S</i><sub><i>A</i></sub> = Area(<i>γ</i><sub><i>A</i></sub>) / 4<i>G</i><sub>N</sub>'),
]


def dict_card():
    rows = ''.join(
        f'<li><button class="f2d-dr" type="button" data-ch="{i}" style="--c:{C.CH[i]["col"]}"><span class="f2d-dr-n">{C.CH[i]["n"]}</span>'
        f'<span class="f2d-dr-p"><span>{a}</span><span class="f2d-ar">⟷</span><span>{b}</span></span><span class="f2d-dr-f">{fm}</span></button></li>'
        for i, (a, b, fm) in enumerate(DICT))
    return ('<section class="f2d-card f2d-dict" data-in aria-label="The six entries of the dictionary shown here">'
            '<header class="f2d-ch"><span>Dictionary</span><span class="f2d-chm">Boundary ⟷ Bulk</span></header>'
            f'<ol class="f2d-dl">{rows}</ol>'
            '<p class="f2d-also"><b>Also</b> Stress Tensor ⟷ Graviton · Global Symmetry ⟷ Gauge Field · Partition Function ⟷ On-Shell Action</p></section>')


def now_card():
    num = lambda i: (f'<div class="f2d-num"><dt data-v="n{i}k"></dt><dd><span class="f2d-v" data-v="n{i}">—</span>'
                     f'<span class="f2d-u" data-v="n{i}u"></span></dd></div>')
    return ('<section class="f2d-card f2d-now" data-in aria-label="Live readout" aria-live="off">'
            '<header class="f2d-ch"><span>Now</span><span class="f2d-live" aria-hidden="true"><i></i><b data-v="state"></b></span></header>'
            '<p class="f2d-chap"><span class="f2d-chap-n" data-v="chn"></span><span class="f2d-chap-t" data-v="cht"></span></p>'
            '<p class="f2d-sub" data-v="sub"></p>'
            '<div class="f2d-story"><p class="f2d-story-k"><span data-v="stk2"></span><span class="f2d-dots" data-v="dots2" aria-hidden="true"></span></p>'
            '<p class="f2d-story-t" data-v="stt2"></p><p class="f2d-say" data-v="say"></p></div>'
            f'<dl class="f2d-nums">{num(0)}{num(1)}{num(2)}</dl></section>')


# ---------------- explorer ----------------
LEG = [
    [('l', '<i>ℓ</i><sub>s</sub> / <i>R</i> = <i>λ</i><sup>−1/4</sup>'), ('r', '<i>ℓ</i><sub>s</sub> = <i>R</i> At <i>λ</i> = 1')],
    [('l', '<i>μ</i> / <i>μ</i><sub>0</sub> = <i>z</i><sub>0</sub> / <i>z</i>'), ('r', 'Reference Depth <i>z</i><sub>0</sub>')],
    [('l', '<i>m</i>²<i>R</i>² = <i>Δ</i>(<i>Δ</i> − 4)'), ('p', 'Chiral Primaries, <i>Δ</i> = <i>k</i>'), ('h', 'Alternative Quantization')],
    [('l', 'Exact · 2<i>I</i><sub>1</sub>(√<i>λ</i>) / √<i>λ</i>'), ('w', 'Weak Coupling'), ('s', 'Strong Coupling')],
    [('l', 'Strong Coupling · (π²/2)<i>N</i>²<i>T</i>³'), ('w', 'Free Gas · (2π²/3)<i>N</i>²<i>T</i>³')],
    [('l', 'Exact · Minimal Surface, Numerical'), ('r', 'Thermal Entropy')],
]
SRC = ['Maldacena 1997', 'Poincaré AdS<sub>5</sub>', 'BF 1982 · GKP, Witten 1998', 'ESZ 2000 · DG 2001 · Pestun 2007', 'GKP 1996', 'RT 2006 · Quadrature']


def explorer():
    rail = ''.join(f'<button class="f2d-chb" type="button" data-ch="{i}" style="--c:{c["col"]}"><span class="f2d-chb-n">{c["n"]}</span>'
                   f'<span class="f2d-chb-t">{c["rail"]}</span><span class="f2d-chb-bar"><i></i></span></button>' for i, c in enumerate(C.CH))
    legs = ''.join(f'<ul class="f2d-leg" data-ch="{i}">' + ''.join(f'<li><i class="f2d-lk f2d-lk-{k}"></i><span>{t}</span></li>' for k, t in L) + '</ul>' for i, L in enumerate(LEG))
    srcs = ''.join(f'<span data-ch="{i}">{s}</span>' for i, s in enumerate(SRC))
    return ('<section class="f2d-card f2d-ex" data-in aria-label="Explorer: one parameter for each entry of the dictionary">'
            '<div class="f2d-ex-top">'
            f'<button class="f2d-play" type="button" aria-label="Pause the explorer">{ICON_PLAY}</button>'
            f'<div class="f2d-rail">{rail}</div></div>'
            '<div class="f2d-ex-grid">'
            '<div class="f2d-gcol">' + ''.join(C.ylabel(i) for i in range(6)) + '</div>'
            '<div class="f2d-plotbox">' + ''.join(C.plot(i) for i in range(6)) +
            '<div class="f2d-ph" aria-hidden="true"><i class="f2d-ph-l"></i><i class="f2d-ph-d"></i></div>'
            '<div class="f2d-hov" aria-hidden="true"><i class="f2d-hov-l"></i><div class="f2d-tip"></div></div>'
            '<div class="f2d-scrub" role="slider" tabindex="0" aria-label="Parameter of the entry shown" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"></div></div>'
            '<div></div><div class="f2d-axis">' + ''.join(C.ticks(i) for i in range(6)) + '<span class="f2d-ph-t" aria-hidden="true"></span></div>'
            '</div>'
            f'<div class="f2d-ex-foot">{legs}<p class="f2d-src">{srcs}</p></div></section>')


def stagebox():
    return ('<div class="f2d-stagebox"><div class="f2d-frame" data-in aria-hidden="true"></div>'
            f'<div class="f2d-stage">{S.svg()}</div>'
            '<div class="f2d-step" data-in aria-live="off"><p class="f2d-step-k"><span data-v="stch"></span><i></i><span data-v="stk"></span></p>'
            '<p class="f2d-step-t" data-v="stt"></p><p class="f2d-step-e"><span class="f2d-dots" data-v="dots" aria-hidden="true"></span></p></div>'
            '<p class="f2d-tag f2d-tag-b" data-in><span data-v="tagk"></span><b><span data-v="tagf"></span><em data-v="tagv"></em></b>'
            '<small data-v="tagn"></small></p></div>')


# ---------------- sections ----------------
def fl_svg():
    """free energy of the plasma relative to the free gas: weak- and strong-coupling series, each drawn solid where it holds"""
    x0, x1, y0, y1 = 44.0, 368.0, 150.0, 16.0
    L0, L1, F0, F1 = 0.01, 1000.0, 0.7, 1.06
    X = lambda l: x0 + (x1 - x0) * math.log(l / L0) / math.log(L1 / L0)
    Y = lambda v: y0 + (y1 - y0) * (v - F0) / (F1 - F0)
    curve = lambda fn, a, b: 'M' + 'L'.join(f'{X(l):.1f} {Y(fn(l)):.1f}' for l in [a * (b / a) ** (i / 80) for i in range(81)])
    out = ['<defs><clipPath id="f2d-flclip"><rect x="%g" y="%g" width="%g" height="%g"/></clipPath></defs>' % (x0, y1, x1 - x0, y0 - y1),
           f'<path class="f2d-fl-ax" d="M{x0} {y0}H{x1}M{x0} {y0}V{y1}"/>']
    for v, t in ((0.75, '0.75'), (1.0, '1')):
        out.append(f'<path class="f2d-fl-ref" d="M{x0} {Y(v):.1f}H{x1}"/><text class="f2d-fl-n" x="{x0 - 7}" y="{Y(v) + 3.5:.1f}" text-anchor="end">{t}</text>')
    for l, t in ((0.01, '0.01'), (0.1, '0.1'), (1, '1'), (10, '10'), (100, '100'), (1000, '1000')):
        out.append(f'<path class="f2d-fl-ax" d="M{X(l):.1f} {y0}v4"/><text class="f2d-fl-n" x="{X(l):.1f}" y="{y0 + 15}" text-anchor="middle">{t}</text>')
    out.append(f'<rect class="f2d-fl-gap" x="{X(0.6):.1f}" y="{y1}" width="{X(10) - X(0.6):.1f}" height="{y0 - y1}"/>')
    out.append(f'<text class="f2d-fl-g" x="{(X(0.6) + X(10)) / 2:.1f}" y="{y0 - 8}" text-anchor="middle">No Closed Form</text>')
    out.append('<g clip-path="url(#f2d-flclip)">' + ''.join([
        f'<path class="f2d-fl-w" d="{curve(C.f_weak, 0.01, 0.6)}"/>', f'<path class="f2d-fl-w f2d-fl-d" d="{curve(C.f_weak, 0.6, 1.6)}"/>',
        f'<path class="f2d-fl-s f2d-fl-d" d="{curve(C.f_strong, 3.2, 10)}"/>', f'<path class="f2d-fl-s" d="{curve(C.f_strong, 10, 1000)}"/>']) + '</g>')
    out += [f'<text class="f2d-fl-l" x="{X(0.012):.1f}" y="{Y(0.93):.1f}">Weak Coupling</text>',
            f'<text class="f2d-fl-l f2d-fl-ls" x="{x1:.1f}" y="{Y(0.768):.1f}" text-anchor="end">Strong Coupling</text>',
            f'<text class="f2d-fl-u" x="{x1}" y="{y0 + 28}" text-anchor="end">λ</text>',
            f'<text class="f2d-fl-u" x="{x0 - 36}" y="{y1 - 4}">F / F₀</text>']
    return ('<svg class="f2d-flc" viewBox="0 0 380 180" role="img" aria-label="Free energy of the plasma divided by that of the free gas, against the coupling: '
            'one at zero coupling, falling to three quarters at infinite coupling; the two series do not meet">' + ''.join(out) + '</svg>')


def sections():
    corr = f'''<section class="f2d-sec" id="f2d-corr" data-in aria-labelledby="f2d-h-corr">
  <p class="f2d-k">Correspondence</p>
  <h4 id="f2d-h-corr">One Stack Of Branes, Two Descriptions</h4>
  <p>Type IIB string theory with <i>N</i> coincident D3-branes has two low-energy limits. On the branes it is
     <i>N</i> = 4 super Yang–Mills theory with gauge group SU(<i>N</i>); seen from the geometry it is closed strings near the
     horizon of the branes, in AdS<sub>5</sub> × S<sup>5</sup>. Maldacena conjectured that the two are the same theory.</p>
  <p class="f2d-eq"><span>Type IIB on AdS<sub>5</sub> × S<sup>5</sup> ≡ <i>N</i> = 4 SU(<i>N</i>) SYM in 3+1 dimensions</span><em>Maldacena 1997</em></p>
  <h5>Parameters</h5>
  <dl class="f2d-facts">
    <div><dt>Coupling</dt><dd><i>λ</i> = <i>g</i><sub>YM</sub>²<i>N</i> = <i>R</i>⁴ / <i>α</i>′²,&#8195;<i>g</i><sub>YM</sub>² = 4π<i>g</i><sub>s</sub></dd></div>
    <div><dt>Gravity</dt><dd><i>G</i><sub>5</sub> = π<i>R</i>³ / 2<i>N</i>²: the number of colours sets the Planck scale in AdS units</dd></div>
    <div><dt>Strings</dt><dd><i>ℓ</i><sub>s</sub> = √<i>α</i>′; the string coupling <i>g</i><sub>s</sub> = <i>λ</i> / 4π<i>N</i> vanishes at large <i>N</i></dd></div>
  </dl>
  <h5>Symmetries</h5>
  <div class="f2d-tb-w"><table class="f2d-tb f2d-sym">
    <thead><tr><th scope="col">Boundary</th><th scope="col">Bulk</th></tr></thead>
    <tbody><tr><td>Conformal group SO(2,4)</td><td>Isometries of AdS<sub>5</sub></td></tr>
      <tr><td>R-symmetry SU(4) ≅ SO(6)</td><td>Isometries of S<sup>5</sup></td></tr>
      <tr><td>32 supercharges, PSU(2,2|4)</td><td>32 Killing spinors of AdS<sub>5</sub> × S<sup>5</sup></td></tr>
      <tr><td>S-duality SL(2,ℤ)</td><td>SL(2,ℤ) of type IIB</td></tr></tbody></table></div>
  <h5>The Master Formula</h5>
  <p>Each operator <i>O</i> of the gauge theory is paired with a field <i>φ</i> in the bulk, and the boundary value of <i>φ</i> is the
     source of <i>O</i> (Gubser, Klebanov, Polyakov; Witten 1998):</p>
  <p class="f2d-eq"><span>⟨ e<sup>∫d⁴<i>x</i> <i>φ</i><sub>0</sub><i>O</i></sup> ⟩<sub>CFT</sub> = <i>Z</i><sub>string</sub>[<i>φ</i> → <i>z</i><sup>4−<i>Δ</i></sup><i>φ</i><sub>0</sub>]</span><em>GKPW 1998</em></p>
  <p class="f2d-fine">At large <i>N</i> and large <i>λ</i> the right-hand side is e<sup>−<i>S</i></sup> of classical supergravity on the solution with
     these boundary values: correlation functions of a strongly coupled gauge theory become classical field equations in five dimensions.</p>
</section>'''
    reg = f'''<section class="f2d-sec" id="f2d-reg" data-in aria-labelledby="f2d-h-reg">
  <p class="f2d-k">Regimes</p>
  <h4 id="f2d-h-reg">Strong On One Side, Weak On The Other</h4>
  <p>The two descriptions are simple in opposite limits. Perturbation theory in the gauge theory needs <i>λ</i> ≪ 1, where the
     bulk is curved on the string scale. Classical gravity needs <i>R</i> ≫ <i>ℓ</i><sub>s</sub>, that is <i>λ</i> ≫ 1, where the gauge
     theory is strongly coupled. This makes the duality useful, and it makes it hard to prove.</p>
  <div class="f2d-tb-w"><table class="f2d-tb f2d-rg">
    <thead><tr><th scope="col">Limit</th><th scope="col">Gauge Theory</th><th scope="col">Bulk</th></tr></thead>
    <tbody><tr><th scope="row"><i>N</i> → ∞, <i>λ</i> fixed</th><td>Planar diagrams</td><td>Classical strings, <i>g</i><sub>s</sub> → 0</td></tr>
      <tr><th scope="row">… and <i>λ</i> ≫ 1</th><td>Strongly coupled</td><td>Classical supergravity</td></tr>
      <tr><th scope="row"><i>λ</i> ≪ 1</th><td>Perturbation theory</td><td>Strings on a highly curved space</td></tr>
      <tr><th scope="row">Finite <i>N</i></th><td>1/<i>N</i>² corrections</td><td>String loops</td></tr></tbody></table></div>
  <h5>One Quantity At Both Ends · Free Energy Of The Plasma</h5>
  {fl_svg()}
  <p class="f2d-eq"><span><i>F</i> / <i>F</i><sub>0</sub> = 1 − 3<i>λ</i> / 2π² + (3 + √2) <i>λ</i><sup>3/2</sup> / π³ + …</span><em>λ ≪ 1</em></p>
  <p class="f2d-eq"><span><i>F</i> / <i>F</i><sub>0</sub> = ¾ + (45/32) ζ(3) <i>λ</i><sup>−3/2</sup> + …</span><em>λ ≫ 1</em></p>
  <p class="f2d-fine"><i>F</i><sub>0</sub> is the free energy of the free gas. Weak coupling: Fotopoulos and Taylor; Kim and Rey; Vázquez-Mozo (1999). Strong coupling:
     Gubser, Klebanov and Tseytlin (1998). Both are asymptotic series, drawn dashed beyond their range; no closed form connects them.</p>
</section>'''
    checks = '''<section class="f2d-sec" id="f2d-checks" data-in aria-labelledby="f2d-h-checks">
  <p class="f2d-k">Checks</p>
  <h4 id="f2d-h-checks">Where Both Sides Can Be Computed</h4>
  <ul class="f2d-big">
    <li><b>2<i>I</i><sub>1</sub>(√<i>λ</i>) / √<i>λ</i></b><span><b>Circular Wilson Loop</b> Planar rainbow diagrams summed to all orders (Erickson, Semenoff,
      Zarembo 2000; Drukker, Gross 2001) give e<sup>√<i>λ</i></sup> at large <i>λ</i>, the area of the string worldsheet. Proved by supersymmetric
      localization (Pestun 2007).</span></li>
    <li><b>¾</b><span><b>Entropy Of The Plasma</b> The horizon gives <i>s</i> = (π²/2)<i>N</i>²<i>T</i>³, three quarters of the free gas (Gubser, Klebanov,
      Peet 1996). The two numbers belong to opposite ends of <i>λ</i>; the free energy interpolates between them.</span></li>
    <li><b>1 / 4π</b><span><b>Shear Viscosity</b> <i>η</i>/<i>s</i> at <i>N</i>, <i>λ</i> → ∞, from the absorption of gravitons by the horizon
      (Policastro, Son, Starinets 2001; Kovtun, Son, Starinets 2005).</span></li>
    <li><b>−0.2285 √<i>λ</i> / <i>L</i></b><span><b>Quark–Antiquark Potential</b> A string hanging into the bulk (Maldacena; Rey, Yee 1998):
      −4π²√<i>λ</i> / Γ(¼)⁴<i>L</i>. At weak coupling −<i>λ</i> / 4π<i>L</i>: the same 1/<i>L</i>, fixed by conformal symmetry, a different coefficient.</span></li>
    <li><b><i>c</i> = 3<i>R</i> / 2<i>G</i><sub>3</sub></b><span><b>Entanglement In Two Dimensions</b> With the central charge of AdS<sub>3</sub>
      (Brown, Henneaux 1986) the minimal-surface formula gives <i>S</i> = (<i>c</i>/3) ln(<i>ℓ</i>/<i>ε</i>), the result of conformal field theory
      (Ryu, Takayanagi 2006).</span></li>
  </ul>
</section>'''
    return corr + reg + checks


REFS = [
    'J. M. Maldacena, Adv. Theor. Math. Phys. <b>2</b>, 231 (1998), hep-th/9711200.',
    'S. S. Gubser, I. R. Klebanov, A. M. Polyakov, Phys. Lett. B <b>428</b>, 105 (1998); E. Witten, Adv. Theor. Math. Phys. <b>2</b>, 253 (1998).',
    'O. Aharony, S. S. Gubser, J. M. Maldacena, H. Ooguri, Y. Oz, Phys. Rep. <b>323</b>, 183 (2000), hep-th/9905111.',
    'P. Breitenlohner, D. Z. Freedman, Ann. Phys. <b>144</b>, 249 (1982); I. R. Klebanov, E. Witten, Nucl. Phys. B <b>556</b>, 89 (1999).',
    'J. K. Erickson, G. W. Semenoff, K. Zarembo, Nucl. Phys. B <b>582</b>, 155 (2000); N. Drukker, D. J. Gross, J. Math. Phys. <b>42</b>, 2896 (2001); '
    'V. Pestun, Commun. Math. Phys. <b>313</b>, 71 (2012).',
    'J. M. Maldacena, Phys. Rev. Lett. <b>80</b>, 4859 (1998); S.-J. Rey, J.-T. Yee, Eur. Phys. J. C <b>22</b>, 379 (2001).',
    'S. S. Gubser, I. R. Klebanov, A. W. Peet, Phys. Rev. D <b>54</b>, 3915 (1996); S. S. Gubser, I. R. Klebanov, A. A. Tseytlin, Nucl. Phys. B <b>534</b>, 202 (1998).',
    'A. Fotopoulos, T. R. Taylor, Phys. Rev. D <b>59</b>, 061701 (1999); C.-J. Kim, S.-J. Rey, Nucl. Phys. B <b>564</b>, 430 (2000); '
    'M. A. Vázquez-Mozo, Phys. Rev. D <b>60</b>, 106010 (1999).',
    'G. Policastro, D. T. Son, A. O. Starinets, Phys. Rev. Lett. <b>87</b>, 081601 (2001); P. Kovtun, D. T. Son, A. O. Starinets, Phys. Rev. Lett. <b>94</b>, 111601 (2005).',
    'S. Ryu, T. Takayanagi, Phys. Rev. Lett. <b>96</b>, 181602 (2006); J. D. Brown, M. Henneaux, Commun. Math. Phys. <b>104</b>, 207 (1986).',
]


def foot():
    refs = ''.join(f'<li>{r}</li>' for r in REFS)
    return f'''<footer class="f2d-foot" id="f2d-refs" data-in>
  <div class="f2d-exact">
    <p class="f2d-k">What Is Exact Here</p>
    <ul>
      <li><b>Exact</b> Every curve of the explorer and every shape on the stage: the worldsheet hemisphere, the level spheres of the
          bulk-to-boundary propagator, the hyperbolic ball, the horizon depth and the minimal surfaces of the black brane, the last ones by
          quadrature, checked against an independent integration to 10<sup>−9</sup>.</li>
      <li><b>Leading Order</b> The strong-coupling statements hold for <i>N</i> → ∞ and <i>λ</i> → ∞; corrections come in powers of 1/<i>N</i>² and
          <i>λ</i><sup>−1/2</sup>. The weak-coupling curves are the first terms of their series.</li>
      <li><b>Illustration</b> The boundary is drawn as a plane and the bulk in the coordinates (<i>x</i>, <i>z</i>); one boundary direction and the
          S<sup>5</sup> are left out. The string of chapter 01 has the right size, <i>ℓ</i><sub>s</sub> / <i>R</i> = <i>λ</i><sup>−1/4</sup>, not the right
          shape. The chords on the Wilson loop show the mean number of propagators of the exact sum, ⟨<i>n</i>⟩; they are not one particular diagram.</li>
    </ul>
  </div>
  <p class="f2d-k f2d-refs-k">References</p>
  <ol class="f2d-refs">{refs}</ol>
</footer>'''


def dialog():
    head = ('<header class="f2d-head" data-in>'
            '<div class="f2d-ttl"><p class="f2d-eyebrow">Fig.&#8201;2</p><h3 id="f2d-title">Gauge–Gravity Duality</h3>'
            '<p class="f2d-context">Type IIB On AdS<sub>5</sub> × S<sup>5</sup> ≡ <i>N</i> = 4 Super Yang–Mills</p></div>'
            '<nav class="f2d-nav" aria-label="Sections of the detailed view">'
            '<button type="button" data-go="f2d-top">Now</button><button type="button" data-go="f2d-dict">Dictionary</button>'
            '<button type="button" data-go="f2d-corr">Correspondence</button><button type="button" data-go="f2d-reg">Regimes</button>'
            '<button type="button" data-go="f2d-checks">Checks</button></nav>'
            f'<button class="f2d-close" type="button" aria-label="Close the detailed view">{ICON_CLOSE}<span>Close</span><kbd>Esc</kbd></button></header>')
    body = (f'<div class="f2d-body"><div class="f2d-left">{stagebox()}{explorer()}</div>'
            f'<div class="f2d-right" tabindex="-1"><div id="f2d-top" class="f2d-anchor"></div>{now_card()}'
            f'<div id="f2d-dict" class="f2d-anchor"></div>{dict_card()}{sections()}{foot()}</div></div>')
    return ('<div class="f2d-ov" id="f2d" hidden><div class="f2d-bd"></div>'
            '<div class="f2d-shell" role="dialog" aria-modal="true" aria-labelledby="f2d-title">' + head + body + '</div></div>')


if __name__ == '__main__':
    print(len(dialog()))
