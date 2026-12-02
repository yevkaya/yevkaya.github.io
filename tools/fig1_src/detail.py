"""Markup of the detailed view of Fig. 1 (dialog): live lattice, timeline with the exact data, live readout, Hamiltonian,
and the sections on the model, the sector and the results.  All numbers are taken from the thesis (Ch. II and IV)."""
import math

ICON_CLOSE = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 3.5l9 9M12.5 3.5l-9 9"/></svg>'
BAR = lambda s: f'<span class="f1c-bar"><i>{s}</i></span>'            # overlined symbol (antiquark)
SUM = lambda i: f'<msub><mo largeop="false" movablelimits="true">∑</mo><mi>{i}</mi></msub>'

# ---------------- Hamiltonian, Eq. (II.6): one row per term ----------------
HAM = [
    ("hop", "m", "Hopping",
     f'<math><mo form="prefix">−</mo><msub><mi>t</mi><mi mathvariant="normal">h</mi></msub>{SUM("ℓ")}<mo stretchy="false">(</mo>'
     '<msubsup><mi>ψ</mi><mi mathvariant="normal">A</mi><mo>†</mo></msubsup><msub><mi>U</mi><mi>ℓ</mi></msub>'
     '<msub><mi>ψ</mi><mi mathvariant="normal">B</mi></msub><mo>+</mo><mtext>h.c.</mtext><mo stretchy="false">)</mo></math>',
     '<i>t</i><sub>h</sub> = 1 ≡ <i>J</i>',
     f'A fermion hops and a rishon moves with it: the only term that creates <i>q</i>&#8201;{BAR("q")} pairs.'),
    ("mass", "m", "Staggered Mass",
     f'<math><mo>+</mo><mi>m</mi>{SUM("v")}<msub><mi>η</mi><mi>v</mi></msub><msub><mi>n</mi><mi>v</mi></msub></math>',
     '<i>m</i> = <b data-v="hm">0.50</b>',
     'Each particle–hole pair costs 2<i>m</i>. The control knob of both protocols.'),
    ("el", "e", "Electric",
     f'<math><mo>+</mo><mfrac><msup><mi>g</mi><mn>2</mn></msup><mn>2</mn></mfrac>{SUM("ℓ")}<msubsup><mi>E</mi><mi>ℓ</mi><mn>2</mn></msubsup></math>',
     '<i>g</i>² = 2',
     'Every active link costs 3<i>g</i>²/8: a string pays for its length.'),
    ("mag", "b", "Plaquette",
     f'<math><mo>−</mo><mi>κ</mi>{SUM("p")}<mo stretchy="false">(</mo><mi>Tr</mi><mspace width="0.18em"></mspace><msub><mi>U</mi><mi>p</mi></msub>'
     '<mo>+</mo><mtext>h.c.</mtext><mo stretchy="false">)</mo></math>',
     '<i>κ</i> = 0',
     'Swaps the two coverings of a hexagon, the glueball resonance. Switched off, <i>κ</i> = 0, in the dynamics shown.'),
    ("gauss", "c", "Gauss Penalty",
     f'<math><mo>+</mo><mi>λ</mi>{SUM("v")}<msup><mrow><mo stretchy="false">(</mo><msub><mi>G</mi><mi>v</mi></msub><mo>−</mo>'
     '<msub><mi>q</mi><mi>v</mi></msub><mo stretchy="false">)</mo></mrow><mn>2</mn></msup></math>',
     '<i>λ</i> = 20',
     'Fixes the colour charge at every vertex; the sources enter here as <i>q</i><sup>3</sup> = ±1.'),
    ("sec", "c", "Sector Penalty",
     f'<math><mo>+</mo><mi>μ</mi>{SUM("v")}<msup><mrow><mo stretchy="false">(</mo><msub><mi>D</mi><mi>v</mi></msub><mo>−</mo>'
     '<msub><mi>d</mi><mi>v</mi></msub><mo stretchy="false">)</mo></mrow><mn>2</mn></msup></math>',
     '<i>μ</i> = 20',
     'Pins the conserved imbalance profile <i>d</i><sub><i>v</i></sub>, and with it the corridor.'),
]

def plain(h):
    import re
    # tooltip text: the few marked-up symbols are written out before the tags are dropped
    for x, y in (('<span class="f1c-bar"><i>q</i></span>', "q\u0304"), ("<sup>3</sup>", "\u00b3"), ("<sub><i>v</i></sub>", "\u1d65")):
        h = h.replace(x, y)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h).replace("&#8201;", " ")).strip()

def ham_card():
    rows = "".join(
        f'<li class="f1d-hr f1d-hr-{col}" data-term="{key}" title="{plain(desc)}"><div class="f1d-hf">{mm}</div>'
        f'<b class="f1d-hn">{name}</b><span class="f1d-hc">{coef}</span></li>'
        for key, col, name, mm, coef, desc in HAM)
    return ('<section class="f1d-card f1d-ham" data-in aria-label="Hamiltonian of the model, Eq. (II.6) of the thesis">'
            '<header class="f1d-ch"><span>Hamiltonian</span><span class="f1d-chm">Six Terms&#8201;·&#8201;Eq. (II.6)</span></header>'
            f'<ol class="f1d-hl">{rows}</ol></section>')

def ham_terms():
    return '<dl class="f1d-terms">' + "".join(
        f'<div class="f1d-hr-{col}"><dt>{name}</dt><dd>{desc}</dd></div>' for key, col, name, mm, coef, desc in HAM) + '</dl>'

# ---------------- live readout ----------------
CLASSES = [("conn", "Connected", "<i>P</i><sub>conn</sub>"), ("1ff", "One Flux-Free Endpoint", "<i>P</i><sub>1ff</sub>"),
           ("2ff", "Two Flux-Free Endpoints", "<i>P</i><sub>2ff</sub>"), ("0ff", "Disconnected, Neither", "<i>P</i><sub>0ff</sub>")]

def now_card():
    def num(key, label, unit):
        return (f'<div class="f1d-num"><dt>{label}</dt><dd><span class="f1d-v" data-v="{key}">—</span>'
                f'<span class="f1d-u">{unit}</span></dd></div>')
    rows = "".join(
        f'<li data-c="{k}"><i class="f1d-sw f1d-sw-{k}"></i><span class="f1d-cn">{name}<span class="f1d-cd">On The Lattice</span></span><span class="f1d-cs">{sym}</span>'
        f'<span class="f1d-cv" data-v="p{k}">—</span></li>' for k, name, sym in CLASSES)
    return ('<section class="f1d-card f1d-now" data-in aria-label="Live readout" aria-live="off">'
            '<header class="f1d-ch"><span>Now</span><span class="f1d-live" aria-hidden="true"><i></i><b data-v="state"></b></span></header>'
            '<p class="f1d-chap"><span class="f1d-chap-n" data-v="chn"></span><span class="f1d-chap-t" data-v="cht"></span></p>'
            '<p class="f1d-sub" data-v="sub"></p>'
            '<div class="f1d-story"><p class="f1d-story-k"><span data-v="stk2"></span><span class="f1d-dots" data-v="dots2" aria-hidden="true"></span></p>'
            '<p class="f1d-story-t" data-v="stt2"></p><p class="f1d-say" data-v="say"></p></div>'
            f'<dl class="f1d-nums">{num("t", "<i>t</i>", "<i>ħ</i>/<i>J</i>")}{num("m", "<i>m</i>", "<i>J</i>")}'
            f'{num("tau", "<i>τ</i><sub>E</sub><sup>resp</sup>", "<i>J</i>/<i>a</i>")}</dl>'
            '<div class="f1d-cls"><p class="f1d-k">Source Classes <span>Exact Weights · Sum = 1</span></p>'
            f'<div class="f1d-cbar" aria-hidden="true"></div><ul class="f1d-cl">{rows}</ul>'
            '<p class="f1d-none">No sources in this sector: the classes are not defined.</p></div></section>')

# ---------------- sections below the instrument ----------------
def link_states():
    """the six states of a link: occupations of its two rishon sites and the electric eigenvalue"""
    def site(x, n):
        halo = f'<circle cx="{x}" cy="9" r="6.6" fill="rgba(239,243,247,.16)"/>' if n == 2 else ''
        fill = 'none' if n == 0 else '#f2f4f7'
        return halo + f'<circle cx="{x}" cy="9" r="3.3" fill="{fill}" stroke="rgba(239,243,247,.75)" stroke-width="1"/>'
    cells = []
    for lab, nl, nr, e in (("0, 2", 0, 2, "0"), ("↑, ↑", 1, 1, "¾"), ("↑, ↓", 1, 1, "¾"), ("↓, ↑", 1, 1, "¾"), ("↓, ↓", 1, 1, "¾"), ("2, 0", 2, 0, "0")):
        on = nl == 1
        bond = ('<path d="M9 9H39" stroke="#a9deff" stroke-opacity=".28" stroke-width="7" stroke-linecap="round"/>'
                '<path d="M9 9H39" stroke="#f7fbff" stroke-opacity=".8" stroke-width="1.4"/>') if on else \
               '<path d="M9 9H39" stroke="rgba(239,243,247,.3)" stroke-width="1"/>'
        cells.append(f'<li class="{"is-on" if on else ""}"><svg viewBox="0 0 48 18" aria-hidden="true">{bond}{site(9, nl)}{site(39, nr)}</svg>'
                     f'<b>|{lab}⟩</b><span><i>E</i>² = {e}</span></li>')
    return '<ul class="f1d-ls" aria-label="The six states of a link">' + "".join(cells) + '</ul>'

def dof_svg():
    """two neighbouring vertices in the notation of the figure: a triangle of sites per vertex, one link between them"""
    C30 = math.sqrt(3) / 2; DC = 30.0
    A, B = (74.0, 86.0), (74.0 + 112.0, 86.0 - 64.66)
    triA = [(A[0] - C30 * DC, A[1] - DC / 2), (A[0] + C30 * DC, A[1] - DC / 2), (A[0], A[1] + DC)]
    triB = [(B[0], B[1] - DC), (B[0] - C30 * DC, B[1] + DC / 2), (B[0] + C30 * DC, B[1] + DC / 2)]
    P = lambda pts: "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    def dot(p, fill=True, r=5.4):
        return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{"#f2f4f7" if fill else "#0d1b27"}" stroke="rgba(239,243,247,.85)" stroke-width="1.3"/>'
    L, Rr = triA[1], triB[1]
    out = [f'<path d="{P(triA)}" fill="rgba(144,196,236,.07)" stroke="rgba(239,243,247,.38)" stroke-width="1.2"/>',
           f'<path d="{P(triB)}" fill="rgba(144,196,236,.07)" stroke="rgba(239,243,247,.38)" stroke-width="1.2"/>',
           f'<path d="M{L[0]:.1f} {L[1]:.1f}L{Rr[0]:.1f} {Rr[1]:.1f}" stroke="#a9deff" stroke-opacity=".22" stroke-width="11" stroke-linecap="round"/>',
           f'<path d="M{L[0]:.1f} {L[1]:.1f}L{Rr[0]:.1f} {Rr[1]:.1f}" stroke="#f7fbff" stroke-opacity=".75" stroke-width="1.5"/>',
           # singlet lobes inside each vertex: matter site -- rishon site of the link
           f'<path d="M{A[0]:.1f} {A[1]:.1f}L{L[0]:.1f} {L[1]:.1f}" stroke="#a9deff" stroke-opacity=".45" stroke-width="15" stroke-linecap="round"/>',
           f'<path d="M{B[0]:.1f} {B[1]:.1f}L{Rr[0]:.1f} {Rr[1]:.1f}" stroke="#a9deff" stroke-opacity=".45" stroke-width="15" stroke-linecap="round"/>']
    out += [dot(A), dot(B), dot(L), dot(Rr), dot(triA[0], False), dot(triA[2], False), dot(triB[0], False), dot(triB[2], False)]
    def call(n, p, q):
        return (f'<path d="M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}" stroke="rgba(179,214,242,.45)" stroke-width=".8"/>'
                f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="10" fill="#0d1b27" stroke="rgba(144,196,236,.7)" stroke-width="1.2"/>'
                f'<text x="{q[0]:.1f}" y="{q[1] + 4.2:.1f}" text-anchor="middle" class="f1d-dn">{n}</text>')
    mid = ((L[0] + Rr[0]) / 2, (L[1] + Rr[1]) / 2)
    out += [call(1, (A[0] - 6, A[1] + 4), (A[0] - 44, A[1] + 26)), call(2, (L[0] + 4, L[1] + 6), (L[0] + 30, L[1] + 38)),
            call(3, (mid[0] - 3, mid[1] - 6), (mid[0] - 30, mid[1] - 36)), call(4, ((A[0] + L[0]) / 2 - 3, (A[1] + L[1]) / 2 - 8), (A[0] - 18, A[1] - 50))]
    out += [f'<text x="{A[0]:.1f}" y="{A[1] + DC + 20:.1f}" text-anchor="middle" class="f1d-dl">A · <tspan font-style="italic">η</tspan> = +1</text>',
            f'<text x="{B[0] + 4:.1f}" y="{B[1] + DC / 2 + 24:.1f}" text-anchor="middle" class="f1d-dl">B · <tspan font-style="italic">η</tspan> = −1</text>']
    return '<svg class="f1d-dof" viewBox="14 -16 208 156" role="img" aria-label="Two neighbouring vertices and the link between them">' + "".join(out) + '</svg>'

D_SRC = (-1, -2, -1, 0, 0, 0, -2, -2, -2, -2, -2, 0)
D_VAC = (0, 0, 0, 0, 0, 0, -4, -4, -2, -2, -2, 0)
def sector_table():
    num = lambda x: ("−" + str(-x)) if x < 0 else str(x)
    head = "".join(f'<th scope="col" class="{"is-c" if a != b else ""}">{v}</th>' for v, (a, b) in enumerate(zip(D_SRC, D_VAC), 1))
    r1 = "".join(f'<td class="{"is-c" if a != b else ""}">{num(a)}</td>' for a, b in zip(D_SRC, D_VAC))
    r2 = "".join(f'<td>{num(b)}</td>' for b in D_VAC)
    return ('<div class="f1d-dv-w"><table class="f1d-dv"><caption>Conserved imbalance <i>D</i><sub><i>v</i></sub> per vertex, Eq. (II.9)</caption>'
            f'<thead><tr><th scope="row"><i>v</i></th>{head}</tr></thead>'
            f'<tbody><tr><th scope="row"><i>d</i><sub>src</sub></th>{r1}</tr><tr><th scope="row"><i>d</i><sub>vac</sub></th>{r2}</tr></tbody></table></div>')

def funnel():
    rows = [("All Product States", "4<sup>12</sup> · 6<sup>13</sup> ≈ 2.2 × 10<sup>17</sup>", math.log10(4 ** 12 * 6 ** 13)),
            ("Fixed <i>G</i><sup>3</sup>, <i>D</i>, <i>N</i> Sector", "6,713,288", math.log10(6713288)),
            ("Gauge-Invariant Physical States", "27,580", math.log10(27580))]
    top = rows[0][2]
    return ('<ul class="f1d-fun" aria-label="Size of the Hilbert space, logarithmic scale">' + "".join(
        f'<li><span class="f1d-fun-l">{lab}</span><span class="f1d-fun-b"><i style="width:{100 * lg / top:.1f}%"></i></span>'
        f'<span class="f1d-fun-v">{val}</span></li>' for lab, val, lg in rows) + '</ul>')

LEGEND = [
    ('<svg viewBox="0 0 26 22" aria-hidden="true"><path d="M3.5 3 L22.5 3 L13 19.5 Z" fill="rgba(144,196,236,.06)" stroke="rgba(239,243,247,.3)"/>'
     '<circle cx="13" cy="8.6" r="2.4" fill="#f2f4f7"/><circle cx="3.5" cy="3" r="2.4" fill="#0d1b27" stroke="rgba(239,243,247,.75)"/>'
     '<circle cx="22.5" cy="3" r="2.4" fill="#0d1b27" stroke="rgba(239,243,247,.75)"/><circle cx="13" cy="19.5" r="2.4" fill="#0d1b27" stroke="rgba(239,243,247,.75)"/></svg>',
     'Vertex', 'Matter site in the centre, one rishon site per link end at the corners.'),
    ('<svg viewBox="0 0 26 22" aria-hidden="true"><path d="M5 11H21" stroke="#a9deff" stroke-opacity=".45" stroke-width="9" stroke-linecap="round"/>'
     '<path d="M5 11H21" stroke="#f7fbff" stroke-opacity=".5" stroke-width="3"/><circle cx="5" cy="11" r="2.4" fill="#f2f4f7"/><circle cx="21" cy="11" r="2.4" fill="#f2f4f7"/></svg>',
     'Lobe', 'Two singly occupied sites of one vertex, bound into an SU(2) colour singlet.'),
    ('<svg viewBox="0 0 26 22" aria-hidden="true"><circle cx="13" cy="11" r="6.4" fill="rgba(239,243,247,.18)"/><circle cx="13" cy="11" r="3" fill="#f2f4f7" fill-opacity=".6"/></svg>',
     'Halo', 'Doubly occupied site, a singlet on its own.'),
    ('<svg viewBox="0 0 26 22" aria-hidden="true"><path d="M3 11H23" stroke="#90c4ec" stroke-opacity=".3" stroke-width="9" stroke-linecap="round"/>'
     '<path d="M3 11H23" stroke="#b3d6f2" stroke-width="1.5"/></svg>',
     'Bright Bond', 'Active link: both ends singly occupied, <i>E</i>² = ¾.'),
    ('<svg viewBox="0 0 26 22" aria-hidden="true"><rect x="2.5" y="5" width="21" height="12" rx="6" fill="rgba(169,222,255,.05)" stroke="rgba(196,226,248,.7)" stroke-width=".9"/></svg>',
     'Outline', 'One colour-singlet object: a cluster, a string, or a source with the fermion on its vertex.'),
    ('<svg viewBox="0 0 26 22" aria-hidden="true"><circle cx="8" cy="11" r="2.7" fill="#f2fffd"/><circle cx="18" cy="11" r="2.5" fill="none" stroke="#f2fffd" stroke-width="1.2"/></svg>',
     f'<i>q</i>, {BAR("q")}', 'A particle on an A vertex and a hole on a B vertex, created or annihilated as a pair on a link.'),
]

def reaction_svg():
    """the elementary step: a quark-antiquark pair at a junction <-> one link of flux"""
    cap = lambda x, w: f'<rect x="{x}" y="26" width="{w}" height="28" rx="14" fill="rgba(169,222,255,.05)" stroke="rgba(196,226,248,.7)" stroke-width="1"/>'
    lobe = lambda x1, x2: (f'<path d="M{x1} 40H{x2}" stroke="#a9deff" stroke-opacity=".42" stroke-width="10" stroke-linecap="round"/>'
                           f'<path d="M{x1} 40H{x2}" stroke="#f7fbff" stroke-opacity=".45" stroke-width="3.2" stroke-linecap="round"/>')
    site = lambda x, fill="#f2f4f7": f'<circle cx="{x}" cy="40" r="3.4" fill="{fill}" stroke="rgba(239,243,247,.85)" stroke-width="1"/>'
    out = ['<defs><marker id="f1d-ah" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
           '<path d="M1 1L7 4L1 7" fill="none" stroke="#b3d6f2" stroke-width="1.2"/></marker></defs>']
    # left: two singlet clusters, a quark and an antiquark facing each other across an inactive link
    out += [cap(6, 58), cap(92, 58), '<path d="M64 40H92" stroke="rgba(239,243,247,.3)" stroke-width="1"/>',
            lobe(18, 52), lobe(104, 138), site(18), site(52), site(104, "#0d1b27"), site(138)]
    out += ['<text x="52" y="20" class="f1d-rx-q" text-anchor="middle">q</text>', '<text x="104" y="20" class="f1d-rx-q" text-anchor="middle">q̄</text>',
            '<text x="78" y="74" class="f1d-rx-l" text-anchor="middle">Pair At The Junction</text>', '<text x="78" y="88" class="f1d-rx-e" text-anchor="middle">2m</text>']
    # right: one chain, the link active
    out += [cap(242, 132), '<path d="M300 40H316" stroke="#90c4ec" stroke-opacity=".34" stroke-width="12" stroke-linecap="round"/>',
            '<path d="M292 40H324" stroke="#e3f1fc" stroke-width="1.5"/>', lobe(254, 292), lobe(324, 362), site(254), site(292), site(324), site(362)]
    out += ['<text x="308" y="74" class="f1d-rx-l" text-anchor="middle">One Link Of Flux</text>', '<text x="308" y="88" class="f1d-rx-e" text-anchor="middle">3g²/8</text>']
    # the two directions
    out += ['<path d="M164 33H226" stroke="#b3d6f2" stroke-width="1.1" marker-end="url(#f1d-ah)"/>', '<path d="M226 47H164" stroke="#b3d6f2" stroke-width="1.1" marker-end="url(#f1d-ah)"/>',
            '<text x="195" y="24" class="f1d-rx-a" text-anchor="middle">Annihilation · −δ₁</text>', '<text x="195" y="62" class="f1d-rx-a" text-anchor="middle">Creation · +δ₁</text>']
    return ('<svg class="f1d-rx" viewBox="0 0 380 94" role="img" aria-label="Elementary step: a quark-antiquark pair at a junction annihilates into one link of flux, '
            'or a link of flux turns into a pair">' + "".join(out) + '</svg>')

BR = dict(x0=42.0, x1=366.0, y0=150.0, y1=14.0, mmax=4.4, emax=6.4)
def branch_svg():
    """classical branches of the R = 4 source sector at t_h = kappa = 0, g^2 = 2 (thesis Table III.2): V_cl = min{3, 2m + 3/4, 4m}"""
    X = lambda m: BR['x0'] + (BR['x1'] - BR['x0']) * m / BR['mmax']
    Y = lambda e: BR['y0'] + (BR['y1'] - BR['y0']) * e / BR['emax']
    P = lambda pts: "M" + " L".join(f"{X(m):.1f} {Y(e):.1f}" for m, e in pts)
    out = [f'<path class="f1d-br-ax" d="M{X(0):.1f} {Y(0):.1f}H{X(BR["mmax"]):.1f}M{X(0):.1f} {Y(0):.1f}V{Y(BR["emax"]):.1f}"/>']
    for e in (3, 6): out.append(f'<path class="f1d-br-gr" d="M{X(0):.1f} {Y(e):.1f}H{X(BR["mmax"]):.1f}"/><text class="f1d-br-n" x="{X(0) - 7:.1f}" y="{Y(e) + 3.5:.1f}" text-anchor="end">{e}</text>')
    out.append(f'<text class="f1d-br-n" x="{X(0) - 7:.1f}" y="{Y(0) + 3.5:.1f}" text-anchor="end">0</text>')
    for m in (0, 1, 2, 3, 4): out.append(f'<path class="f1d-br-ax" d="M{X(m):.1f} {Y(0):.1f}v4"/><text class="f1d-br-n" x="{X(m):.1f}" y="{Y(0) + 15:.1f}" text-anchor="middle">{m}</text>')
    for m, lab in ((0.375, "⅜"), (1.125, "⁹⁄₈")):
        out.append(f'<path class="f1d-br-x" d="M{X(m):.1f} {Y(0):.1f}V{Y(min(3, 2 * m + 0.75)):.1f}"/><text class="f1d-br-xt" x="{X(m):.1f}" y="{Y(0) + 27:.1f}" text-anchor="middle">{lab}</text>')
    out += [f'<path class="f1d-br f1d-br-2" d="{P([(0, 0), (1.6, 6.4)])}"/>', f'<path class="f1d-br f1d-br-1" d="{P([(0, 0.75), (2.825, 6.4)])}"/>',
            f'<path class="f1d-br f1d-br-s" d="{P([(0, 3), (4.4, 3)])}"/>',
            f'<path class="f1d-br-env" d="{P([(0, 0), (0.375, 1.5), (1.125, 3), (4.4, 3)])}"/>']
    out += [f'<text class="f1d-br-l" x="{X(4.38):.1f}" y="{Y(3) - 7:.1f}" text-anchor="end">String · 3g²/2</text>',
            f'<text class="f1d-br-l" text-anchor="middle" transform="translate({X(2.02):.1f} {Y(4.79):.1f}) rotate(-30) translate(0 -5)">One Pair · 2m + 3g²/8</text>',
            f'<text class="f1d-br-l" text-anchor="middle" transform="translate({X(1.14):.1f} {Y(4.56):.1f}) rotate(-49.1) translate(0 -5)">Two Pairs · 4m</text>',
            f'<text class="f1d-br-u" x="{X(BR["mmax"]):.1f}" y="{Y(0) + 27:.1f}" text-anchor="end">m / J</text>',
            f'<text class="f1d-br-u" x="{X(0) - 30:.1f}" y="{Y(BR["emax"]) + 2:.1f}">V / J</text>']
    out += [f'<path id="f1d-bm-l" class="f1d-bm-l" d="M0 {Y(0):.1f}V{Y(BR["emax"]):.1f}" transform="translate({X(0.5):.1f} 0)"/>',
            f'<circle id="f1d-bm-d" class="f1d-bm-d" cx="{X(0.5):.1f}" cy="{Y(1.75):.1f}" r="4.2"/>']
    return ('<svg class="f1d-brc" viewBox="0 0 380 184" role="img" aria-label="Classical energy branches against the mass: the string at 3, one pair at 2m plus three quarters, '
            'two pairs at 4m; the lowest branch changes at m equal to three eighths and nine eighths">' + "".join(out) + '</svg>')

def mechanism():
    return f'''<section class="f1d-sec" id="f1d-mech" data-in aria-labelledby="f1d-h-mech">
  <p class="f1d-k">Mechanism</p>
  <h4 id="f1d-h-mech">One Elementary Step, Two Directions</h4>
  <p>On the lattice a corridor link either carries flux or has a quark–antiquark pair at its two ends. Flux-tube formation and
     string breaking are this one local step, run in opposite directions.</p>
  {reaction_svg()}
  <p class="f1d-eq"><span><i>δ</i><sub>1</sub> = 2<i>m</i> − 3<i>g</i>²/8</span><em>Eq. (II.20)</em></p>
  <p>The single-link detuning <i>δ</i><sub>1</sub> compares the cost of a pair, 2<i>m</i>, with the electric energy of one active link,
     3<i>g</i>²/8. At <i>m</i> = 4 a cut costs 7.25 <i>J</i> and the string is protected. At <i>m</i> = 0.5 it costs 0.25 <i>J</i>, less than the
     hopping <i>t</i><sub>h</sub> = 1 <i>J</i> that drives it: <i>δ</i><sub>1</sub> = 0 is the breaking resonance.</p>
  <h5>Classical Branches · <i>R</i> = 4</h5>
  {branch_svg()}
  <p class="f1d-fine">Energies at <i>t</i><sub>h</sub> = <i>κ</i> = 0 and <i>g</i>² = 2, relative to the common source reference:
     <i>V</i><sub>cl</sub>(<i>m</i>) = min&#123;3, 2<i>m</i> + ¾, 4<i>m</i>&#125;, with crossings at <i>m</i> = 3/8 and 9/8. The marker follows the
     live mass. Hopping mixes the branches; the exact weights are the ones in the timeline.</p>
</section>'''

def sections(table):
    leg = "".join(f'<li>{svg}<span><b>{t}</b> {d}</span></li>' for svg, t, d in LEGEND)
    tb = "".join(
        f'<tr><th scope="row">{name}</th><td>{("%g" % t)}</td><td>{tau:.3f}</td><td>{c:.3f}</td><td>{f1:.3f}</td><td>{f2:.3f}</td><td>{f0:.3f}</td></tr>'
        for name, t, tau, c, f1, f2, f0 in table)
    model = f'''<section class="f1d-sec" id="f1d-model" data-in aria-labelledby="f1d-h-model">
  <p class="f1d-k">Model</p>
  <h4 id="f1d-h-model">Two Colours Of Matter, A Two-Rishon Link</h4>
  <p>Two-colour fermions live on the vertices of a honeycomb lattice, SU(2) quantum links on its bonds. A link is built from
     two rishon sites, one at each end, that always share two rishons: <i>n</i><sub>L</sub> + <i>n</i><sub>R</sub> = 2.</p>
  <div class="f1d-fig">{dof_svg()}
    <ol class="f1d-callouts">
      <li><b>Matter Site</b> Four states: |&#8288;0⟩, |&#8288;↑⟩, |&#8288;↓⟩, |&#8288;↑↓⟩.</li>
      <li><b>Rishon Site</b> One per link end, at the corner of the vertex.</li>
      <li><b>Link</b> Six states; <i>U</i><sub>ℓ</sub> shifts a rishon from one end to the other.</li>
      <li><b>Singlet</b> Matter and rishon of one vertex, colour neutral.</li>
    </ol></div>
  {link_states()}
  <p class="f1d-eq"><span><i>E</i><sub>ℓ</sub>² = ¾&#8201;<i>n</i><sub>ℓ,L</sub>&#8201;<i>n</i><sub>ℓ,R</sub> = diag(0, ¾, ¾, ¾, ¾, 0)</span><em>Eq. (II.7)</em></p>
  <p>The electric operator vanishes on the two flux-free states and equals ¾ on the four active ones. Every hop moves a
     rishon along with the fermion, so the imbalance of each vertex and the particle number are conserved:</p>
  <p class="f1d-eq"><span>[<i>H</i>, <i>D</i><sub><i>v</i></sub>] = [<i>H</i>, <i>N</i>] = 0,&#8195;<i>D</i><sub><i>v</i></sub> = <i>n</i><sub><i>v</i></sub> − ∑<sub>ℓ at <i>v</i></sub> <i>n</i><sub>ℓ,<i>v</i></sub></span><em>Eq. (II.5)</em></p>
  <p class="f1d-fine">No determinant term: the local algebra is su(2) ⊕ u(1), a U(2)-type quantum link structure. The link is the
     two-rishon representation itself, not a Kogut–Susskind link cut off at some electric field.</p>
  <h5>The Six Terms Of <i>H</i></h5>
  {ham_terms()}
  <h5>Reading The Lattice</h5>
  <ul class="f1d-key">{leg}</ul>
  <p class="f1d-fine">Singlet notation after Halimeh <i>et al.</i>, PRX Quantum <b>5</b>, 030358 (2024).</p>
</section>'''
    sector = f'''<section class="f1d-sec" id="f1d-sector" data-in aria-labelledby="f1d-h-sector">
  <p class="f1d-k">Patch And Sector</p>
  <h4 id="f1d-h-sector">C<sub>2</sub>: Twelve Vertices, Thirteen Links, Two Hexagons</h4>
  <p>The classical sources <i>q</i><sup>3</sup> = +1 and −1 sit on the A vertices 1 and 3, four links apart. They are present
     throughout: the string is prepared or broken inside an existing source sector, not created by the time evolution.</p>
  {sector_table()}
  <p>The corridor 1–7–2–8–3 (links ℓ<sub>1</sub>, ℓ<sub>3</sub>, ℓ<sub>2</sub>, ℓ<sub>5</sub>) is part of the conserved labels: the source
     sector differs from the vacuum at exactly these five vertices. It is declared with the sector, not found by the dynamics.</p>
  <p class="f1d-fine">The lattice of this figure stretches the corridor across the whole patch, from vertex 1 to vertex 12, to show the string end to
     end. Its labels follow from the same rule; all numbers belong to the <i>R</i> = 4 sector above.</p>
  <h5>Why It Can Be Solved Exactly</h5>
  {funnel()}
  <p class="f1d-fine">Logarithmic scale. Local intertwiners reduce the fixed-label product basis to the physical block, with no
     energy cutoff.</p>
  <dl class="f1d-facts">
    <div><dt>Couplings</dt><dd><i>t</i><sub>h</sub> = 1, <i>g</i>² = 2, <i>κ</i> = 0, <i>λ</i> = <i>μ</i> = 20</dd></div>
    <div><dt>Units</dt><dd>Energies in <i>J</i> ≡ <i>t</i><sub>h</sub>, times in <i>ħ</i>/<i>J</i>, <i>a</i> = 1 link</dd></div>
    <div><dt>Propagation</dt><dd>Untruncated in the complete sector: matrix exponential for the quench, fourth-order
        commutator-free Magnus scheme with Δ<i>t</i> = 0.025 for the ramp</dd></div>
    <div><dt>First Gap</dt><dd>5.549 <i>J</i> at <i>m</i> = 4, 0.757 <i>J</i> at <i>m</i> = 0.5</dd></div>
  </dl>
</section>'''
    results = f'''<section class="f1d-sec" id="f1d-results" data-in aria-labelledby="f1d-h-results">
  <p class="f1d-k">Protocols And Results</p>
  <h4 id="f1d-h-results">Two Mass Protocols, One Sector</h4>
  <div class="f1d-proto">
    <h5>Formation Ramp <span><i>m</i>(<i>t</i>) = 0.5 + 3.5&#8201;<i>t</i>/4,&#8194;0 ≤ <i>t</i> ≤ 4</span></h5>
    <ul class="f1d-big">
      <li><b>0.029 → 0.477</b><span><i>P</i><sub>conn</sub> · From The <i>m</i> = 0.5 Ground State</span></li>
      <li><b>× 2.8</b><span><i>τ</i><sub>E</sub><sup>resp</sup> · To 0.454 <i>J</i>/<i>a</i></span></li>
      <li><b>0.467</b><span>Overlap With The <i>m</i> = 4 Ground State</span></li>
    </ul>
    <p>Electric response and connectivity grow together. At the end, connected and one-endpoint flux-free configurations
       carry nearly equal weight, about 0.48 each: formation is supported as a response, not certified as a pure flux tube.</p>
  </div>
  <div class="f1d-proto">
    <h5>Breaking Quench <span><i>m</i>: 4 → 0.5 at <i>t</i> = 0</span></h5>
    <ul class="f1d-big">
      <li><b>−96 %</b><span><i>P</i><sub>conn</sub>: 0.932 → 0.034 At <i>t</i> = 1.75</span></li>
      <li><b>−85 %</b><span><i>τ</i><sub>E</sub><sup>resp</sup>: 0.708 → 0.106 At <i>t</i> = 1.6</span></li>
      <li><b>74 %</b><span>Weight With A Flux-Free Endpoint At <i>t</i> = 1.75</span></li>
    </ul>
    <p>The weight moves to flux-free matter at the sources; 0.22 stays disconnected with neither endpoint flux free. Between
       <i>t</i> = 2 and <i>t</i> = 20 the connected flux remains suppressed, <i>P</i><sub>conn</sub> = 0.04–0.13.</p>
  </div>
  <div class="f1d-tb-w"><table class="f1d-tb">
    <caption>Characteristic values of the exact evolution (<i>t</i> in <i>ħ</i>/<i>J</i>, <i>τ</i><sub>E</sub><sup>resp</sup> in <i>J</i>/<i>a</i>)</caption>
    <thead><tr><th scope="col">Protocol</th><th scope="col"><i>t</i></th><th scope="col"><i>τ</i><sub>E</sub><sup>resp</sup></th><th scope="col"><i>P</i><sub>conn</sub></th>
      <th scope="col"><i>P</i><sub>1ff</sub></th><th scope="col"><i>P</i><sub>2ff</sub></th><th scope="col"><i>P</i><sub>0ff</sub></th></tr></thead>
    <tbody>{tb}</tbody></table></div>
  <p class="f1d-fine">Cross-checks: an independent second propagation agrees within 8.5 × 10<sup>−14</sup> <i>J</i>/<i>a</i> (quench) and
     1.6 × 10<sup>−9</sup> <i>J</i>/<i>a</i> (ramp); Gauss-exact tensor-network runs agree within 5.7 × 10<sup>−11</sup> <i>J</i>/<i>a</i>.</p>
</section>'''
    return mechanism() + model + sector + results

def foot():
    return f'''<footer class="f1d-foot" data-in>
  <div class="f1d-exact">
    <p class="f1d-k">What Is Exact Here</p>
    <ul>
      <li><b>Exact</b> Every curve and every number: untruncated propagation in the full sector of 27,580 states, on an output grid of 0.025 <i>ħ</i>/<i>J</i>.</li>
      <li><b>Representative</b> The lattice. A quantum state is a superposition, so each frame shows one configuration of the class named
          on the stage, next to that class's exact weight. Every configuration it rests on is checked against Gauss's law,
          <i>n</i><sub>L</sub> + <i>n</i><sub>R</sub> = 2 and the sector labels of Eq. (II.9).</li>
      <li><b>Illustration</b> The lattice places the sources at the two ends of the patch, a schematic corridor of seven links; the data are
          those of the thesis sector with the sources on vertices 1 and 3. The glueball resonance needs <i>κ</i> &gt; 0, while the dynamics is
          computed at <i>κ</i> = 0. Placing and removing the sources changes the sector. The quench starts from the <i>m</i> = 4 ground
          state, not from the end of the ramp.</li>
    </ul>
  </div>
  <p class="f1d-cite">Y. Evkaya, <i>QGP-Scope: Non-Abelian Gauge Dynamics in a (2+1)D SU(2) Honeycomb Quantum Link Model</i>, M.Sc. thesis,
     LMU Munich (2026). Full text available on request.</p>
</footer>'''

def dialog(stage, tl_html, table):
    head = ('<header class="f1d-head" data-in>'
            '<div class="f1d-ttl"><p class="f1d-eyebrow">Fig.&#8201;1</p><h3 id="f1d-title">Gauge Dynamics</h3>'
            '<p class="f1d-context">Flux-Tube Formation And String Breaking In A (2+1)D SU(2) Honeycomb Quantum Link Model</p></div>'
            '<nav class="f1d-nav" aria-label="Sections of the detailed view">'
            '<button type="button" data-go="f1d-evo">Now</button><button type="button" data-go="f1d-mech">Mechanism</button><button type="button" data-go="f1d-model">Model</button>'
            '<button type="button" data-go="f1d-sector">Sector</button><button type="button" data-go="f1d-results">Results</button></nav>'
            f'<button class="f1d-close" type="button" aria-label="Close the detailed view">{ICON_CLOSE}<span>Close</span><kbd>Esc</kbd></button></header>')
    stagebox = ('<div class="f1d-stagebox"><div class="f1d-frame" data-in aria-hidden="true"></div>'
                + stage +
                '<div class="f1d-step" data-in aria-live="off"><p class="f1d-step-k"><span data-v="stch"></span><i></i><span data-v="stk"></span><span class="f1d-de" data-v="de"></span></p>'
                '<p class="f1d-step-t" data-v="stt"></p>'
                '<p class="f1d-step-e"><span class="f1d-dots" data-v="dots" aria-hidden="true"></span></p></div>'
                '<p class="f1d-tag f1d-tag-b" data-in><span>Class Shown</span><b data-v="drawn">—</b>'
                '<small>Lattice: Schematic Corridor 1 → 12 · Weights: Exact, <i>R</i> = 4</small></p></div>')
    body = (f'<div class="f1d-body"><div class="f1d-left">{stagebox}{tl_html}</div>'
            f'<div class="f1d-right" tabindex="-1"><div id="f1d-evo" class="f1d-anchor"></div>{now_card()}{ham_card()}{sections(table)}{foot()}</div></div>')
    return ('<div class="f1d-ov" id="f1d" hidden><div class="f1d-bd"></div>'
            '<div class="f1d-shell" role="dialog" aria-modal="true" aria-labelledby="f1d-title">' + head + body + '</div></div>')
