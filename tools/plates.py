"""Figure plates for the dialogs (Fig. 3-11), in the visual language of Fig. 1.

Every plate has the same anatomy as the hero figures: a header (boxed FIG number, title, italic context), the drawing,
a legend row and a source note.  The drawings share one vocabulary with Fig. 1:
  turquoise  electric flux, matter, established work      gold   plaquette / loop physics, developing directions
  ivory      static sources, external inputs               dashed outline   one object (cluster, string, group)
  mono caps  annotation headline, italic serif subline, thin leader ending in a dot on its target
  labels sit on a halo of the plate colour, so lines pass behind them.
The heat-engine plate (Fig. 9) is computed in this file from the published level formulas of the article (he_levels,
he_cycle); nothing in it is copied from the article's figures.
The poster plate (Fig. 11) is computed in this file from the regular Bessel solutions of the Wheeler-DeWitt equation with
normalised densities (cx_rho, cx_measures); nothing in it is copied from the poster's figures.
The detector plate (Fig. 12) is drawn in this file: the pulse pair from parameters read off the report's oscilloscope record
(MU_PULSE_*, MU_GATE_*), the timer range from the component values of its schematic (mu_timer_f); no figure or photograph
of the report is reproduced.
The B.Sc. plate (Fig. 10) is computed in this file from the free-fermion dispersion of the chain in the Hermitian limit
(bs_eps, bs_entropy, bs_stationary) with the coupling sets of the thesis; nothing in it is copied from the thesis's figures.
The M.Sc. plate (Fig. 7) is drawn from the exact data tabulated in the thesis (Tables A.8-A.9, III.1, III.3) and the exact
real-time source classes of tools/rt_data.json, on the C2 embedding of thesis Fig. II.1 (vertex and link numbers as there).
"""
import html, math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fig1_geom as fig1  # noqa: E402  (geometry, exact storyboard state, real-time data, outline contour)

# ---------------------------------------------------------------- helpers
def n1(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")
def T(x, y, s, cls="pl-t", anchor="middle", extra=""):
    return f'<text class="{cls}" x="{n1(x)}" y="{n1(y)}" text-anchor="{anchor}"{extra}>{s}</text>'
def sub(b, i, cls="pl-sub"):
    return f'{b}<tspan class="{cls}" dy="3">{i}</tspan><tspan dy="-3"> </tspan>'
def sup(b, i, cls="pl-sub"):
    return f'{b}<tspan class="{cls}" dy="-5">{i}</tspan><tspan dy="5"> </tspan>'
def L(a, b, cls):
    return f'<path class="{cls}" d="M{n1(a[0])} {n1(a[1])}L{n1(b[0])} {n1(b[1])}"/>'
def PL(pts, cls, closed=False):
    return f'<path class="{cls}" d="M' + "L".join(f"{n1(x)} {n1(y)}" for x, y in pts) + ("Z" if closed else "") + '"/>'
def C(c, r, cls):
    return f'<circle class="{cls}" cx="{n1(c[0])}" cy="{n1(c[1])}" r="{n1(r)}"/>'
def lead(a, b, dot=True):
    return L(a, b, "pl-lead") + (C(b, 1.15, "pl-ldot") if dot else "")
def callout(x, y, head, subline=None, anchor="start", cls=""):
    """mono-caps headline with an italic subline (the Fig. 1 caption style)"""
    out = T(x, y, head, f"pl-cap {cls}".strip(), anchor)
    if subline:
        out += T(x, y + 9.5, subline, f"pl-caps {cls}".strip(), anchor)
    return out
def panel(x, y, label, head, subline=None):
    """panel label (a), (b) ... with its headline"""
    return T(x, y, label, "pl-panel", "start") + callout(x + 20, y, head, subline)
def subsup(b, sb, sp, cls="pl-sub"):
    return (f'{b}<tspan class="{cls}" dy="-5">{sp}</tspan><tspan class="{cls}" dx="-{0.36 * len(sp) + 0.2:.2f}em" dy="8">{sb}</tspan>'
            f'<tspan dy="-3"> </tspan>')
def arrow_head(tip, ang, size=5.2, cls="pl-tip"):
    a = math.radians(ang); pts = [tip]
    for s in (-1, 1):
        b = a + math.pi + s * math.radians(26)
        pts.append((tip[0] + size * math.cos(b), tip[1] + size * math.sin(b)))
    return PL([pts[1], pts[0], pts[2]], cls, closed=True)
def arrow(a, b, cls="pl-arrow", head=5.2, hcls="pl-tip"):
    ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    return L(a, b, cls) + arrow_head(b, ang, head, hcls)
def circled(c, k, cls="pl-num"):
    return C(c, 6.2, f"{cls}-c") + T(c[0], c[1] + 2.3, str(k), cls)

def legend_item(icon, label):
    return f'<li>{icon}<span>{label}</span></li>'
ICON = {
    "vertex": '<svg viewBox="0 0 22 19" aria-hidden="true" class="pl-lg-v"><path d="M3.2 2.4 L18.8 2.4 L11 15.9 Z" class="f1-lg-tri"/>'
              '<circle cx="11" cy="7.4" r="2.1" class="f1-lg-s"/><circle cx="3.2" cy="2.4" r="2.1" class="f1-lg-s"/>'
              '<circle cx="18.8" cy="2.4" r="2.1" class="f1-lg-s f1-lg-s1"/><circle cx="11" cy="15.9" r="2.1" class="f1-lg-s f1-lg-s1"/></svg>',
    "singlet": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M5 6 H21" class="f1-lg-lobe"/><path d="M5 6 H21" class="f1-lg-lobec"/>'
               '<circle cx="5" cy="6" r="2.1" class="f1-lg-s f1-lg-s1"/><circle cx="21" cy="6" r="2.1" class="f1-lg-s f1-lg-s1"/></svg>',
    "tube": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M2 6 H24" class="f1-lg-tube"/></svg>',
    "outline": '<svg viewBox="0 0 30 14" aria-hidden="true"><rect x="1.5" y="1.5" width="27" height="11" rx="5.5" class="pl-lg-ol"/></svg>',
    "outline-gold": '<svg viewBox="0 0 30 14" aria-hidden="true"><rect x="1.5" y="1.5" width="27" height="11" rx="5.5" class="pl-lg-gc"/></svg>',
    "curve": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M2 9 C8 9 9 3 14 3 S20 6 24 6" class="pl-lg-curve"/></svg>',
    "curve-iv": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M2 9 C8 9 9 3 14 3 S20 6 24 6" class="pl-lg-curve-iv"/></svg>',
    "level": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M3 6 H23" class="pl-lg-level"/></svg>',
    "doublet": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M3 4.4 H23 M3 7.6 H23" class="pl-lg-doublet"/></svg>',
    "area": '<svg viewBox="0 0 26 14" aria-hidden="true"><path d="M4 3 H20 C23 6 22 9 20 11 H6 C3 8 3 6 4 3 Z" class="pl-lg-area"/></svg>',
    "site": '<svg viewBox="0 0 16 16" aria-hidden="true" class="pl-lg-sq"><circle cx="8" cy="8" r="4.2" class="pl-lg-site"/></svg>',
    "bond": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M2 6 H24" class="pl-lg-bond"/></svg>',
    "bond2": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M2 6 H24" class="pl-lg-bond2"/></svg>',
    "bond-gold": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M2 6 H24" class="pl-lg-bond-g"/></svg>',
    "track": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M2 6 H24" class="pl-lg-track"/></svg>',
    "photon": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M2 6 H24" class="pl-lg-photon"/></svg>',
    "signal": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M2 6 H20" class="pl-lg-signal"/><path d="M17 3 L22 6 L17 9" class="pl-lg-signal"/></svg>',
    "flow": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M2 6 H20" class="pl-lg-flow"/><path d="M17 3 L22 6 L17 9" class="pl-lg-flow"/></svg>',
    "est": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M2 6 H24" class="pl-lg-est"/><circle cx="24" cy="6" r="2.2" class="pl-lg-est-d"/></svg>',
    "dev": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M2 6 H24" class="pl-lg-dev"/><circle cx="24" cy="6" r="2.2" class="pl-lg-dev-d"/></svg>',
    "base": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M2 6 H24" class="pl-lg-base"/><circle cx="24" cy="6" r="2.2" class="pl-lg-base-d"/></svg>',
    "curve-gold": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M2 9 C8 9 9 3 14 3 S20 6 24 6" class="pl-lg-curve-g"/></svg>',
    "gold-disc": '<svg viewBox="0 0 16 16" aria-hidden="true" class="pl-lg-sq"><circle cx="8" cy="8" r="5.2" class="pl-lg-mg"/><circle cx="8" cy="8" r="2.9" class="pl-lg-site"/></svg>',
    "lost-ring": '<svg viewBox="0 0 16 16" aria-hidden="true" class="pl-lg-sq"><circle cx="8" cy="8" r="2.9" class="pl-lg-site"/><circle cx="8" cy="8" r="6.2" class="pl-lg-ml"/></svg>',
    "source": '<svg viewBox="0 0 18 18" aria-hidden="true" class="pl-lg-sq"><circle cx="9" cy="9" r="7.4" class="pl-lg-src"/><circle cx="9" cy="9" r="2.9" class="pl-lg-site"/></svg>',
    "doublet-gold": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M3 4.4 H23 M3 7.6 H23" class="pl-lg-doublet-g"/></svg>',
    "limit": '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="M2 6 H24" class="pl-lg-limit"/></svg>',
    "ring-est": '<svg viewBox="0 0 30 14" aria-hidden="true"><ellipse cx="15" cy="7" rx="13" ry="5.5" class="pl-lg-ol"/></svg>',
    "ring-dev": '<svg viewBox="0 0 30 14" aria-hidden="true"><ellipse cx="15" cy="7" rx="13" ry="5.5" class="pl-lg-gc"/></svg>',
}

def svg_wrap(vw, vh, body, title):
    return (f'<svg class="pl-svg" viewBox="0 0 {vw} {vh}" role="img" aria-label="{html.escape(title)}" focusable="false">'
            f'{body}</svg>')

def plate(fig, key, title, context, stage, legend, note, aria, kind="svg"):
    """the shared plate: header, stage (svg, or svg + html nodes for the maps), legend, source note"""
    tid = f"fig{fig}-title"
    lg = "".join(legend_item(ICON[i], lab) for i, lab in legend)
    cls = "plate plate-svg" if kind == "svg" else f"plate schematic schematic-{key}"
    return (f'<figure class="{cls} plate-{key}" aria-labelledby="{tid}">'
            f'<header class="diagram-header plate-header"><p class="diagram-eyebrow">Fig.&#8201;{fig}</p>'
            f'<h3 id="{tid}">{title}</h3><p class="diagram-context">{context}</p></header>'
            f'<div class="plate-stage{"" if kind == "svg" else " schematic-stage"}">{stage}</div>'
            f'<ul class="plate-legend">{lg}</ul>'
            f'<p class="plate-note">{note}</p>'
            f'<figcaption class="sr-only">{html.escape(aria)}</figcaption></figure>')


# ================================================================ Fig. 7: the C2 patch of the thesis
def lattice_state(u, dx, dy):
    """static drawing of the exact Fig. 1 state at storyboard time u (Gauss law checked in tools/fig1.py)"""
    F = fig1
    sample = lambda tid, typ: F.TR[f"{tid}:{typ}"].sample(u)
    out = [f'<g transform="translate({n1(dx)} {n1(dy)})">']
    # glows of the active corridor links, under everything
    for lid in F.T_LINKS:
        o = sample(f"f1-kg{lid}", "op")[0]
        if o > 0.01:
            d = F.seg(F.P[f"r{lid}L"], F.P[f"r{lid}R"])
            out.append(f'<g class="f1-kg" style="opacity:{o:.2f}"><path class="f1-kg1" d="{d}"/><path class="f1-kg2" d="{d}"/></g>')
    out.append("".join(f'<path class="f1-tri" d="{F.Pd(F.tri_pts(v))} Z"/>' for v in F.V))
    out.append("".join(f'<path class="f1-lk" d="{F.seg(F.P[f"r{lid}L"], F.P[f"r{lid}R"])}"/>' for lid in F.LINKS))
    for (lid, c) in F.AK:
        o = sample(f"f1-ak{lid}{c}", "op")[0]
        if o > 0.01:
            out.append(f'<path class="f1-ak f1-ak-{c}" d="{F.seg(F.P[f"r{lid}L"], F.P[f"r{lid}R"])}" style="opacity:{o:.2f}"/>')
    for name, d_ in F.LOBE.items():
        x1, y1, x2, y2 = sample(f"f1-lb-{name}", "ln")
        for c in d_["layers"]:
            o = sample(f"f1-lb-{name}-{c}", "op")[0]
            if o > 0.01:
                dd = f"M{x1:.2f} {y1:.2f}L{x2:.2f} {y2:.2f}"
                out.append(f'<g class="f1-lb f1-lb-{c}" style="opacity:{o:.2f}"><path class="f1-lo" d="{dd}"/>'
                           f'<path class="f1-lm" d="{dd}"/><path class="f1-lc" d="{dd}"/></g>')
    for s in F.OCC:
        x, y = F.P[s]; o = sample(f"f1-s-{s}", "occ")[0]
        out.append(f'<circle class="f1-sh" cx="{x:.2f}" cy="{y:.2f}" r="{F.RS + 2.3:.2f}" style="opacity:{max(0, o - 1):.2f}"/>'
                   f'<circle class="f1-sr" cx="{x:.2f}" cy="{y:.2f}" r="{F.RS:.2f}"/>'
                   f'<circle class="f1-sf" cx="{x:.2f}" cy="{y:.2f}" r="{F.RS - 0.25:.2f}" style="opacity:{F.fill_op(o):.2f}"/>')
    loops = F.ol_loops(u)
    if loops:
        d = F.ol_d(loops)
        out.append(f'<path class="f1-ol-g pl-olpath" d="{d}"/><path class="f1-ol-p pl-olpath" d="{d}"/>')
    for key, lab, q3, lx, qx, anc in (("Q", "Q", "+1", -11.5, -6, "end"), ("Qb", "Q̄", "−1", 11.5, 6, "start")):
        x, y = F.P[key]
        out.append(f'<circle class="f1-src" cx="{x:.2f}" cy="{y:.2f}" r="7.6"/><circle class="f1-srcs" cx="{x:.2f}" cy="{y:.2f}" r="{F.RS + 0.5:.2f}"/>')
        out.append(T(x + lx, y + 4.5, lab, "f1-srcl", anc) + T(x + qx, y + 22, f'{sup("q", "3")}= {q3}', "f1-srcq", anc))
    labels = [t for t in F.LBL if 'id="f1-l' not in t]          # link and vertex labels, without the runtime q labels
    out.append('<g class="pl-labels">' + "".join(labels) + '</g>')
    out.append('</g>')
    return "".join(out)


# ---------------------------------------------------------------- exact thesis data used by Fig. 7
# (thesis "QGP-Scope", LMU 2026; g^2 = 2, kappa = 0, lambda = mu = 20, sources at vertices 1 and 3, R = 4)
# Table A.8: source-minus-vacuum electric Casimir response rho_l on the thirteen links at m = 4 and m = 0.5
TH_RHO = {4: {1: 0.70531934, 2: 0.70630646, 3: 0.7065391, 4: 0.0013261548, 5: 0.70807574, 6: -0.00012005789,
              7: 0.0024694116, 8: -0.00010769821, 9: -0.00010050153, 10: 0.0022687368, 11: 3.0411047e-6,
              12: 8.5033409e-6, 13: -6.1976641e-5},
          0.5: {1: 0.03046662, 2: 0.0093773588, 3: 0.20266432, 4: 0.11909735, 5: 0.3169782, 6: 0.0075523717,
                7: -0.022564224, 8: 0.0089359441, 9: 0.0038888805, 10: -0.02528686, 11: 0.0077136164, 12: 0.0013189,
                13: -0.017026958}}
# Table A.9: source-minus-vacuum matter response Delta n_v on the twelve vertices
TH_DN = {4: {1: -0.025412435, 2: -0.043877224, 3: -0.022202493, 4: 0.0032984462, 5: 0.0028838983, 6: -7.0572185e-5,
             7: 0.043796704, 8: 0.042918034, 9: -0.0017784037, 10: 0.00030940109, 11: 0.00013891844, 12: -4.27365e-6},
         0.5: {1: 0.42887889, 2: 0.39944461, 3: 0.19233986, 4: -0.017188806, 5: -0.016206216, 6: -0.0088113511,
               7: -0.27313116, 8: -0.4178993, 9: -0.22424711, 10: -0.025279719, 11: -0.020625142, 12: -0.017274554}}
# Table III.3: static source potential V_D(R) of the primary sectors (J)
TH_VD = {4: [(2, 2.063), (4, 4.115), (6, 6.177)], 0.5: [(2, 2.130), (4, 3.082), (6, 3.585)]}
# Table A.4: the thirteen-mass ladder at R = 4
TH_M = [0.25, 0.5, 0.75, 1, 1.125, 1.25, 1.375, 1.5, 1.75, 2, 2.5, 3, 4]
TH_PCONN = [0.014469757, 0.028903779, 0.061403403, 0.14339623, 0.21871283, 0.3150386, 0.41579532, 0.50553692,
            0.6383008, 0.72439944, 0.82418507, 0.87803908, 0.93166509]
TH_PBOTH = [0.18405594, 0.15991894, 0.12994132, 0.09258069, 0.070966306, 0.050088713, 0.033324579, 0.021842285,
            0.010052661, 0.0052799673, 0.0019558381, 0.00091363463, 0.0002843493]


# ================================================================ Fig. 7: source response on the C2 patch of the thesis
def c2_map(ox, oy, s, mass):
    """the C2 patch in the unit-bond embedding of thesis Fig. II.1, with the exact source-minus-vacuum responses:
    links glow with rho_l > 0 (common scale 0.708), vertices carry a gold disc for Delta n_v > 0 and a dashed ring for
    Delta n_v < 0 (radius ~ sqrt|Delta n|, common scale 0.43); A sites are circles, B sites squares; sources at 1 and 3"""
    P = {v: (ox + (x - 186) * s, oy + (y - 582) * s) for v, (x, y) in fig1.RAW.items()}
    rho, dn = TH_RHO[mass], TH_DN[mass]
    out = []
    for lid, (a, b) in fig1.LINKS.items():                      # glows first, under everything
        o = max(0.0, rho[lid]) / 0.708
        if o > 0.012:
            d = f"M{n1(P[a][0])} {n1(P[a][1])}L{n1(P[b][0])} {n1(P[b][1])}"
            out.append(f'<g class="f1-kg" style="opacity:{min(1, o):.2f}"><path class="f1-kg1" d="{d}"/><path class="f1-kg2" d="{d}"/></g>')
    for lid, (a, b) in fig1.LINKS.items():
        out.append(L(P[a], P[b], "f1-lk"))
        o = max(0.0, rho[lid]) / 0.708
        if o > 0.012:
            out.append(f'<path class="f1-ak f1-ak-t" d="M{n1(P[a][0])} {n1(P[a][1])}L{n1(P[b][0])} {n1(P[b][1])}" style="opacity:{min(1, 0.25 + o):.2f}"/>')
    for v, p in P.items():
        x = dn[v]
        if x > 0.008:                                           # matter gained: gold disc behind the site
            out.append(C(p, 2.3 + 4.6 * math.sqrt(x / 0.43), "pl-mg"))
    for v, p in P.items():
        r = 2.9
        if v in fig1.A_SITES:
            out.append(C(p, r, "f1-sr pl-msite"))
        else:
            out.append(f'<rect class="f1-sr pl-msite" x="{n1(p[0] - r * 0.9)}" y="{n1(p[1] - r * 0.9)}" width="{n1(r * 1.8)}" height="{n1(r * 1.8)}"/>')
        x = dn[v]
        if x < -0.008:                                          # matter lost: dashed ring, opacity with |Delta n|
            out.append(f'<circle class="pl-ml" cx="{n1(p[0])}" cy="{n1(p[1])}" r="{n1(3.6 + 4.6 * math.sqrt(-x / 0.43))}" '
                       f'style="opacity:{min(1, 0.35 + 1.6 * -x):.2f}"/>')
    for v in (1, 3):                                            # the two classical sources
        out.append(C(P[v], 9.4, "f1-src"))
    lab = []
    for v, p in P.items():
        dy = 12.5 if v in (1, 2, 3) else (-7.5 if v in (10, 11, 12) else 11.5)
        dx = 0 if v in (1, 2, 3, 10, 11, 12) else (-7 if v in (4, 5, 6) else 7)
        if v in (4, 5, 6):
            dx, dy = -7.5, 3
        if v in (7, 8, 9):
            dx, dy = 0, 12.5
        lab.append(T(p[0] + dx, p[1] + dy, str(v), "pl-num-t pl-vid"))
    out.append('<g class="pl-labels">' + "".join(lab) + '</g>')
    q = '<g class="pl-labels">'
    q += T(P[1][0], P[1][1] + 24, f'{sup("q", "3")}= +1', "pl-ts pl-ti pl-srcq")
    q += T(P[3][0], P[3][1] + 24, f'{sup("q", "3")}= −1', "pl-ts pl-ti pl-srcq")
    out.append(q + '</g>')
    return "".join(out)

def chart_axes(ax0, ax1, ay0, ay1):
    return L((ax0, ay1), (ax1, ay1), "pl-ax") + L((ax0, ay1), (ax0, ay0), "pl-ax")

def fig7():
    W_, H_ = 600, 384
    o = []
    # ---- (a), (b): response maps at heavy and light mass
    s = 0.455
    for k, (ox, mass, head, subline, stats) in enumerate((
            (36, 4, "m = 4 · STRING-LIKE", "electric response along the corridor",
             f'{sub("P", "conn")}= 0.932 · {sub("P", "both")}= 0.0003'),
            (334, 0.5, "m = 0.5 · SCREENING-LIKE", "matter rearranges around the sources",
             f'{sub("P", "conn")}= 0.029 · {sub("P", "both")}= 0.160'))):
        x0 = 14 + 298 * k
        o.append(panel(x0, 18, "(a)" if k == 0 else "(b)", head, subline))
        o.append(c2_map(ox, 54, s, mass))
        o.append(T(x0 + 20, 186, stats, "pl-ts pl-ti", "start"))
    o.append(L((306, 10), (306, 192), "pl-rule"))
    # ---- lower row: three exact data panels
    y0 = 214
    o.append(L((14, y0 - 12), (586, y0 - 12), "pl-rule"))
    for x in (202, 398):
        o.append(L((x, y0), (x, 374), "pl-rule"))
    ay0, ay1 = y0 + 42, y0 + 132
    # (c) static potential V_D(R)
    o.append(panel(14, y0 + 6, "(c)", "STATIC POTENTIAL", f'{sub("V", "D")}(R) at R = 2, 4, 6'))
    ax0, ax1 = 40, 184
    X = lambda R: ax0 + (ax1 - ax0) * (R - 1.4) / (6.6 - 1.4)
    Y = lambda v: ay1 - (ay1 - ay0) * v / 6.6
    o.append(chart_axes(ax0, ax1, ay0, ay1))
    for v in (0, 3, 6):
        o.append(T(ax0 - 4, Y(v) + 2.6, str(v), "pl-num-t", "end"))
    for R in (2, 4, 6):
        o.append(L((X(R), ay1), (X(R), ay1 + 3), "pl-ax") + T(X(R), ay1 + 12, str(R), "pl-num-t"))
    o.append(T(ax1 + 5, ay1 + 3, "R", "pl-t pl-ti", "start") + T(ax0 + 2, ay0 - 5, "J", "pl-num-t", "start"))
    for mass, cls, dcls in ((4, "pl-curve", "pl-dot-q"), (0.5, "pl-curve-iv", "pl-dot-iv")):
        pts = [(X(R), Y(v)) for R, v in TH_VD[mass]]
        o.append(PL(pts, cls) + "".join(C(p, 2.1, dcls) for p in pts))
    o.append(T(X(3.0) - 3, Y(3.4) - 6, "slope 1.03 J/a", "pl-ts pl-ti pl-tq", "end"))
    o.append(T(X(5.0), Y(3.33) + 13, "slope −47%", "pl-ts pl-ti pl-tiv", "middle"))
    o.append(T(X(6) - 6, Y(6.177) + 2.5, "m = 4", "pl-ts pl-ti pl-tq", "end"))
    o.append(T(X(6) + 1, Y(3.585) - 7, "m = 0.5", "pl-ts pl-ti pl-tiv", "end"))
    # (d) the thirteen-mass ladder at R = 4
    o.append(panel(210, y0 + 6, "(d)", "MASS LADDER", "R = 4 · thirteen ground states"))
    ax0, ax1 = 232, 380
    X = lambda m: ax0 + (ax1 - ax0) * m / 4.2
    Y = lambda p: ay1 - (ay1 - ay0) * p
    o.append(f'<rect class="pl-band" x="{n1(X(1.375))}" y="{n1(ay0)}" width="{n1(X(1.5) - X(1.375))}" height="{n1(ay1 - ay0)}"/>')
    o.append(L((ax0, Y(0.5)), (ax1, Y(0.5)), "pl-half"))
    o.append(chart_axes(ax0, ax1, ay0, ay1))
    o.append(T(ax0 - 4, ay0 + 2.6, "1", "pl-num-t", "end") + T(ax0 - 4, ay1 + 2.6, "0", "pl-num-t", "end"))
    for m in (0, 1, 2, 3, 4):
        o.append(L((X(m), ay1), (X(m), ay1 + 3), "pl-ax") + T(X(m), ay1 + 12, str(m), "pl-num-t"))
    o.append(T(ax1 + 5, ay1 + 3, "m", "pl-t pl-ti", "start"))
    for ys, cls, dcls in ((TH_PCONN, "pl-curve", "pl-dot-q"), (TH_PBOTH, "pl-curve-g", "pl-dot-g")):
        pts = [(X(m), Y(p)) for m, p in zip(TH_M, ys)]
        o.append(PL(pts, cls) + "".join(C(p, 1.55, dcls) for p in pts))
    o.append(T(X(2.55), Y(0.86) - 8, sub("P", "conn"), "pl-ts pl-ti pl-tq", "end"))
    o.append(T(X(0.42), Y(0.18) - 7, sub("P", "both"), "pl-ts pl-ti pl-tg", "start"))
    o.append(T(X(1.44), ay1 + 23, "½ at m ≈ 1.49", "pl-ts pl-ti", "middle"))
    # (e) breaking quench, exact data of thesis Fig. IV.1
    o.append(panel(406, y0 + 6, "(e)", "BREAKING QUENCH", "m: 4 → 0.5 at t = 0 · exact"))
    ax0, ax1 = 428, 576
    X = lambda t: ax0 + (ax1 - ax0) * t / 2
    q = fig1.RT["q"]
    o.append(L((X(1.75), ay0), (X(1.75), ay1), "pl-half"))
    o.append(chart_axes(ax0, ax1, ay0, ay1))
    o.append(T(ax0 - 4, ay0 + 2.6, "1", "pl-num-t", "end") + T(ax0 - 4, ay1 + 2.6, "0", "pl-num-t", "end"))
    for t in (0, 1, 2):
        o.append(L((X(t), ay1), (X(t), ay1 + 3), "pl-ax") + T(X(t), ay1 + 12, str(t), "pl-num-t"))
    o.append(T(ax1 + 5, ay1 + 3, "t", "pl-t pl-ti", "start"))
    o.append(PL([(X(t), Y(p)) for t, p in zip(q["t"], q["conn"])], "pl-curve"))
    o.append(PL([(X(t), Y(a + b)) for t, a, b in zip(q["t"], q["f1"], q["f2"])], "pl-curve-g"))
    o.append(T(X(0.2), Y(0.93) - 5, sub("P", "conn"), "pl-ts pl-ti pl-tq", "start"))
    o.append(T(X(1.0), Y(0.70) - 9, sub("P", "≥1ff"), "pl-ts pl-ti pl-tg", "end"))
    o.append(T(ax1 + 2, ay1 + 23, "minimum at t = 1.75", "pl-ts pl-ti", "end"))
    body = "".join(o)
    stage = svg_wrap(W_, H_, body, "C2 patch of the thesis with the exact source-minus-vacuum electric and matter responses at "
                     "m = 4 and m = 0.5, the static potential at R = 2, 4, 6, the thirteen-mass connectivity ladder and the "
                     "breaking-quench probabilities")
    return plate(7, "msc", "Source Response on the C₂ Patch", "exact sector data · two-rishon SU(2) links, g² = 2, κ = 0", stage,
                 [("tube", "electric response ρ<sub>ℓ</sub> &gt; 0 · connectivity P<sub>conn</sub>"),
                  ("gold-disc", "matter gained, Δn<sub>v</sub> &gt; 0"),
                  ("lost-ring", "matter lost, Δn<sub>v</sub> &lt; 0"),
                  ("curve-gold", "flux-free matter at the sources: P<sub>both</sub>, P<sub>≥1ff</sub>"),
                  ("source", "static source, q³ = ±1")],
                 'Exact data of the thesis, source minus vacuum where stated: (a, b) Tables A.8–A.9, after Fig. II.1; '
                 '(c) Table III.3; (d) Table III.1; (e) Fig. IV.1. Energies in units of J = t<sub>h</sub>, times in ħ/J.',
                 "Fig. 7: exact source response on the C2 patch of the thesis: response maps at heavy and light mass, "
                 "static potential, thirteen-mass ladder and breaking quench.")


# ================================================================ Fig. 9: the quantum heat engine
# Model of Evkaya, Ökcü & Aydiner, Int. J. Theor. Phys. 62, 237 (2023): one particle with position-dependent mass M(x) in
# V(x) = M(x) w^2 x^2 / 2, closed by one hard wall (x > a, M = a m/(x - a)) or by two (a < x < b, M = a b m/((x - a)(b - x))).
# Everything drawn in Fig. 8 is computed here from the published level formulas with the article's parameters; no figure
# of the article is reproduced.  Energies are kept in kelvin (E / k_B).
HE_HBAR, HE_KB, HE_M, HE_NM = 1.054571817e-34, 1.380649e-23, 9.11e-31, 1e-9

def he_levels(w, a, b=None, nmax=4000):
    """open-well levels E_n / k_B: one wall at a (b is None) or two walls at a < b"""
    if b is None:
        return [(HE_HBAR * w * (n + 0.5) + 2 * HE_M * w * w * a * a) / HE_KB for n in range(nmax)]
    k, q = (b + a) / (b - a) * HE_HBAR * w, HE_HBAR ** 2 / (2 * HE_M * a * b)
    c0 = 2 * HE_M * w * w * a * a * b * b / (b - a) ** 2
    return [(k * (n + 0.5) + q * n * (n + 1) + c0) / HE_KB for n in range(nmax)]

def he_state(E, g, T):
    """(ln Z, U / k_B, S / k_B) of the levels E with uniform degeneracy g at temperature T"""
    e0 = E[0]; z = u = 0.0
    for e in E:
        x = math.exp(-(e - e0) / T)
        if x < 1e-18:
            break
        z += x; u += e * x
    u /= z
    lnz = math.log(g * z) - e0 / T
    return lnz, u, lnz + u / T

def he_cycle(w, a, b=None, Th=2.0, Tc=1.0):
    """work W / k_B (kelvin), efficiency and the corner entropies S / k_B of the cycle A-B-C-D.  The divided well keeps the
    odd levels of the open well, each two-fold degenerate."""
    E = he_levels(w, a, b); Ed = E[1::2]
    A, B, C_, D = he_state(E, 1, Th), he_state(Ed, 2, Th), he_state(Ed, 2, Tc), he_state(E, 1, Tc)
    qab, qcd, qbc, qda = Th * (B[2] - A[2]), Tc * (D[2] - C_[2]), C_[1] - B[1], A[1] - D[1]
    W = qab + qbc + qcd + qda
    return W, W / (qab + qda), (A[2], B[2], C_[2], D[2])

def he_V(x, w, a, b):
    """two-wall potential V(x) / k_B in kelvin"""
    return a * b * HE_M * w * w * x * x / (2 * (x - a) * (b - x)) / HE_KB

def supx(b, i, d=3.4):
    return f'{b}<tspan class="pl-sub" dy="-{d}">{i}</tspan><tspan dy="{d}"> </tspan>'

def fig9():
    W_, H_ = 600, 384
    o = []
    nm, ln2 = HE_NM, math.log(2)
    w0, a0, b0 = 1e12, 10 * nm, 30 * nm
    s_1 = supx("s", "−1")
    # ---- (a) the two-wall well, its exact levels, and the pairing produced by the barrier
    o.append(panel(14, 18, "(a)", "THE WELL AND ITS LEVELS", f'two walls · a = 10 nm, b = 30 nm, ω = {supx("10", "12")}{s_1}'))
    Emax = 176.0
    X = lambda x: 50 + 122 * (x - a0) / (b0 - a0)
    Y = lambda e: 178 - 130 * e / Emax
    xs = [a0 + (b0 - a0) * i / 1200 for i in range(1, 1200)]
    Vs = [he_V(x, w0, a0, b0) for x in xs]
    o.append(L((X(a0), Y(0)), (X(b0), Y(0)), "pl-ax"))
    for xw in (a0, b0):
        o.append(L((X(xw), Y(0) + 3), (X(xw), Y(Emax) - 2), "pl-wall"))
    for e in (0, 50, 100, 150):
        o.append(L((X(a0) - 3, Y(e)), (X(a0), Y(e)), "pl-ax") + T(X(a0) - 6, Y(e) + 2.5, f"{e} K" if e else "0", "pl-num-t", "end"))
    o.append(T(X(a0) - 5, Y(Emax) + 3, f'E/{sub("k", "B")}', "pl-ts pl-ti", "end"))
    o.append(T(X(a0), Y(0) + 13, "a", "pl-t pl-ti") + T(X(b0), Y(0) + 13, "b", "pl-t pl-ti") + T((X(a0) + X(b0)) / 2, Y(0) + 13, "x", "pl-ts pl-ti"))
    E = he_levels(w0, a0, b0)[:6]
    xc0, xc1, xd0, xd1 = 198, 226, 252, 284                       # the two columns of the level diagram
    for n, e in enumerate(E):
        inside = [x for x, v in zip(xs, Vs) if v < e]
        odd = n % 2 == 1
        o.append(L((X(inside[0]) + 1, Y(e)), (X(inside[-1]) - 1, Y(e)), "pl-lev-o" if odd else "pl-lev-e"))
        o.append(L((X(inside[-1]) + 2, Y(e)), (xc0 - 9, Y(e)), "pl-half"))
        o.append(T(xc0 - 3.5, Y(e) + 2.4, str(n), "pl-num-t", "end"))
        o.append(L((xc0, Y(e)), (xc1, Y(e)), "pl-lev-o" if odd else "pl-lev-e"))
        if odd:                                                    # stays, and becomes two-fold
            o.append(L((xc1 + 2, Y(e)), (xd0 - 2, Y(e)), "pl-conn"))
            o.append(L((xd0, Y(e) - 1.5), (xd1, Y(e) - 1.5), "pl-lev-o") + L((xd0, Y(e) + 1.5), (xd1, Y(e) + 1.5), "pl-lev-o"))
            o.append(T(xd1 + 4, Y(e) + 2.5, "×2", "pl-num-t pl-tg", "start"))
        else:                                                      # lifted onto the odd level above
            o.append(arrow((xc1 + 2, Y(e)), (xd0 - 3, Y(E[n + 1]) + 3.2), "pl-conn", 3.6, "pl-tip-c"))
    curve = [(X(x), Y(v)) for x, v in zip(xs, Vs) if v <= Emax]
    o.append(PL(curve, "pl-curve"))
    o.append(T(X(15.2 * nm), Y(11), "V(x)", "pl-ts pl-ti pl-tq"))
    o.append(T((xc0 + xc1) / 2, Y(Emax) + 2, "open", "pl-ts pl-ti") + T((xd0 + xd1) / 2, Y(Emax) + 2, "divided", "pl-ts pl-ti"))
    o.append(T(xc0 - 3.5, Y(Emax) + 2, "n", "pl-ts pl-ti", "end"))
    o.append(L((306, 10), (306, 192), "pl-rule"))
    # ---- (b) the cycle in the T-S plane, one-wall well, exact entropies
    o.append(panel(314, 18, "(b)", "CYCLE IN THE T–S PLANE", "one wall · baths at 2 K and 1 K · enclosed area = W"))
    SX = lambda s: 348 + 178 * s
    TY = lambda t: 178 - 72 * (t - 0.52)
    o.append(L((SX(0), TY(0.52)), (SX(1.17), TY(0.52)), "pl-ax") + L((SX(0), TY(0.52)), (SX(0), TY(2.3)), "pl-ax"))
    for t, lab in ((1, sub("T", "c")), (2, sub("T", "h"))):
        o.append(L((SX(0) - 3, TY(t)), (SX(0), TY(t)), "pl-ax") + T(SX(0) - 6, TY(t) + 3, lab, "pl-ts pl-ti", "end"))
    for s, lab in ((0, "0"), (ln2, "ln 2"), (1, "1")):
        o.append(L((SX(s), TY(0.52)), (SX(s), TY(0.52) + 3), "pl-ax") + T(SX(s), TY(0.52) + 12, lab, "pl-num-t"))
    o.append(T(SX(1.17) + 4, TY(0.52) + 3, f'S/{sub("k", "B")}', "pl-ts pl-ti", "start") + T(SX(0), TY(2.3) - 5, "T", "pl-ts pl-ti"))
    o.append(PL([(SX(0), TY(2)), (SX(ln2), TY(2)), (SX(ln2), TY(1)), (SX(0), TY(1))], "pl-ideal", closed=True))
    def loop(w):
        hw = HE_HBAR * w / HE_KB
        Eo = [hw * (n + 0.5) for n in range(3000)]; Ed = Eo[1::2]
        ts = [1 + k / 40 for k in range(41)]
        up = [(he_state(Eo, 1, t)[2], t) for t in ts]              # D -> A, open well heated
        down = [(he_state(Ed, 2, t)[2], t) for t in reversed(ts)]  # B -> C, divided well cooled
        return up, down
    for w, cls, fill in ((3e11, "pl-curve-g", None), (1e12, "pl-curve", "pl-area")):
        up, down = loop(w)
        pts = [(SX(s), TY(t)) for s, t in up + down]
        if fill:
            o.append(PL(pts, fill, closed=True))
        o.append(PL(pts, cls, closed=True))
        if fill:
            (sA, _), (sB, _), (sC, _), (sD, _) = up[-1], down[0], down[-1], up[0]
            o.append(arrow_head((SX((sA + sB) / 2) + 3, TY(2)), 0, 5) + arrow_head((SX((sC + sD) / 2) - 3, TY(1)), 180, 5))
            for lab, s, t, dx, dy in (("A", sA, 2, -1, -6), ("B", sB, 2, 3, -6), ("C", sC, 1, 6, 11), ("D", sD, 1, 6, 11)):
                o.append(C((SX(s), TY(t)), 1.9, "pl-dotc") + T(SX(s) + dx, TY(t) + dy, lab, "pl-num-t pl-tiv"))
    Wb, Wg = he_cycle(1e12, a0)[0], he_cycle(3e11, a0)[0]
    o.append(T(SX(0.4), TY(1.56), f'ω = {supx("10", "12")}{s_1}', "pl-ts pl-ti pl-tq"))
    o.append(T(SX(0.4), TY(1.56) + 11, f'W = {Wb:.2f} {sub("k", "B")}{sub("T", "c")}', "pl-ts pl-ti pl-tq"))
    o.append(T(SX(1.0), TY(1.33), f'3 × {supx("10", "11")}{s_1}', "pl-ts pl-ti pl-tg", "middle"))
    o.append(T(SX(1.0), TY(1.33) + 11, f'W = {Wg:.2f}', "pl-ts pl-ti pl-tg", "middle"))
    o.append(T(SX(0.19), TY(2) - 6, f'ideal: ±{sub("k", "B")}ln 2', "pl-ts pl-ti", "start"))
    # ---- lower row: three computed panels
    y0 = 214
    o.append(L((14, y0 - 12), (586, y0 - 12), "pl-rule"))
    for x in (202, 398):
        o.append(L((x, y0), (x, 374), "pl-rule"))
    ay0, ay1 = y0 + 42, y0 + 132
    axes = lambda ax0, ax1: L((ax0, ay1), (ax1, ay1), "pl-ax") + L((ax0, ay1), (ax0, ay0 - 4), "pl-ax")
    # (c) one wall: work and efficiency relative to their limits, against hbar w / k_B T_c
    o.append(panel(14, y0 + 6, "(c)", "ONE WALL · CLOSED FORM", f'W and η relative to their limits · {sub("T", "h")}= 2{sub("T", "c")}'))
    ax0, ax1 = 40, 184
    X = lambda x: ax0 + (ax1 - ax0) * x / 12
    Y = lambda v: ay1 - (ay1 - ay0) * v
    o.append(L((ax0, Y(1)), (ax1, Y(1)), "pl-half"))
    xm = HE_HBAR * 1e12 / HE_KB
    o.append(L((X(xm), ay1), (X(xm), Y(1)), "pl-half"))
    o.append(axes(ax0, ax1))
    o.append(T(ax0 - 4, Y(1) + 2.6, "1", "pl-num-t", "end") + T(ax0 - 4, ay1 + 2.6, "0", "pl-num-t", "end"))
    for x in (0, 4, 8, 12):
        o.append(L((X(x), ay1), (X(x), ay1 + 3), "pl-ax") + T(X(x), ay1 + 12, str(x), "pl-num-t"))
    grid = [0.05 + 11.95 * i / 160 for i in range(161)]
    cyc = [he_cycle(x * HE_KB / HE_HBAR, a0) for x in grid]
    o.append(PL([(X(x), Y(c[0] / ln2)) for x, c in zip(grid, cyc)], "pl-curve"))
    o.append(PL([(X(x), Y(2 * c[1])) for x, c in zip(grid, cyc)], "pl-curve-g"))
    cm = he_cycle(1e12, a0)
    o.append(C((X(xm), Y(cm[0] / ln2)), 1.9, "pl-dot-q") + C((X(xm), Y(2 * cm[1])), 1.9, "pl-dot-g"))
    o.append(T(X(2.7), Y(0.68), "η", "pl-ts pl-ti pl-tg", "end") + T(X(4.6), Y(0.56), "W", "pl-ts pl-ti pl-tq", "start"))
    o.append(T(X(xm) + 4, Y(0.56), f'ω = {supx("10", "12")}{s_1}', "pl-ts pl-ti", "start"))
    o.append(T(X(xm) + 4, Y(0.56) + 11, f'η  {2 * cm[1]:.2f}', "pl-ts pl-ti pl-tg", "start"))
    o.append(T(X(xm) + 4, Y(0.56) + 21, f'W  {cm[0] / ln2:.2f}', "pl-ts pl-ti pl-tq", "start"))
    o.append(T((ax0 + ax1) / 2, ay1 + 24, f'ħω / {sub("k", "B")}{sub("T", "c")}', "pl-ts pl-ti", "middle"))
    # (d) two walls: work against the inner wall position
    o.append(panel(210, y0 + 6, "(d)", "TWO WALLS · b = 30 nm", f'work against the inner wall · {sub("T", "h")}= 2 K, {sub("T", "c")}= 1 K'))
    ax0, ax1 = 234, 384
    X = lambda a: ax0 + (ax1 - ax0) * (a - 0.5) / 12
    Y = lambda v: ay1 - (ay1 - ay0) * v / 0.75
    o.append(L((ax0, Y(ln2)), (ax1, Y(ln2)), "pl-half"))
    o.append(axes(ax0, ax1))
    o.append(T(ax0 - 4, ay1 + 2.6, "0", "pl-num-t", "end") + T(ax0 - 4, Y(ln2) + 2.6, "ln 2", "pl-num-t", "end"))
    for a in (1, 4, 7, 10):
        o.append(L((X(a), ay1), (X(a), ay1 + 3), "pl-ax") + T(X(a), ay1 + 12, str(a), "pl-num-t"))
    agrid = [1 + 11 * i / 66 for i in range(67)]
    for w, cls, dcls in ((0.0, "pl-curve-iv", "pl-dot-iv"), (1e11, "pl-curve", "pl-dot-q"), (3e11, "pl-curve-g", "pl-dot-g")):
        o.append(PL([(X(a), Y(he_cycle(w, a * nm, b0)[0])) for a in agrid], cls))
        o.append("".join(C((X(a), Y(he_cycle(w, a * nm, b0)[0])), 1.7, dcls) for a in (1, 4, 7, 10)))
    o.append(T(X(12.3), Y(he_cycle(3e11, 12 * nm, b0)[0]) - 5, f'ω = 3 × {supx("10", "11")}{s_1}', "pl-ts pl-ti pl-tg", "end"))
    o.append(T(X(12.3), Y(he_cycle(1e11, 12 * nm, b0)[0]) - 5, f'{supx("10", "11")}{s_1}', "pl-ts pl-ti pl-tq", "end"))
    o.append(T(X(6.6), Y(he_cycle(0.0, 6.6 * nm, b0)[0]) + 14, "ω → 0", "pl-ts pl-ti pl-tiv", "end"))
    o.append(T(ax0 + 2, ay0 - 8, f'W / {sub("k", "B")}{sub("T", "c")}', "pl-ts pl-ti", "start"))
    o.append(T((ax0 + ax1) / 2, ay1 + 24, "inner wall a (nm)", "pl-ts pl-ti", "middle"))
    # (e) efficiency against the Carnot value as the hot bath is raised
    o.append(panel(406, y0 + 6, "(e)", "EFFICIENCY AGAINST CARNOT", f'{sub("T", "c")}= 1 K, ω = {supx("10", "12")}{s_1} · {sub("T", "h")}up to 10 K'))
    ax0, ax1 = 430, 578
    X = lambda c: ax0 + (ax1 - ax0) * c / 0.92
    Y = lambda v: ay1 - (ay1 - ay0) * v / 0.92
    o.append(L((X(0), Y(0)), (X(0.9), Y(0.9)), "pl-half"))
    o.append(axes(ax0, ax1))
    for v in (0, 0.5):
        o.append(T(ax0 - 4, Y(v) + 2.6, f"{v:g}", "pl-num-t", "end"))
        o.append(L((X(v), ay1), (X(v), ay1 + 3), "pl-ax") + T(X(v), ay1 + 12, f"{v:g}", "pl-num-t"))
    o.append(L((X(0.9), ay1), (X(0.9), ay1 + 3), "pl-ax") + T(X(0.9), ay1 + 12, "0.9", "pl-num-t"))
    ths = [1.02 + (10 - 1.02) * (i / 140) ** 1.6 for i in range(141)]
    one = [(1 - 1 / t, he_cycle(1e12, a0, None, t, 1.0)[1]) for t in ths]
    two = [(1 - 1 / t, he_cycle(1e12, a0, b0, t, 1.0)[1]) for t in ths]
    o.append(PL([(X(c), Y(e)) for c, e in two], "pl-curve-iv") + PL([(X(c), Y(e)) for c, e in one], "pl-curve"))
    fine = [1.02 + 0.004 * i for i in range(2245)]
    p1 = max((he_cycle(1e12, a0, None, t, 1.0)[1], t) for t in fine)
    p2 = max((he_cycle(1e12, a0, b0, t, 1.0)[1], t) for t in fine[::5])
    o.append(C((X(1 - 1 / p1[1]), Y(p1[0])), 2, "pl-dot-q") + C((X(1 - 1 / p2[1]), Y(p2[0])), 2, "pl-dot-iv"))
    o.append(T(X(0.76), Y(0.37), f'{p1[0]:.2f} at {p1[1]:.1f} K', "pl-ts pl-ti pl-tq", "end"))
    o.append(T(X(1 - 1 / p2[1]) - 6, Y(p2[0]) - 5, f'{p2[0]:.2f}', "pl-ts pl-ti pl-tiv", "end"))
    o.append(T(X(0.30), Y(0.36) - 6, "Carnot", "pl-ts pl-ti", "end"))
    o.append(T(X(0.36), Y(0.17), "one wall", "pl-ts pl-ti pl-tq", "start") + T(X(0.36), Y(0.17) + 10, "two walls, a = 10 nm", "pl-ts pl-ti pl-tiv", "start"))
    o.append(T(ax0 + 2, ay0 - 8, "η", "pl-ts pl-ti", "start"))
    o.append(T((ax0 + ax1) / 2, ay1 + 24, f'1 − {sub("T", "c")}/ {sub("T", "h")}', "pl-ts pl-ti", "middle"))
    stage = svg_wrap(W_, H_, "".join(o), "Oscillator-shaped quantum well between two walls with its six lowest exact levels and their "
                     "pairing into two-fold levels by the barrier; the Stirling-like cycle in the temperature-entropy plane at two "
                     "frequencies; work and efficiency against frequency, inner wall position and Carnot value")
    return plate(9, "heat", "Degeneracy-Driven Stirling Cycle", "Szilard-like engine · position-dependent mass in an oscillator-shaped well", stage,
                 [("level", "open well: levels E<sub>n</sub>"), ("doublet-gold", "divided well: odd levels, two-fold"),
                  ("area", "work W = ∮ T dS"), ("limit", "limits: k<sub>B</sub> ln 2 per isotherm, Carnot")],
                 "Computed for this page from the level formulas and closed-form results of the article, with its parameters "
                 "(m = 9.11 × 10<sup>−31</sup> kg); not a reproduction of the article’s figures. "
                 "Evkaya, Ökcü &amp; Aydiner, Int. J. Theor. Phys. <b>62</b>, 237 (2023).",
                 "Fig. 9: an oscillator-shaped well with position-dependent mass, the level pairing produced by the barrier, "
                 "the Stirling-like cycle in the temperature-entropy plane, and the computed work and efficiency.")


# ================================================================ Fig. 10: the B.Sc. thesis
# Hermitian limit (delta = 0) of the triangular chain.  Coupling sets (J1x, J1y; J2x, J2y) and units as in the thesis;
# the dispersion is that of free fermions with nearest- and next-nearest-neighbour hopping and pairing.
BS_SETS = {"free": (0.0, 0.0, 0.0, 0.0), "xx": (1.0, 1.0, -1.0, -1.0), "xy_a": (0.5, 1.5, -2.0, -1.0), "xy_b": (3.0, 5.0, -2.0, -4.0)}
BS_LN2 = math.log(2)

def bs_eps(key, k):
    """quasi-particle energy at delta = 0"""
    x1, y1, x2, y2 = BS_SETS[key]
    return math.hypot((x1 + y1) * math.cos(k) + (x2 + y2) * math.cos(2 * k), (x1 - y1) * math.sin(k) + (x2 - y2) * math.sin(2 * k))

def bs_h2(x):
    """entropy of one fermionic mode with occupation 1 / (exp(x) + 1)"""
    if x > 60:
        return 0.0
    n = 1 / (math.exp(x) + 1)
    return -(n * math.log(n) + (1 - n) * math.log(1 - n))

def bs_entropy(key, T, N=1440):
    """entropy per site at temperature T: Brillouin-zone average of the mode entropy (midpoint rule)"""
    return sum(bs_h2(bs_eps(key, -math.pi + (i + 0.5) * 2 * math.pi / N) / T) for i in range(N)) / N

def bs_stationary(key):
    """von Neumann entropy per site of the generalised-Gibbs state: occupations 1 / (exp(eps_k) + 1)"""
    return bs_entropy(key, 1.0)

def bs_band(key, N=7200):
    """(smallest, largest) quasi-particle energy over the Brillouin zone"""
    es = [bs_eps(key, math.pi * i / N) for i in range(N + 1)]
    return min(es), max(es)

def fig10():
    W_, H_ = 600, 420
    o = []
    J1, J2 = sub("J", "1"), sub("J", "2")
    # ---- (a) the strip of triangles and the same sites read as a chain
    o.append(panel(14, 18, "(a)", "STRIP OF TRIANGLES, READ AS A CHAIN", f'{J1}&gt; 0 on the zig-zag · {J2}&lt; 0 along the legs'))
    n, dx, yt, yb = 9, 28, 62, 108
    site = lambda j: (44 + dx * j, yb if j % 2 == 0 else yt)
    for j in (0, 1):                                              # the strip continues on both sides
        o.append(L((site(j)[0] - 18, site(j)[1]), site(j), "pl-half") + L(site(n - 1 - j), (site(n - 1 - j)[0] + 18, site(n - 1 - j)[1]), "pl-half"))
    for j in range(n - 2):
        o.append(L(site(j), site(j + 2), "pl-bond-g"))
    for j in range(n - 1):
        o.append(L(site(j), site(j + 1), "pl-bond pl-bond-m"))
    tri = [site(3), site(4), site(5)]
    cx = sum(p[0] for p in tri) / 3; cy = sum(p[1] for p in tri) / 3
    big = [(cx + (p[0] - cx) * 1.36, cy + (p[1] - cy) * 1.36) for p in tri]
    o.append(PL(big, "pl-gc", closed=True))
    for j in range(n):
        o.append(C(site(j), 4.4, "pl-site"))
    o.append(T(cx - 11, cy + 13, "+", "pl-ts pl-tq pl-hl") + T(cx + 11, cy + 13, "+", "pl-ts pl-tq pl-hl") + T(cx, cy - 4, "−", "pl-ts pl-tg pl-hl"))
    m01 = ((site(0)[0] + site(1)[0]) / 2, (site(0)[1] + site(1)[1]) / 2)
    o.append(T(m01[0] - 7, m01[1] + 1, J1, "pl-t pl-ti pl-tq", "end") + T(site(7)[0], yb + 14, J2, "pl-t pl-ti pl-tg"))
    o.append(callout(286, 48, "SIGN CONDITION", None, "start", "pl-goldt") + T(286, 60, f'{J1}· {J1}· {J2}&lt; 0', "pl-ts pl-ti", "start")
             + T(286, 71, "on every triangle", "pl-ts pl-ti", "start"))
    o.append(lead((283, 45.5), (big[2][0] + 3, big[2][1] - 1.5)))
    o.append(T(26, 135, "the same sites, followed along the zig-zag", "pl-ts pl-ti", "start"))
    yc = 174
    cs = lambda j: (44 + dx * j, yc)
    o.append(L((cs(0)[0] - 18, yc), cs(0), "pl-half") + L(cs(n - 1), (cs(n - 1)[0] + 18, yc), "pl-half"))
    for j in range(n - 2):                                       # the legs become arcs over one site
        a, b = cs(j), cs(j + 2)
        up = -1 if j % 2 else 1
        o.append(f'<path class="pl-bond-g" d="M{n1(a[0])} {n1(a[1])}Q{n1((a[0] + b[0]) / 2)} {n1(yc + up * 32)} {n1(b[0])} {n1(b[1])}"/>')
    for j in range(n - 1):
        o.append(L(cs(j), cs(j + 1), "pl-bond pl-bond-m"))
    for j in range(n):
        o.append(C(cs(j), 4.4, "pl-site"))
    for j, lab in ((3, "j"), (4, "j+1"), (5, "j+2")):
        o.append(T(cs(j)[0], yc + 27, lab, "pl-num-t"))
    o.append(L((cs(4)[0], yc - 20), (cs(4)[0], yc - 6), "pl-lead"))
    o.append(T(cs(4)[0] + 1, yc - 22, sup("σ", "z"), "pl-ts pl-ti pl-tg pl-hl"))
    o.append(callout(286, 158, "THREE-SPIN TERM", None, "start", "pl-goldt")
             + T(286, 170, f'{sup("σ", "x")}{sup("σ", "z")}{sup("σ", "x")}+ {sup("σ", "y")}{sup("σ", "z")}{sup("σ", "y")}', "pl-ts pl-ti", "start")
             + T(286, 181, "fermions stay free", "pl-ts pl-ti", "start"))
    o.append(L((372, 10), (372, 208), "pl-rule"))
    # ---- (b) the three transformations and the block they leave
    o.append(panel(380, 18, "(b)", "FROM SPINS TO FREE MODES", "one 2 × 2 block for each pair k, −k"))
    xs = [396, 457, 518, 579]
    for x, lab in zip(xs, (sub("σ", "j"), sub("c", "j"), sub("c", "k"), sub("η", "k"))):
        o.append(T(x, 60, lab, "pl-t pl-ti"))
    for a, b, lab in ((xs[0], xs[1], "JORDAN–WIGNER"), (xs[1], xs[2], "FOURIER"), (xs[2], xs[3], "BOGOLIUBOV")):
        o.append(arrow((a + 10, 56.5), (b - 11, 56.5), "pl-arrow", 3.8))
        o.append(T((a + b) / 2, 75, lab, "pl-cap"))
    al = lambda i: f'<tspan class="pl-tg">α</tspan><tspan class="pl-sub pl-tg" dy="3">{i}</tspan><tspan dy="-3"> </tspan>'
    bx0, bx1, by0, by1 = 404, 570, 102, 150
    for x, d in ((bx0, 1), (bx1, -1)):
        o.append(PL([(x + 4 * d, by0), (x, by0), (x, by1), (x + 4 * d, by1)], "pl-brk"))
    c1, c2, r1, r2 = 446, 530, 120, 142
    o.append(T(c1, r1, sub("ξ", "k"), "pl-t pl-ti") + T(c2, r1, f'i{al(1)}sin k', "pl-t pl-ti"))
    o.append(T(c1, r2, f'−i{al(2)}sin k', "pl-t pl-ti") + T(c2, r2, f'−{sub("ξ", "k")}', "pl-t pl-ti"))
    o.append(T(487, 171, f'{subsup("ε", "k", "2")}= {subsup("ξ", "k", "2")}+ {al(1)}{al(2)}sin² k', "pl-t pl-ti"))
    o.append(T(487, 187, f'{sub("ξ", "k")}= {J1}cos k + {J2}cos 2k', "pl-ts pl-ti"))
    o.append(T(487, 200, f'{al(1)}∝ γ + δ ,   {al(2)}∝ γ − δ', "pl-ts pl-ti"))
    # ---- lower row: three panels computed in the Hermitian limit
    y0 = 232
    o.append(L((14, y0 - 13), (586, y0 - 13), "pl-rule"))
    for x in (202, 398):
        o.append(L((x, y0), (x, 410), "pl-rule"))
    ay0, ay1 = y0 + 42, y0 + 150
    axes = lambda ax0, ax1: L((ax0, ay1), (ax1, ay1), "pl-ax") + L((ax0, ay1), (ax0, ay0 - 4), "pl-ax")
    curves = (("xy_b", "pl-curve-iv", "pl-dot-iv", "pl-tiv"), ("xy_a", "pl-curve-g", "pl-dot-g", "pl-tg"), ("xx", "pl-curve", "pl-dot-q", "pl-tq"))
    band = {key: bs_band(key) for key in BS_SETS}
    # (c) the quasi-particle bands, each relative to its own maximum
    o.append(panel(14, y0 + 6, "(c)", "QUASI-PARTICLE BANDS · δ = 0", f'{sub("ε", "k")}relative to its maximum'))
    ax0, ax1 = 40, 184
    X = lambda k: ax0 + (ax1 - ax0) * k / math.pi
    Y = lambda v: ay1 - (ay1 - ay0) * v
    o.append(axes(ax0, ax1))
    o.append(L((ax0 - 3, Y(1)), (ax0, Y(1)), "pl-ax"))
    o.append(T(ax0 - 5, Y(1) + 2.6, "1", "pl-num-t", "end") + T(ax0 - 5, ay1 + 2.6, "0", "pl-num-t", "end"))
    for k, lab in ((0, "0"), (math.pi / 3, "π/3"), (2 * math.pi / 3, "2π/3"), (math.pi, "π")):
        o.append(L((X(k), ay1), (X(k), ay1 + 3), "pl-ax") + T(X(k), ay1 + 12, lab, "pl-num-t"))
    ks = [math.pi * i / 240 for i in range(241)]
    for key, cls, dcls, tcls in curves:
        o.append(PL([(X(k), Y(bs_eps(key, k) / band[key][1])) for k in ks], cls))
    kmin = min(ks, key=lambda k: bs_eps("xy_a", k))
    o.append(C((X(0), Y(0)), 1.9, "pl-dot-q") + C((X(2 * math.pi / 3), Y(0)), 1.9, "pl-dot-q"))
    o.append(C((X(kmin), Y(band["xy_a"][0] / band["xy_a"][1])), 1.9, "pl-dot-g") + C((X(0), Y(band["xy_b"][0] / band["xy_b"][1])), 1.9, "pl-dot-iv"))
    for i, (lab, tcls) in enumerate((("XX · gapless", "pl-tq"), (f'XY · gap {band["xy_a"][0]:.2f}', "pl-tg"), (f'XY · gap {band["xy_b"][0]:.0f}', "pl-tiv"))):
        o.append(T(X(0.05 * math.pi), Y(0.96) + 10.5 * i, lab, f"pl-ts pl-ti {tcls}", "start"))
    o.append(T(ax0 + 2, ay0 - 8, f'{sub("ε", "k")}/ {sub("ε", "max")}', "pl-ts pl-ti", "start"))
    o.append(T((ax0 + ax1) / 2, ay1 + 24, "k", "pl-ts pl-ti", "middle"))
    # (d) thermal entropy per site, relative to ln 2
    o.append(panel(210, y0 + 6, "(d)", "THERMAL ENTROPY · δ = 0", "per site, relative to ln 2"))
    ax0, ax1 = 234, 384
    X = lambda t: ax0 + (ax1 - ax0) * t / 10
    o.append(L((ax0, Y(1)), (ax1, Y(1)), "pl-ideal"))
    o.append(axes(ax0, ax1))
    o.append(T(ax0 - 5, Y(1) + 2.6, "1", "pl-num-t", "end") + T(ax0 - 5, ay1 + 2.6, "0", "pl-num-t", "end"))
    for t in (0, 5, 10):
        o.append(L((X(t), ay1), (X(t), ay1 + 3), "pl-ax") + T(X(t), ay1 + 12, str(t), "pl-num-t"))
    ts = [0.04 + (10 - 0.04) * (i / 150) ** 1.5 for i in range(151)]
    for key, cls, dcls, tcls in curves:
        o.append(PL([(X(0), Y(0))] + [(X(t), Y(bs_entropy(key, t, 720) / BS_LN2)) for t in ts], cls))
        o.append(C((X(5), Y(bs_entropy(key, 5.0) / BS_LN2)), 1.9, dcls))
    o.append(T(ax1, Y(1) - 4, "decoupled: ln 2 at every T", "pl-ts pl-ti", "end"))
    o.append(T(X(5) + 6, Y(0.55), "at T = 5", "pl-ts pl-ti", "start"))
    for i, (key, tcls) in enumerate((("xx", "pl-tq"), ("xy_a", "pl-tg"), ("xy_b", "pl-tiv"))):
        o.append(T(X(5) + 6, Y(0.55) + 10.5 * (i + 1), f'{100 * bs_entropy(key, 5.0) / BS_LN2:.0f}%', f"pl-ts pl-ti {tcls}", "start"))
    o.append(T(ax0 + 2, ay0 - 8, "S / ln 2", "pl-ts pl-ti", "start"))
    o.append(T((ax0 + ax1) / 2, ay1 + 24, "T", "pl-ts pl-ti", "middle"))
    # (e) entropy per site of the stationary state, one bar per coupling set
    o.append(panel(406, y0 + 6, "(e)", "STATIONARY STATE · δ = 0", "von Neumann entropy per site"))
    bx0, bx1 = 412, 560
    BX = lambda v: bx0 + (bx1 - bx0) * v / BS_LN2
    o.append(L((bx0, ay0 - 4), (bx0, ay1), "pl-ax") + L((bx0, ay1), (bx1 + 20, ay1), "pl-ax"))
    o.append(L((bx1, ay0 - 4), (bx1, ay1), "pl-ideal"))
    o.append(L((bx0, ay1), (bx0, ay1 + 3), "pl-ax") + T(bx0, ay1 + 12, "0", "pl-num-t") + L((bx1, ay1), (bx1, ay1 + 3), "pl-ax") + T(bx1, ay1 + 12, "ln 2", "pl-num-t"))
    rows = (("free", "decoupled spins", "pl-bar-lim", "pl-ts pl-ti"), ("xx", "XX  (1, 1; −1, −1)", "pl-bar-q", "pl-ts pl-ti pl-tq"),
            ("xy_a", "XY  (½, 3/2; −2, −1)", "pl-bar-g", "pl-ts pl-ti pl-tg"), ("xy_b", "XY  (3, 5; −2, −4)", "pl-bar-iv", "pl-ts pl-ti pl-tiv"))
    for i, (key, lab, bcls, tcls) in enumerate(rows):
        y = ay0 + 6 + 27 * i
        v = bs_stationary(key)
        o.append(T(bx0 + 4, y, lab, tcls, "start"))
        o.append(f'<rect class="{bcls}" x="{n1(bx0)}" y="{n1(y + 4)}" width="{n1(BX(v) - bx0)}" height="5.6"/>')
        if key != "free":
            o.append(T(BX(v) + 4, y + 9.4, f"{v:.2f}", "pl-num-t", "start"))
    o.append(T((bx0 + bx1) / 2, ay1 + 24, "S per site", "pl-ts pl-ti", "middle"))
    stage = svg_wrap(W_, H_, "".join(o), "Strip of triangles with antiferromagnetic zig-zag bonds and ferromagnetic leg bonds and the same sites "
                     "read as a chain with three-spin next-nearest-neighbour terms; the chain of Jordan–Wigner, Fourier and Bogoliubov "
                     "transformations and the two-by-two block with unequal pairing amplitudes; quasi-particle bands, thermal entropy and "
                     "stationary-state entropy of four coupling sets in the Hermitian limit")
    return plate(10, "bsc", "Triangular Chain, Solved Exactly", "non-Hermitian XY chain on a strip of triangles · entropies in the Hermitian limit", stage,
                 [("bond", "J<sub>1</sub> &gt; 0, zig-zag"), ("bond-gold", "J<sub>2</sub> &lt; 0, legs"),
                  ("curve", "XX (1, 1; −1, −1)"), ("curve-gold", "XY (½, 3/2; −2, −1)"), ("curve-iv", "XY (3, 5; −2, −4)")],
                 "Computed for this page from the free-fermion dispersion of the chain in the Hermitian limit δ = 0, for the coupling sets "
                 "(J<sub>1</sub><sup>x</sup>, J<sub>1</sub><sup>y</sup>; J<sub>2</sub><sup>x</sup>, J<sub>2</sub><sup>y</sup>) of the thesis and in its "
                 "units; not a reproduction of the thesis’s figures. B.Sc. thesis, İstanbul University (2024).",
                 "Fig. 10: the triangular strip and its chain, the exact reduction to two-by-two blocks, and the bands and entropies of "
                 "four coupling sets in the Hermitian limit.")


# ================================================================ Fig. 11: the poster on the complexity of the universe
# Wheeler-DeWitt wave function of a flat universe with one phantom fluid (equation of state w < -1) and ordering
# parameter q:  psi'' + (q/a) psi' + B a^(1-3w) psi = 0.  Regular solution: psi = N a^((1-q)/2) J_nu(z) with
# z = 2 sqrt(B) a^(3(1-w)/2) / (3(1-w)) and nu = (1-q) / (3(1-w)).  All measures refer to the normalised density |psi|^2.
def cx_bessel(nu, x):
    """Bessel function J_nu(x) for x >= 0 and 0 <= nu < 1: power series below x = 12, Hankel expansion above"""
    if x == 0:
        return 1.0 if nu == 0 else 0.0
    if x < 12:
        term = (x / 2) ** nu / math.gamma(nu + 1); s = term; k = 0
        while k < 200:
            k += 1
            term *= -(x * x / 4) / (k * (k + nu)); s += term
            if k > x and abs(term) < 1e-17 * max(abs(s), 1e-300):
                break
        return s
    mu = 4 * nu * nu; P, Q, term, k = 1.0, 0.0, 1.0, 0
    while k < 40:
        k += 1
        new = term * (mu - (2 * k - 1) ** 2) / (8 * k * x)
        if abs(new) >= abs(term) and k > 2:
            break
        term = new
        if k % 2:
            Q += term if (k // 2) % 2 == 0 else -term
        else:
            P += term if (k // 2) % 2 == 0 else -term
        if abs(term) < 1e-17:
            break
    chi = x - (nu / 2 + 0.25) * math.pi
    return math.sqrt(2 / (math.pi * x)) * (P * math.cos(chi) - Q * math.sin(chi))

def cx_zeros(nu, tmax):
    """positive zeros of J_nu below tmax: bracketing on a coarse grid, then bisection"""
    out = []; a = 0.05; fa = cx_bessel(nu, a)
    while a < tmax:
        b = a + 0.25; fb = cx_bessel(nu, b)
        if fa * fb < 0:
            lo, hi, flo = a, b, fa
            for _ in range(46):
                m = (lo + hi) / 2; fm = cx_bessel(nu, m)
                if flo * fm <= 0:
                    hi = m
                else:
                    lo, flo = m, fm
            out.append((lo + hi) / 2)
        a, fa = b, fb
    return [z for z in out if z < tmax]

def cx_gauss(n):
    """nodes and weights of the n-point Gauss-Legendre rule on [-1, 1]"""
    xs, ws = [], []
    for i in range(1, n + 1):
        x = math.cos(math.pi * (i - 0.25) / (n + 0.5))
        for _ in range(80):
            p0, p1 = 1.0, x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1); dx = p1 / dp; x -= dx
            if abs(dx) < 1e-15:
                break
        xs.append(x); ws.append(2 / ((1 - x * x) * dp * dp))
    return xs, ws
CX_GAUSS = cx_gauss(20)

def cx_setup(w, q, B=1.0):
    """exponent g and scale beta of the Bessel argument z = beta a^g, the order nu, and the square of the norm N"""
    g = 1.5 * (1 - w); beta = math.sqrt(B) / g; nu = (1 - q) / (2 * g)
    lam = 1 - (2 - q) / g                                    # int_0^inf J_nu(t)^2 t^(-lam) dt in closed form
    I = math.gamma(lam) * math.gamma(nu + (1 - lam) / 2) / (2 ** lam * math.gamma((1 + lam) / 2) ** 2 * math.gamma(nu + (1 + lam) / 2))
    return g, beta, nu, g * beta ** ((2 - q) / g) / I

def cx_rho(a, w, q, B=1.0, setup=None):
    """normalised density |psi(a)|^2, int_0^inf rho da = 1"""
    g, beta, nu, N2 = setup or cx_setup(w, q, B)
    return N2 * a ** (1 - q) * cx_bessel(nu, beta * a ** g) ** 2

_CX_CACHE = {}
def cx_measures(w, q, B=1.0, tmax=400.0):
    """(S, D) of the normalised density: Shannon entropy S = -int rho ln rho da and disequilibrium D = int rho^2 da.
    Integrated between the zeros of the Bessel function; the tail beyond tmax uses its oscillation averages."""
    key = (w, q, B, tmax)
    if key in _CX_CACHE:
        return _CX_CACHE[key]
    st = cx_setup(w, q, B); g, beta, nu, N2 = st
    nodes = [0.0] + [(z / beta) ** (1 / g) for z in cx_zeros(nu, tmax)] + [(tmax / beta) ** (1 / g)]
    xs, ws = CX_GAUSS; S = D = 0.0
    for lo, hi in zip(nodes[:-1], nodes[1:]):
        m, h = (lo + hi) / 2, (hi - lo) / 2
        for xg, wg in zip(xs, ws):
            th = (xg + 1) * math.pi / 2                      # a = m - h cos(th) clusters the nodes at both ends
            r = cx_rho(m - h * math.cos(th), w, q, B, st); wt = wg * (math.pi / 2) * h * math.sin(th)
            D += wt * r * r
            if r > 0:
                S -= wt * r * math.log(r)
    p = (1 - q) / g; c = N2 * beta ** (-p) * 2 / math.pi; pref = beta ** (-1 / g) / g; T_ = tmax
    e = p - 1 + 1 / g - 1; e2 = 2 * (p - 1) + 1 / g - 1     # J^2 ~ (2/(pi t)) cos^2: <cos^2> = 1/2, <cos^4> = 3/8,
    I0 = -T_ ** (e + 1) / (e + 1)                            # <cos^2 ln cos^2> = 1/2 - ln 2
    I1 = -T_ ** (e + 1) * math.log(T_) / (e + 1) + T_ ** (e + 1) / (e + 1) ** 2
    D += pref * c * c * 0.375 * (-T_ ** (e2 + 1) / (e2 + 1))
    S += -pref * c * (0.5 * math.log(c) * I0 + 0.5 * (p - 1) * I1 + (0.5 - math.log(2)) * I0)
    _CX_CACHE[key] = (S, D)
    return S, D

def cx_two_state(p):
    """entropy H, disequilibrium D and their product for a two-state system with probabilities (p, 1 - p)"""
    H = 0.0 if p in (0, 1) else -(p * math.log(p) + (1 - p) * math.log(1 - p))
    D = 2 * (p - 0.5) ** 2
    return H, D, H * D

def fig11():
    W_, H_ = 600, 404
    o = []
    # ---- (a) what the measure does: a two-state system between order and randomness
    o.append(panel(14, 18, "(a)", "ORDER, RANDOMNESS, COMPLEXITY", "two-state example · C = H · D · each curve relative to its maximum"))
    ax0, ax1, ay0, ay1 = 40, 274, 52, 166
    X = lambda p: ax0 + (ax1 - ax0) * p / 0.5
    Y = lambda v: ay1 - (ay1 - ay0) * v
    ps = [0.5 * (i / 160) ** 1.6 for i in range(161)]
    cmax = max(cx_two_state(0.0005 * i)[2] for i in range(1, 1000)); pmax = max((0.0005 * i for i in range(1, 1000)), key=lambda p: cx_two_state(p)[2])
    o.append(L((ax0, ay1), (ax1, ay1), "pl-ax") + L((ax0, ay1), (ax0, ay0 - 6), "pl-ax") + L((ax1, ay1), (ax1, ay0 - 6), "pl-half"))
    o.append(L((ax0 - 3, Y(1)), (ax0, Y(1)), "pl-ax") + T(ax0 - 5, Y(1) + 2.6, "1", "pl-num-t", "end") + T(ax0 - 5, ay1 + 2.6, "0", "pl-num-t", "end"))
    o.append(PL([(X(p), Y(cx_two_state(p)[0] / math.log(2))) for p in ps], "pl-curve-iv"))
    o.append(PL([(X(p), Y(cx_two_state(p)[1] / 0.5)) for p in ps], "pl-curve-ivd"))
    o.append(PL([(X(p), Y(cx_two_state(p)[2] / cmax)) for p in ps], "pl-curve-ivs"))
    o.append(C((X(pmax), Y(1)), 2.1, "pl-dot-iv"))
    o.append(T(X(pmax), Y(1) - 6.5, "C", "pl-t pl-ti") + T(X(0.385), Y(0.99) - 5, "H", "pl-t pl-ti") + T(X(0.262), Y(0.075), "D", "pl-t pl-ti"))
    o.append(L((X(0), ay1), (X(0), ay1 + 3), "pl-ax") + L((X(0.5), ay1), (X(0.5), ay1 + 3), "pl-ax"))
    o.append(T(X(0), ay1 + 12, "0", "pl-num-t") + T(X(0.5), ay1 + 12, "½", "pl-num-t") + T((ax0 + ax1) / 2, ay1 + 12, "probability of the rarer state", "pl-ts pl-ti"))
    o.append(T(ax0, ay1 + 26, "ORDER", "pl-cap", "start") + T(ax1, ay1 + 26, "RANDOMNESS", "pl-cap", "end"))
    o.append(L((290, 10), (290, 198), "pl-rule"))
    # ---- (b) the quantum equation, its regular solution and what is computed from it
    o.append(panel(300, 18, "(b)", "THE WAVE FUNCTION OF THE UNIVERSE", "flat geometry · phantom fluid ω &lt; −1 · ordering q"))
    cx = 443
    o.append(T(cx, 60, f'ψ″ + (q / a) ψ′ + B {sup("a", "1−3ω")}ψ = 0', "pl-t pl-ti"))
    o.append(callout(cx, 84, "REGULAR SOLUTION", None, "middle", "pl-goldt"))
    o.append(T(cx, 101, f'ψ ∝ {sup("a", "(1−q)/2")}{sub("J", "ν")}(z)', "pl-t pl-ti"))
    o.append(T(cx, 117, f'z = 2√B {sup("a", "3(1−ω)/2")}/ [3(1−ω)] ,   ν = (1−q) / [3(1−ω)]', "pl-ts pl-ti"))
    nodes = ((326, "ψ(a)", 14, "wave function"), (398, "ρ = |ψ|²", 26, "density"), (484, "S ,  D", 16, "entropy · disequilibrium"), (560, "C = S · D", 24, "complexity"))
    for (x, lab, hw, cap) in nodes:
        o.append(T(x, 156, lab, "pl-t pl-ti") + T(x, 172, cap, "pl-caps"))
    for (x0, _, h0, _), (x1, _, h1, _) in zip(nodes[:-1], nodes[1:]):
        o.append(arrow((x0 + h0 + 3, 152.5), (x1 - h1 - 4, 152.5), "pl-arrow", 3.8))
    # ---- lower row: computed with normalised densities
    y0 = 222
    o.append(L((14, y0 - 13), (586, y0 - 13), "pl-rule"))
    for x in (202, 398):
        o.append(L((x, y0), (x, 396), "pl-rule"))
    ay0, ay1 = y0 + 44, y0 + 146
    axes = lambda a0, a1: L((a0, ay1), (a1, ay1), "pl-ax") + L((a0, ay1), (a0, ay0 - 6), "pl-ax")
    W0 = -1.5
    # (c) the two densities
    o.append(panel(14, y0 + 6, "(c)", "PROBABILITY DENSITY", "ρ = |ψ|² · ω = −3/2, B = 1"))
    ax0, ax1 = 40, 190
    X = lambda a: ax0 + (ax1 - ax0) * a / 2.6
    Y = lambda v: ay1 - (ay1 - ay0) * v
    o.append(axes(ax0, ax1))
    for a in (0, 1, 2):
        o.append(L((X(a), ay1), (X(a), ay1 + 3), "pl-ax") + T(X(a), ay1 + 12, str(a), "pl-num-t"))
    o.append(L((ax0 - 3, Y(1)), (ax0, Y(1)), "pl-ax") + T(ax0 - 5, Y(1) + 2.6, "1", "pl-num-t", "end") + T(ax0 - 5, ay1 + 2.6, "0", "pl-num-t", "end"))
    grid = [2.6 * i / 156 for i in range(157)]
    st1, st0 = cx_setup(W0, 1), cx_setup(W0, 0)
    o.append(PL([(X(a), Y(cx_rho(a, W0, 0, 1.0, st0))) for a in grid], "pl-curve-g"))
    o.append(PL([(X(a), Y(cx_rho(a, W0, 1, 1.0, st1))) for a in grid], "pl-curve"))
    apk = max((0.9 + 0.001 * i for i in range(800)), key=lambda a: cx_rho(a, W0, 0, 1.0, st0))
    o.append(C((X(0), Y(cx_rho(0.0, W0, 1, 1.0, st1))), 2, "pl-dot-q") + C((X(apk), Y(cx_rho(apk, W0, 0, 1.0, st0))), 2, "pl-dot-g"))
    o.append(T(X(0) + 6, Y(cx_rho(0.0, W0, 1, 1.0, st1)) - 5, "q = 1", "pl-ts pl-ti pl-tq", "start"))
    o.append(T(X(apk) + 7, Y(cx_rho(apk, W0, 0, 1.0, st0)) + 1, "q = 0", "pl-ts pl-ti pl-tg", "start"))
    o.append(T(ax0 + 3, ay0 - 10, "ρ", "pl-ts pl-ti", "start") + T((ax0 + ax1) / 2, ay1 + 24, "scale factor a", "pl-ts pl-ti"))
    # (d) entropy and disequilibrium against the equation of state
    ws = [-1.5 + 0.05 * i for i in range(10)]
    tab = {q: [cx_measures(round(w, 2), q) for w in ws] for q in (0, 1)}
    o.append(panel(210, y0 + 6, "(d)", "ENTROPY AND DISEQUILIBRIUM", "S solid · D dashed · B = 1"))
    ax0, ax1 = 234, 384
    X = lambda w: ax0 + (ax1 - ax0) * (w + 1.5) / 0.45
    Y = lambda v: ay1 - (ay1 - ay0) * v / 1.8
    o.append(axes(ax0, ax1))
    for w in (-1.5, -1.3, -1.1):
        o.append(L((X(w), ay1), (X(w), ay1 + 3), "pl-ax") + T(X(w), ay1 + 12, f"−{abs(w):.1f}", "pl-num-t"))
    o.append(L((ax0 - 3, Y(1)), (ax0, Y(1)), "pl-ax") + T(ax0 - 5, Y(1) + 2.6, "1", "pl-num-t", "end") + T(ax0 - 5, ay1 + 2.6, "0", "pl-num-t", "end"))
    for q, cs, cd, tc in ((0, "pl-curve-g", "pl-curve-gd", "pl-tg"), (1, "pl-curve", "pl-curve-d", "pl-tq")):
        o.append(PL([(X(w), Y(s)) for w, (s, d) in zip(ws, tab[q])], cs) + PL([(X(w), Y(d)) for w, (s, d) in zip(ws, tab[q])], cd))
    o.append(T(ax1, Y(tab[0][-1][0]) - 5, "S", "pl-ts pl-ti pl-tg", "end") + T(ax1, Y(tab[1][-1][0]) - 5, "S", "pl-ts pl-ti pl-tq", "end"))
    o.append(T(ax1 + 1, Y(tab[1][-1][1]) - 4.5, "D", "pl-ts pl-ti pl-tq", "end") + T(ax1 + 1, Y(tab[0][-1][1]) + 10.5, "D", "pl-ts pl-ti pl-tg", "end"))
    o.append(T((ax0 + ax1) / 2, ay1 + 24, "equation of state ω", "pl-ts pl-ti"))
    # (e) the scale-free complexity
    o.append(panel(406, y0 + 6, "(e)", "SCALE-FREE COMPLEXITY", "exp(S) · D, the same for every B"))
    ax0, ax1 = 430, 578
    X = lambda w: ax0 + (ax1 - ax0) * (w + 1.5) / 0.45
    Y = lambda v: ay1 - (ay1 - ay0) * (v - 1.0)
    gaussian = math.sqrt(math.e / 2)
    o.append(L((ax0, Y(gaussian)), (ax1, Y(gaussian)), "pl-ideal"))
    o.append(axes(ax0, ax1))
    for w in (-1.5, -1.3, -1.1):
        o.append(L((X(w), ay1), (X(w), ay1 + 3), "pl-ax") + T(X(w), ay1 + 12, f"−{abs(w):.1f}", "pl-num-t"))
    for v in (1, 2):
        o.append(L((ax0 - 3, Y(v)), (ax0, Y(v)), "pl-ax") + T(ax0 - 5, Y(v) + 2.6, str(v), "pl-num-t", "end"))
    for q, cs, dc, tc in ((0, "pl-curve-g", "pl-dot-g", "pl-tg"), (1, "pl-curve", "pl-dot-q", "pl-tq")):
        cv = [math.exp(s) * d for s, d in tab[q]]
        o.append(PL([(X(w), Y(c)) for w, c in zip(ws, cv)], cs) + C((X(ws[0]), Y(cv[0])), 2, dc) + C((X(ws[-1]), Y(cv[-1])), 2, dc))
        o.append(T(X(ws[0]) + 5, Y(cv[0]) - 5, f"{cv[0]:.2f}", f"pl-ts pl-ti {tc}", "start") + T(X(ws[-1]), Y(cv[-1]) - 6, f"{cv[-1]:.2f}", f"pl-ts pl-ti {tc}", "end"))
    o.append(T(ax1, Y(gaussian) + 10, "Gaussian · 1.17", "pl-ts pl-ti", "end"))
    o.append(T((ax0 + ax1) / 2, ay1 + 24, "equation of state ω", "pl-ts pl-ti"))
    stage = svg_wrap(W_, H_, "".join(o), "Entropy, disequilibrium and their product for a two-state system between order and randomness; the "
                     "Wheeler–DeWitt equation of a flat phantom universe with its regular Bessel solution and the chain from wave function to "
                     "complexity; the probability densities for the two orderings; entropy and disequilibrium against the equation of state; and the "
                     "scale-free complexity against the equation of state")
    return plate(11, "cosmo", "Complexity of a Phantom Universe", "Wheeler–DeWitt wave function · entropy, disequilibrium, complexity", stage,
                 [("curve", "ordering q = 1"), ("curve-gold", "ordering q = 0"), ("curve-iv", "two-state example"), ("limit", "Gaussian reference")],
                 "Computed for this page from the regular Bessel solutions of the Wheeler–DeWitt equation with normalised densities; not a "
                 "reproduction of the poster’s figures. Model after Muniz, Christiansen, Cunha &amp; Vieira, Phys. Dark Univ. 28, 100547 (2020); measure "
                 "after López-Ruiz, Mancini &amp; Calbet, Phys. Lett. A 209, 321 (1995), and Catalán, Garay &amp; López-Ruiz, Phys. Rev. E 66, 011102 (2002).",
                 "Fig. 11: the complexity measure on a two-state example, the Wheeler–DeWitt wave function of a flat phantom universe, and "
                 "its density, entropy, disequilibrium and scale-free complexity for two orderings.")


# ================================================================ Fig. 12: the cosmic-muon detector
# Timer network of the report's schematic (LM555, astable): R1 between supply and discharge, R2 in series with the
# potentiometer RV between discharge and the timing node, C from the timing node to ground.
MU_R1, MU_R2, MU_RV, MU_C = 4.7e3, 1.0e3, 100e3, 10e-6
# Pulse parameters read for this page from the oscilloscope record in the report (50 ohm inputs, 10 GS/s, 25 May 2022)
MU_PULSE_V, MU_PULSE_FWHM, MU_PULSE_FALL = 2.7, 12.0, 9.0       # volts below the baseline, ns, ns
MU_GATE_V, MU_GATE_START, MU_GATE_END = 0.81, 13.0, 447.0       # volts below the baseline, ns after the detector pulse
MU_FLUX = 1.0                                                   # sea-level muons per cm^2 per minute through a horizontal surface (PDG)

def mu_timer_f(rv):
    """repetition rate of the astable LM555 network for the potentiometer setting rv (ohm)"""
    return 1 / (math.log(2) * (MU_R1 + 2 * (MU_R2 + rv)) * MU_C)

def fig12():
    W_, H_ = 600, 394
    o = []
    # ---- (a) from the shower to the anode: plan view of the counter
    o.append(panel(14, 18, "(a)", "FROM AIR SHOWER TO ANODE", "plan view of the counter · one muon crossing the tile"))
    tx, ty, ts = 120, 94, 84                                     # the tile, drawn square
    gx, g0, g1 = 250, 120, 152                                   # end of the light guide = face of the tube
    hit = (156, 140)
    p0, v1, v2 = (30, 44), (52, 62.4), (64, 72.4)               # primary, interaction, pion decay
    o.append(L(p0, v1, "pl-pri") + L(v1, v2, "pl-pion"))
    o.append(C(v1, 4.2, "pl-halo") + C(v1, 1.5, "pl-dotc") + C(v2, 1.3, "pl-dotc"))
    slope = (hit[1] - v2[1]) / (hit[0] - v2[0])
    xin = tx - 6
    o.append(L(v2, (xin, v2[1] + slope * (xin - v2[0])), "pl-track"))
    o.append(L((xin, v2[1] + slope * (xin - v2[0])), (hit[0] + 22, hit[1] + 22 * slope), "pl-track pl-track-in"))
    o.append(T(p0[0] - 4, p0[1] - 1, "p", "pl-t pl-ti", "end"))
    o.append(T(v1[0] - 6, v1[1] + 15, "π · 26 ns", "pl-ts pl-ti", "end"))
    o.append(T(84, 107, "μ · 2.2 µs", "pl-ts pl-ti pl-tiv", "end"))
    o.append(T(20, 134, "≈ 2 GeV lost in air", "pl-ts pl-ti", "start"))
    o.append(callout(20, 166, "AT SEA LEVEL") + T(20, 177.5, "≈ 1 muon per cm²", "pl-ts pl-ti", "start") + T(20, 188, "per minute", "pl-ts pl-ti", "start"))
    shape = lambda d: [(gx, g0 - 1.108 * d), (tx + ts + 0.226 * d, ty - d), (tx - d, ty - d), (tx - d, ty + ts + d),
                       (tx + ts + 0.226 * d, ty + ts + d), (gx, g1 + 1.108 * d)]
    o.append(PL(shape(6), "pl-tape") + PL(shape(3), "pl-foil"))
    o.append(f'<rect class="pl-box" x="{tx}" y="{ty}" width="{ts}" height="{ts}"/>')
    o.append(PL([(tx + ts, ty), (gx, g0), (gx, g1), (tx + ts, ty + ts)], "pl-box", closed=True))
    # scintillation light: one ray returned by the reflector, four collected by the guide
    o.append(PL([hit, (139, ty), (129, 109)], "pl-photon"))
    for yy in (112, 129, 147, 164):
        o.append(PL([hit, (tx + ts, yy), (gx + 4, 136 + (yy - 138) * 0.4)], "pl-photon"))
    o.append(C(hit, 5.2, "pl-halo") + C(hit, 2, "pl-dotc"))
    # the tube: photocathode, dynode chain, base
    px, pw = gx, 78
    o.append(f'<rect class="pl-box" x="{px}" y="{g0}" width="{pw}" height="{g1 - g0}" rx="5"/>')
    o.append(L((px + 5, g0 + 4), (px + 5, g1 - 4), "pl-cathode"))
    o.append(PL([(px + 14 + 7 * i, g0 + (7 if i % 2 else g1 - g0 - 7)) for i in range(8)], "pl-signal-thin"))
    o.append(L((px + pw - 8, g0 + 8), (px + pw - 8, g1 - 8), "pl-signal"))
    bx = px + pw
    o.append(f'<rect class="pl-box" x="{bx}" y="{g0 + 4}" width="15" height="{g1 - g0 - 8}" rx="1.5"/>')
    o.append(arrow((bx + 15, 131), (370, 131), "pl-signal", 4.6))
    o.append(T(357, 125, "LEMO", "pl-num-t"))
    o.append(PL([(357, 180), (357, 143), (bx + 15.5, 143)], "pl-hv") + arrow_head((bx + 15.5, 143), 180, 4, "pl-tip-c"))
    o.append(T(357, 190.5, "800 V", "pl-num-t"))
    # numbered parts
    o.append(circled((tx + 2, 75), 1) + callout(tx + 13, 73.5, "SCINTILLATOR", "polished plastic · 10 cm"))
    o.append(circled((tx + 2, 198), 2) + callout(tx + 13, 196.5, "WRAPPING", "aluminium foil, then black tape"))
    o.append(lead((tx + 2, 191.5), (tx + 2, ty + ts + 6.5), False))
    o.append(circled((gx - 2, 94), 3) + callout(gx + 9, 92.5, "LIGHT GUIDE", "tapers to the photocathode"))
    o.append(lead((gx - 5, 100), (gx - 16, 111)))
    o.append(circled((gx + 4, 170), 4) + callout(gx + 15, 168.5, "PHOTOMULTIPLIER", "dynode chain · gain ≈ 10⁶"))
    o.append(lead((gx + 6.5, 164), (gx + 14, g1 + 1), False))
    o.append(L((378, 10), (378, 208), "pl-rule"))
    # ---- (b) the recorded pair of pulses, redrawn from their parameters
    o.append(panel(386, 18, "(b)", "RECORDED PULSE PAIR", "redrawn from the oscilloscope record"))
    ax0, ax1, ay0, ayb = 414, 580, 62, 184
    X = lambda t: ax0 + (ax1 - ax0) * (t + 100) / 700
    Y = lambda v: ay0 + 42 * v                                   # v = volts below the baseline
    for t in (0, 200, 400):
        o.append(L((X(t), ay0 - 6), (X(t), ayb), "pl-grid"))
    for v in (1, 2):
        o.append(L((ax0, Y(v)), (ax1, Y(v)), "pl-grid"))
    o.append(L((ax0, ayb), (ax1, ayb), "pl-ax") + L((ax0, ayb), (ax0, ay0 - 8), "pl-ax"))
    for t in (0, 200, 400):
        o.append(L((X(t), ayb), (X(t), ayb + 3), "pl-ax") + T(X(t), ayb + 12, str(t), "pl-num-t"))
    for v in (0, 1, 2):
        o.append(L((ax0 - 3, Y(v)), (ax0, Y(v)), "pl-ax") + T(ax0 - 5, Y(v) + 2.6, ("−" if v else "") + str(v), "pl-num-t", "end"))
    f, w = MU_PULSE_FALL, MU_PULSE_FWHM
    raw = [(-100, 0), (-f - 1, 0), (-f * 0.55, 0.3 * MU_PULSE_V), (0, MU_PULSE_V), (w - f * 0.55 + 1.2, 0.5 * MU_PULSE_V),
           (w + 6, 0.12 * MU_PULSE_V), (w + 14, -0.05 * MU_PULSE_V), (w + 26, 0.03 * MU_PULSE_V), (w + 40, 0), (600, 0)]
    gate = [(-100, 0), (MU_GATE_START - 5, 0), (MU_GATE_START + 4, MU_GATE_V), (MU_GATE_END - 9, MU_GATE_V), (MU_GATE_END - 4, 0.8 * MU_GATE_V),
            (MU_GATE_END + 4, 0), (600, 0)]
    o.append(PL([(X(t), Y(v)) for t, v in gate], "pl-curve-g") + PL([(X(t), Y(v)) for t, v in raw], "pl-curve"))
    o.append(T(X(0) + 7, Y(MU_PULSE_V) + 1, f"≈ {MU_PULSE_V:.1f} V · {MU_PULSE_FWHM:.0f} ns", "pl-ts pl-ti pl-tq", "start"))
    o.append(T(X(230), Y(MU_GATE_V) - 5, "≈ −0.8 V", "pl-ts pl-ti pl-tg"))
    yd = Y(1.62)
    o.append(L((X(0) + 2.5, yd), (X(MU_GATE_END), yd), "pl-dim") + L((X(MU_GATE_END), yd - 3.5), (X(MU_GATE_END), yd + 3.5), "pl-dim"))
    o.append(L((X(MU_GATE_END), Y(MU_GATE_V) + 3), (X(MU_GATE_END), yd - 3.5), "pl-half"))
    o.append(T((X(0) + X(MU_GATE_END)) / 2 + 4, yd - 4, f"{MU_GATE_END:.0f} ns", "pl-ts pl-ti pl-tg"))
    o.append(T(ax0 + 3, ay0 - 12, "V", "pl-ts pl-ti", "start") + T(ax1, ayb + 22, "ns after the detector pulse", "pl-ts pl-ti", "end"))
    # ---- lower row
    y0 = 232
    o.append(L((14, y0 - 13), (586, y0 - 13), "pl-rule") + L((390, y0), (390, 386), "pl-rule"))
    # (c) the time scales of the chain on one logarithmic axis
    o.append(panel(14, y0 + 6, "(c)", "NINE DECADES OF TIME", "from the scintillation flash to an audible rhythm"))
    lx0, lx1, ly = 30, 372, y0 + 126
    LX = lambda sec: lx0 + (lx1 - lx0) * (math.log10(sec) + 9) / 10
    o.append(L((lx0 - 6, ly), (lx1 + 6, ly), "pl-ax"))
    for d in range(-9, 2):
        major = d in (-9, -6, -3, 0)
        o.append(L((LX(10.0 ** d), ly), (LX(10.0 ** d), ly + (4.5 if major else 2.5)), "pl-ax"))
    for d, lab in ((-9, "1 ns"), (-6, "1 µs"), (-3, "1 ms"), (0, "1 s")):
        o.append(T(LX(10.0 ** d), ly + 14, lab, "pl-num-t"))
    row = lambda k: y0 + 46 + 14.5 * k
    t_lo, t_hi = 1 / mu_timer_f(0), 1 / mu_timer_f(MU_RV)
    gap = 60 / (MU_FLUX * 100)                                   # mean spacing of muons through 100 cm^2
    o.append(f'<rect class="pl-band-q" x="{n1(LX(2e-9))}" y="{n1(ly - 5)}" width="{n1(LX(3e-9) - LX(2e-9))}" height="5"/>')
    o.append(f'<rect class="pl-band-g" x="{n1(LX(t_lo))}" y="{n1(ly - 5)}" width="{n1(LX(t_hi) - LX(t_lo))}" height="5"/>')
    left = ((2.45e-9, 0, "scintillation decay · 2–3 ns", "pl-tq", "pl-dot-q", False), (MU_PULSE_FWHM * 1e-9, 1, f"detector pulse · {MU_PULSE_FWHM:.0f} ns", "pl-tq", "pl-dot-q", True),
            (26e-9, 2, "pion lifetime · 26 ns", "pl-tiv", "pl-dot-iv", True), (MU_GATE_END * 1e-9, 3, f"stretched pulse · {MU_GATE_END:.0f} ns", "pl-tg", "pl-dot-g", True),
            (2.2e-6, 4, "muon lifetime · 2.2 µs", "pl-tiv", "pl-dot-iv", True))
    for sec, k, lab, tcls, dcls, dot in left:
        x = LX(sec)
        o.append(L((x, row(k) + 2.5), (x, ly - (5.5 if not dot else 2.2)), "pl-stem"))
        if dot:
            o.append(C((x, ly), 2, dcls))
        o.append(T(x + 4, row(k), lab, f"pl-ts pl-ti {tcls}", "start"))
    xs = LX(t_lo) + 8
    o.append(L((xs, row(1) + 2.5), (xs, ly - 5.5), "pl-stem"))
    o.append(T(lx1 + 6, row(1), f"LM555 period · {t_lo * 1e3:.0f} ms–{t_hi:.1f} s", "pl-ts pl-ti pl-tg", "end"))
    o.append(L((LX(gap), row(3) + 13), (LX(gap), ly - 2.2), "pl-stem") + C((LX(gap), ly), 2, "pl-dot-iv"))
    o.append(T(lx1 + 6, row(3), f"≈ {gap:.1f} s between", "pl-ts pl-ti pl-tiv", "end"))
    o.append(T(lx1 + 6, row(3) + 10.5, "muons · 100 cm²", "pl-ts pl-ti pl-tiv", "end"))
    # (d) the timer stage: repetition rate against the potentiometer setting
    o.append(panel(400, y0 + 6, "(d)", "TIMER STAGE", "LM555 network of the report"))
    fx0, fx1, fy0, fy1 = 426, 578, y0 + 44, y0 + 126
    FX = lambda rv: fx0 + (fx1 - fx0) * rv / MU_RV
    FY = lambda hz: fy1 - (fy1 - fy0) * math.log10(hz / 0.5) / math.log10(30 / 0.5)
    o.append(L((fx0, fy1), (fx1, fy1), "pl-ax") + L((fx0, fy1), (fx0, fy0 - 6), "pl-ax"))
    for hz in (1, 10):
        o.append(L((fx0, FY(hz)), (fx1, FY(hz)), "pl-grid") + L((fx0 - 3, FY(hz)), (fx0, FY(hz)), "pl-ax") + T(fx0 - 5, FY(hz) + 2.6, str(hz), "pl-num-t", "end"))
    for k in (0, 50, 100):
        o.append(L((FX(k * 1e3), fy1), (FX(k * 1e3), fy1 + 3), "pl-ax") + T(FX(k * 1e3), fy1 + 14, str(k), "pl-num-t"))
    rs = [MU_RV * (i / 120) ** 2 for i in range(121)]
    o.append(PL([(FX(r), FY(mu_timer_f(r))) for r in rs], "pl-curve-g"))
    o.append(C((FX(0), FY(mu_timer_f(0))), 2, "pl-dot-g") + C((FX(MU_RV), FY(mu_timer_f(MU_RV))), 2, "pl-dot-g"))
    o.append(T(FX(0) + 6, FY(mu_timer_f(0)) + 3, f"{mu_timer_f(0):.1f} Hz", "pl-ts pl-ti pl-tg", "start"))
    o.append(T(FX(MU_RV), FY(mu_timer_f(MU_RV)) - 6, f"{mu_timer_f(MU_RV):.1f} Hz", "pl-ts pl-ti pl-tg", "end"))
    R1s, R2s = sub("R", "1"), sub("R", "2")
    o.append(T(fx1, FY(9.2), f'f = 1.44 / [({R1s}+ 2{R2s}+ 2R) C]', "pl-ts pl-ti", "end"))
    o.append(T(fx1, FY(9.2) + 11, "4.7 kΩ · 1 kΩ · 10 µF", "pl-ts pl-ti", "end"))
    o.append(T(fx0 + 3, fy0 - 10, "f (Hz)", "pl-ts pl-ti", "start") + T((fx0 + fx1) / 2, fy1 + 26, "potentiometer R (kΩ)", "pl-ts pl-ti"))
    stage = svg_wrap(W_, H_, "".join(o), "Plan view of the scintillation counter with a muon crossing the wrapped plastic tile, the light guide and the "
                     "photomultiplier; the recorded detector pulse and the stretched pulse that follows it; the time scales of the chain on a "
                     "logarithmic axis from nanoseconds to seconds; and the repetition rate of the LM555 timer network against its potentiometer setting")
    return plate(12, "muon", "Scintillation Counter and Pulse Chain", "plastic scintillator · photomultiplier at 800 V · LM555 timer stage", stage,
                 [("track", "muon"), ("photon", "scintillation light"), ("curve", "detector pulse"), ("curve-gold", "stretched pulse · timer stage")],
                 "Drawn for this page. The pulse pair is redrawn from parameters read off the oscilloscope record of the report, the timer range is "
                 "computed from the component values of its schematic, and the flux is the Particle Data Group value; no figure or photograph of "
                 "the report is reproduced. Experimental project, İstanbul University (2020–2022); report <i>Doğanın Senfonisi</i> (in Turkish).",
                 "Fig. 12: the scintillation counter, the recorded pulse pair, the time scales of the chain and the range of the timer stage.")


# ================================================================ Fig. 8: the local language-model assistant
# Turquoise = what runs today, gold = prototype or planned, ivory dotted = outside the laptop.  The dashed turquoise
# outline is the laptop itself: everything inside it runs locally.
def fig8():
    W_, H_ = 600, 400
    o = []
    o.append(panel(14, 18, "(a)", "LOCAL STACK", "one CPU-only laptop · nothing leaves the machine"))
    o.append('<rect class="pl-ol" x="14" y="40" width="430" height="288" rx="10"/>')
    bw, bh = 116, 48
    xs = (30, 172, 314)
    y1, y2 = 104, 200

    def box(x, y, head, subline, kind=""):
        cls = {"": "pl-box", "dev": "pl-box pl-box-dev", "ext": "pl-box pl-box-ext"}[kind]
        tc = {"": "", "dev": " pl-goldt", "ext": " pl-ivt"}[kind]
        return (f'<rect class="{cls}" x="{x}" y="{y}" width="{bw if kind != "ext" else 124}" height="{bh}" rx="3"/>'
                + T(x + (bw if kind != "ext" else 124) / 2, y + 21, head, "pl-cap" + tc)
                + T(x + (bw if kind != "ext" else 124) / 2, y + 35, subline, "pl-caps" + tc))

    # row 1: what runs today
    o.append(box(xs[0], y1, "JAN", "local assistant"))
    o.append(box(xs[1], y1, "LLAMA.CPP", "built into Jan"))
    o.append(box(xs[2], y1, "MINISTRAL 3 3B", "GGUF · Q4_K_M"))
    for a, b in ((xs[0] + bw, xs[1]), (xs[1] + bw, xs[2])):
        o.append(arrow((a + 2, y1 + bh / 2), (b - 3, y1 + bh / 2), "pl-signal", 4.6))
    o.append(circled((xs[0] + 6, y1 - 21), 1) + callout(xs[0] + 18, y1 - 18, "INTERFACE", "desktop app"))
    o.append(circled((xs[1] + 6, y1 - 21), 2) + callout(xs[1] + 18, y1 - 18, "RUNTIME", "CPU inference"))
    o.append(circled((xs[2] + 6, y1 - 21), 3) + callout(xs[2] + 18, y1 - 18, "MODEL", "open weights · Apache 2.0"))
    # row 2: knowledge base (exists), adaptation and tools (planned)
    o.append(box(xs[0], y2, "OBSIDIAN VAULT", "thesis · papers · memory"))
    o.append(box(xs[1], y2, "LORA", "fine-tuning", "dev"))
    o.append(box(xs[2], y2, "SHELL · GIT · SSH", "via function calling", "dev"))
    mid = lambda x: x + bw / 2
    o.append(arrow((mid(xs[0]), y2 - 2), (mid(xs[0]), y1 + bh + 3), "pl-dev", 4.6, "pl-tip-dev"))
    o.append(T(mid(xs[0]) + 6, (y1 + bh + y2) / 2 + 3, "retrieval · prototype", "pl-caps pl-goldt", "start"))
    o.append(arrow((mid(xs[1]), y2 - 2), (mid(xs[1]), y1 + bh + 3), "pl-dev", 4.6, "pl-tip-dev"))
    o.append(T(mid(xs[1]) + 6, (y1 + bh + y2) / 2 + 3, "adapter", "pl-caps pl-goldt", "start"))
    o.append(arrow((mid(xs[2]), y1 + bh + 2), (mid(xs[2]), y2 - 3), "pl-dev", 4.6, "pl-tip-dev"))
    o.append(T(mid(xs[2]) + 6, (y1 + bh + y2) / 2 + 3, "tool calls", "pl-caps pl-goldt", "start"))
    yc = y2 + bh + 23
    o.append(circled((xs[0] + 6, yc - 3), 4) + callout(xs[0] + 18, yc, "KNOWLEDGE BASE", "curated Markdown notes"))
    o.append(circled((xs[1] + 6, yc - 3), 5) + callout(xs[1] + 18, yc, "ADAPTATION", "later stage", cls="pl-goldt"))
    o.append(circled((xs[2] + 6, yc - 3), 6) + callout(xs[2] + 18, yc, "AGENT TOOLS", "planned", cls="pl-goldt"))
    # the laptop itself
    o.append(callout(30, 306, "ARCH LINUX LAPTOP", "Intel i5-1340P · ≈ 8 GB RAM · no dedicated GPU", cls="pl-ivt"))
    # outside the laptop: no cloud service; the LMU workstation over SSH (planned)
    ex = 462
    o.append(box(ex, y1, "CLOUD APIs", "not used", "ext"))
    o.append(L((ex + 62 - 28, y1 + 18.5), (ex + 62 + 28, y1 + 18.5), "pl-strike"))
    o.append(callout(ex + 6, y1 - 18, "NO CLOUD", "no API key · no subscription", cls="pl-ivt"))
    o.append(box(ex, y2, "LMU WORKSTATION", "DMRG · Julia jobs", "ext"))
    o.append(arrow((xs[2] + bw + 2, y2 + bh / 2), (ex - 3, y2 + bh / 2), "pl-dev", 4.6, "pl-tip-dev"))
    o.append(T((xs[2] + bw + ex) / 2, y2 + bh / 2 - 7, "SSH", "pl-cap pl-goldt pl-hl"))
    o.append(callout(ex + 6, yc, "REMOTE COMPUTE", "planned", cls="pl-goldt"))
    o.append(L((14, 352), (586, 352), "pl-rule"))
    o.append(T(14, 374, "A 4-bit quantised 3B model fits in the laptop’s memory and runs on its CPU through llama.cpp, without any network service;", "pl-ts", "start"))
    o.append(T(14, 389, "retrieval over the notes is at prototype stage, while agent tools, remote jobs and LoRA adaptation are planned (amber).", "pl-ts", "start"))
    stage = svg_wrap(W_, H_, "".join(o), "Architecture of the local assistant: the Jan desktop app, the llama.cpp runtime and the quantised "
                     "Ministral 3 3B model on one laptop, an Obsidian knowledge base for retrieval, and planned LoRA adaptation, agent tools "
                     "and SSH access to the LMU workstation")
    return plate(8, "local", "Local Assistant Stack", "llama.cpp · 4-bit open weights · CPU only", stage,
                 [("outline", "runs locally"), ("flow", "working pipeline"), ("dev", "prototype or planned"), ("base", "external system")],
                 "Personal project (2026–present); runtime, interface and model weights are open-source or open-weight.",
                 "Fig. 8: architecture of the local language-model assistant.")


# ================================================================ Fig. 3–6: the researcher profile
# Every curve on these four plates is computed here or quoted from the thesis validation tables; the two textbook panels
# of Fig. 6 and the sampler of Fig. 5 are toy models computed for this page.
def pbox(x, y, w, h, head, subline=None, kind=""):
    """a labelled box: plain (human decision), "strong" (verified / established), "dev" (developing, amber), "ext" (outside)"""
    cls = {"": "pl-box", "dev": "pl-box pl-box-dev", "ext": "pl-box pl-box-ext", "strong": "pl-box pl-box-strong"}[kind]
    tc = {"": " pl-ivt", "dev": " pl-goldt", "ext": " pl-ivt", "strong": ""}[kind]
    o = f'<rect class="{cls}" x="{n1(x)}" y="{n1(y)}" width="{n1(w)}" height="{n1(h)}" rx="3"/>'
    if subline is None:
        return o + T(x + w / 2, y + h / 2 + 2.6, head, "pl-cap" + tc)
    return o + T(x + w / 2, y + h / 2 - 2.2, head, "pl-cap" + tc) + T(x + w / 2, y + h / 2 + 10.2, subline, "pl-caps" + tc)

def log_ticks(lo, hi, X, y, step=1, fmt=None):
    """tick marks and 10^k labels along a horizontal log axis"""
    o = []
    for k in range(lo, hi + 1, step):
        o.append(L((X(k), y), (X(k), y + 3), "pl-ax") + T(X(k), y + 13, fmt(k) if fmt else sup("10", "−%d" % -k if k < 0 else str(k)), "pl-num-t"))
    return "".join(o)

# ---------------------------------------------------------------- Fig. 3: theory
def th_split(S0, N=900, pad=4.5):
    """tunnelling splitting of the double well V = (x^2 - a^2)^2 / (8 a^2) (hbar = m = omega = 1), whose instanton has the
    action S0 = 2 a^2 / 3: finite differences on N points and Sturm-sequence bisection for the two lowest levels"""
    a = math.sqrt(1.5 * S0); Lb = a + pad; h = 2 * Lb / (N + 1)
    d = [1 / h ** 2 + ((-Lb + (i + 1) * h) ** 2 - a * a) ** 2 / (8 * a * a) for i in range(N)]
    e2 = (0.5 / h ** 2) ** 2
    def below(lam):
        c = 0; q = d[0] - lam
        if q < 0: c += 1
        for i in range(1, N):
            q = d[i] - lam - e2 / (q if q != 0 else 1e-300)
            if q < 0: c += 1
        return c
    def level(k):
        lo, hi = 0.0, 1.0
        while hi - lo > 1e-15:
            m = 0.5 * (lo + hi)
            if below(m) > k: hi = m
            else: lo = m
        return 0.5 * (lo + hi)
    return level(1) - level(0)

def th_instanton(S0):
    """one-instanton splitting 2 omega sqrt(6 S0 / pi) exp(-S0) of the same double well"""
    return 2 * math.sqrt(6 * S0 / math.pi) * math.exp(-S0)

def fig3():
    W_, H_ = 600, 396
    o = []
    # ---- (a) one programme, four routes
    o.append(panel(14, 18, "(a)", "ONE PROGRAMME", "four routes into strongly coupled gauge theory"))
    bw, bh, by = 124, 36, 62
    xs = (22, 168, 314, 460)
    routes = (("QUANTUM SIMULATION", "Hamiltonian lattice · real time", "strong"), ("EFFECTIVE THEORY", "strong-coupling expansions", "strong"),
              ("EUCLIDEAN LATTICE", "lattice QCD · CDT", "dev"), ("HOLOGRAPHY", "gauge–gravity duality", "dev"))
    yb = 122
    for x, (head, subline, kind) in zip(xs, routes):
        o.append(pbox(x, by, bw, bh, head, subline, kind))
        o.append(L((x + bw / 2, by + bh + 1), (x + bw / 2, yb), "pl-signal" if kind == "strong" else "pl-dev"))
        o.append(C((x + bw / 2, yb), 2.1, "pl-dot-q" if kind == "strong" else "pl-dot-g"))
    o.append(L((xs[0] + bw / 2, yb), (xs[3] + bw / 2, yb), "pl-ax"))
    o.append(callout(303, yb + 16, "NONPERTURBATIVE GAUGE DYNAMICS", "confinement · screening · string breaking · topology · quantum geometry", "middle"))
    # instantons tie the Euclidean path integral to holography
    xa, xb = xs[2] + bw / 2, xs[3] + bw / 2
    o.append(f'<path class="pl-dev" d="M{n1(xa)} {by - 2}Q{n1((xa + xb) / 2)} {by - 26} {n1(xb)} {by - 2}"/>')
    o.append(T((xa + xb) / 2, by - 17, "INSTANTONS · TOPOLOGY", "pl-cap pl-goldt"))
    # real time against imaginary time
    xa, xb = xs[0] + bw / 2, xs[2] + bw / 2
    o.append(f'<path class="pl-arrow" d="M{n1(xa)} {by - 2}Q{n1((xa + xb) / 2)} {by - 32} {n1(xb)} {by - 2}"/>')
    o.append(T((xa + xb) / 2 - 40, by - 19, "real time ↔ imaginary time", "pl-caps"))
    o.append(L((14, 172), (586, 172), "pl-rule"))
    for x in (202, 398):
        o.append(L((x, 182), (x, 384), "pl-rule"))
    y0 = 182; ay0, ay1 = y0 + 46, y0 + 148
    # ---- (b) static sources: the thesis in one picture
    o.append(panel(14, y0 + 6, "(b)", "STATIC SOURCES", "thesis data · C₂ · Table III.3"))
    ax0, ax1 = 40, 188
    X = lambda R: ax0 + (ax1 - ax0) * R / 7
    Y = lambda v: ay1 - (ay1 - ay0) * v / 7
    o.append(L((ax0, ay1), (ax1, ay1), "pl-ax") + L((ax0, ay1), (ax0, ay0 - 6), "pl-ax"))
    for R in (2, 4, 6):
        o.append(L((X(R), ay1), (X(R), ay1 + 3), "pl-ax") + T(X(R), ay1 + 13, str(R), "pl-num-t"))
    for v in (0, 3, 6):
        o.append(L((ax0 - 3, Y(v)), (ax0, Y(v)), "pl-ax") + T(ax0 - 5, Y(v) + 2.6, str(v), "pl-num-t", "end"))
    for m, cs, dc in ((4, "pl-curve", "pl-dot-q"), (0.5, "pl-curve-g", "pl-dot-g")):
        pts = [(X(R), Y(v)) for R, v in TH_VD[m]]
        o.append(PL(pts, cs) + "".join(C(p, 2.1, dc) for p in pts))
    s_h = (TH_VD[4][2][1] - TH_VD[4][1][1]) / 2
    s_l = [(TH_VD[0.5][1][1] - TH_VD[0.5][0][1]) / 2, (TH_VD[0.5][2][1] - TH_VD[0.5][1][1]) / 2]
    o.append(T(X(3) - 4, Y(3.09) - 6, "m = 4", "pl-ts pl-ti pl-tq", "end"))
    o.append(T(X(5) - 5, Y(5.15) - 5, f"{s_h:.2f} J/a", "pl-ts pl-tq", "end"))
    o.append(T(X(6), Y(TH_VD[0.5][2][1]) + 16, "m = 0.5", "pl-ts pl-ti pl-tg", "end"))
    o.append(T(X(5.5), Y(4.2), f"−{100 * (1 - s_l[1] / s_l[0]):.0f} %", "pl-ts pl-tg", "middle"))
    o.append(T(ax0 + 3, ay0 - 10, "V / J", "pl-ts pl-ti", "start") + T((ax0 + ax1) / 2, ay1 + 26, "separation R (links)", "pl-ts pl-ti"))
    # ---- (c) instantons: the exact splitting of a double well against the one-instanton result
    o.append(panel(210, y0 + 6, "(c)", "INSTANTON TUNNELLING", "double well · exact against one instanton"))
    ax0, ax1 = 236, 384
    X = lambda s: ax0 + (ax1 - ax0) * (s - 2) / 12
    Y = lambda lg: ay1 - (ay1 - ay0) * (lg + 6) / 6
    o.append(L((ax0, ay1), (ax1, ay1), "pl-ax") + L((ax0, ay1), (ax0, ay0 - 6), "pl-ax"))
    for s in (2, 8, 14):
        o.append(L((X(s), ay1), (X(s), ay1 + 3), "pl-ax") + T(X(s), ay1 + 13, str(s), "pl-num-t"))
    for k in (0, -3, -6):
        o.append(L((ax0 - 3, Y(k)), (ax0, Y(k)), "pl-ax") + T(ax0 - 5, Y(k) + 2.6, sup("10", str(k).replace("-", "−")) if k else "1", "pl-num-t", "end"))
    o.append(PL([(X(2 + 12 * i / 96), Y(math.log10(th_instanton(2 + 12 * i / 96)))) for i in range(97)], "pl-curve"))
    for s in range(2, 15):
        o.append(C((X(s), Y(math.log10(th_split(s)))), 1.9, "pl-dot-iv"))
    o.append(T(ax0 + 6, ay1 - 24, f'ΔE ≈ 2ω√(6S₀/π) {sup("e", "−S₀")}', "pl-ts pl-tq", "start"))
    o.append(T(ax0 + 6, ay1 - 11, "dots: exact · line: one instanton", "pl-caps", "start"))
    # the double well itself, with the tunnelling path
    wx, wy, wa = 352, ay0 + 4, 18
    o.append(PL([(wx + wa * t, wy + 16 - 13 * (t * t - 1) ** 2) for t in [-1.42 + 2.84 * i / 40 for i in range(41)]], "pl-curve-iv"))
    o.append(L((wx - wa, wy + 12), (wx + wa, wy + 12), "pl-dev"))
    o.append(C((wx - wa, wy + 14.4), 1.8, "pl-dot-g") + C((wx + wa, wy + 14.4), 1.8, "pl-dot-g"))
    o.append(T(wx, wy + 27, "tunnelling", "pl-caps pl-goldt"))
    o.append(T(ax0 + 3, ay0 - 10, "ΔE / ħω", "pl-ts pl-ti", "start") + T((ax0 + ax1) / 2, ay1 + 26, "Euclidean action S₀ / ħ", "pl-ts pl-ti"))
    # ---- (d) gravity as a field theory: counting the modes of a massless spin-2 field
    o.append(panel(406, y0 + 6, "(d)", "GRAVITY AS A FIELD THEORY", "massless spin 2 · modes D(D − 3)/2"))
    cw, gap, cx0, cy = 14, 2.6, 416, ay0 + 4
    groups = (("pl-box pl-box-ext", 4, "4 gauge"), ("pl-box", 4, "4 constraints"), ("pl-bar-g", 2, "2 modes"))
    k = 0
    for cls, n, lab in groups:
        xs_ = [cx0 + (k + i) * (cw + gap) for i in range(n)]
        for x in xs_:
            o.append(f'<rect class="{cls}" x="{n1(x)}" y="{n1(cy)}" width="{cw}" height="{cw}" rx="2"/>')
            if cls == "pl-box pl-box-ext":
                o.append(L((x + 3, cy + cw - 3), (x + cw - 3, cy + 3), "pl-strike"))
        mid = (xs_[0] + xs_[-1] + cw) / 2
        o.append(T(mid, cy + cw + 13, lab, "pl-caps" + (" pl-goldt" if cls == "pl-bar-g" else "")))
        k += n
    o.append(T(cx0, cy - 8, f'{sub("h", "μν")}= {sub("h", "νμ")}in D = 4: 10 components', "pl-ts", "start"))
    o.append(T(cx0, cy + cw + 36, "10 − 4 − 4 = 2 · helicity ±2", "pl-t pl-ti", "start"))
    ty = cy + cw + 60
    o.append(T(cx0, ty, "D", "pl-cap", "start") + T(cx0, ty + 14, "MODES", "pl-cap pl-goldt", "start"))
    for j, D in enumerate((3, 4, 5, 6, 11)):
        x = cx0 + 62 + 26 * j
        o.append(T(x, ty, str(D), "pl-num-t") + T(x, ty + 14, str(D * (D - 3) // 2), "pl-num-t pl-goldt"))
    stage = svg_wrap(W_, H_, "".join(o), "Four routes into strongly coupled gauge theory, quantum simulation, effective theory, the Euclidean "
                     "lattice and holography, joined by nonperturbative gauge dynamics; the static source potential of the thesis at heavy and "
                     "light mass; the exact tunnelling splitting of a double well against the one-instanton result; and the counting of the "
                     "two physical modes of a massless spin-2 field in four dimensions")
    return plate(3, "theory", "Nonperturbative Gauge Dynamics", "one programme · lattice, holography, topology, gravity", stage,
                 [("est", "established"), ("dev", "developing"), ("curve", "heavy matter, m = 4"), ("curve-gold", "light matter, m = 0.5")],
                 "(b) Thesis data, Table III.3. (c) Computed for this page: the exact levels of a double well against the one-instanton "
                 "formula. (d) The modes of a massless spin-2 field.",
                 "Fig. 3: one programme around nonperturbative gauge dynamics, the static source potential of the thesis, instanton "
                 "tunnelling in a double well and the modes of a massless spin-2 field.")

# ---------------------------------------------------------------- Fig. 4: computation
# thesis, Table II.1 and Sec. II.5: sector dimensions; Tables II.2 and IV.x: agreement with exact or independent results
CO_DIMS = [("C₂ · all product states", 4 ** 12 * 6 ** 13, "2.2 × 10¹⁷", "q"), ("C₂ · fixed G₃, D, N (R = 4)", 6713288, "6,713,288", "q"),
           ("C₂ · gauge-invariant (R = 4)", 27580, "27,580", "q"), ("C₄ · largest complete sector", 23955559, "23,955,559", "g")]
CO_PREC = [("2nd propagation · quench", 8.5e-14), ("re-derivation · ⟨H₀⟩", 1.9e-12), ("DMRG · 1 − F, 12 states", 3.8e-12),
           ("TDVP · quench", 5.7e-11), ("2nd propagation · ramp", 1.6e-9)]
CO_PRED = [("first evaluation", [("pl-bar-q", 18), ("pl-bar-iv", 1), ("pl-bar-lim", 1), ("gate", 9)]),
           ("after numerical re-run", [("pl-bar-q", 26), ("pl-bar-g", 1), ("pl-bar-iv", 1), ("pl-bar-lim", 1)])]

def fig4():
    W_, H_ = 600, 396
    o = []
    # ---- (a) Hilbert space: from all product states to the gauge-invariant block
    o.append(panel(14, 18, "(a)", "HILBERT SPACE", "complete sectors · no truncation"))
    bx0, bx1 = 24, 272
    X = lambda lg: bx0 + (bx1 - bx0) * lg / 18
    for j, (lab, n, txt, c) in enumerate(CO_DIMS):
        y = 58 + 30 * j + (8 if j == 3 else 0)
        xe = X(math.log10(n))
        o.append(T(bx0, y - 5, lab, "pl-caps" + (" pl-goldt" if c == "g" else ""), "start"))
        o.append(f'<rect class="pl-bar-{c}" x="{bx0}" y="{y}" width="{n1(xe - bx0)}" height="7" rx="1.5"/>')
        if xe > 210:
            o.append(T(xe, y - 5, txt, "pl-num-t", "end"))
        else:
            o.append(T(xe + 5, y + 6.2, txt, "pl-num-t", "start"))
    yax = 168
    o.append(L((bx0, yax), (bx1, yax), "pl-ax") + log_ticks(0, 18, X, yax, 6, lambda k: sup("10", str(k)) if k else "1"))
    o.append(L((294, 10), (294, 188), "pl-rule"))
    # ---- (b) pipeline with gates and an independent second code
    o.append(panel(304, 18, "(b)", "WORKFLOW", "solvers · predeclared gates · second code"))
    bw, bh = 118, 40
    A, B, Cc, D = (314, 52), (460, 52), (460, 122), (314, 122)
    o.append(pbox(*A, bw, bh, "MODEL · SECTORS", "Gauss law · labels Dᵥ"))
    o.append(pbox(*B, bw, bh, "SOLVERS", "sparse ED · DMRG · TDVP", "strong"))
    o.append(pbox(*Cc, bw, bh, "GATES", "fixed before the data", "strong"))
    o.append(pbox(*D, bw, bh, "OBSERVABLES", f'V(R) · {sub("P", "conn")}· τ', "strong"))
    o.append(arrow((A[0] + bw + 2, A[1] + bh / 2), (B[0] - 3, B[1] + bh / 2), "pl-signal", 4.6))
    o.append(arrow((B[0] + bw / 2, B[1] + bh + 2), (Cc[0] + bw / 2, Cc[1] - 3), "pl-signal", 4.6))
    o.append(arrow((Cc[0] - 2, Cc[1] + bh / 2), (D[0] + bw + 3, D[1] + bh / 2), "pl-signal", 4.6))
    o.append(arrow((D[0] + bw / 2, D[1] - 2), (A[0] + bw / 2, A[1] + bh + 3), "pl-dev", 4.6, "pl-tip-dev"))
    o.append(T(A[0] + bw / 2 + 6, (A[1] + bh + D[1]) / 2 + 3, "SECOND CODE", "pl-cap pl-goldt", "start"))
    o.append(T(304, 182, "every exact datum re-derived independently", "pl-caps", "start"))
    o.append(L((14, 198), (586, 198), "pl-rule"))
    # ---- (c) precision: agreement with exact or independent results
    y0 = 212
    o.append(panel(14, y0, "(c)", "AGREEMENT", "with exact or independent results"))
    px0, px1 = 150, 378
    X = lambda lg: px0 + (px1 - px0) * (lg + 14) / 6
    yax = 364
    for j, (lab, v) in enumerate(CO_PREC):
        y = y0 + 34 + 23 * j
        o.append(T(20, y + 3, lab, "pl-ts", "start"))
        o.append(L((px0, y), (X(math.log10(v)), y), "pl-grid") + C((X(math.log10(v)), y), 2.6, "pl-dot-q"))
        mant, ex = ("%.1e" % v).split("e")
        right = math.log10(v) < -11
        o.append(T(X(math.log10(v)) + (6 if right else -6), y + 3, f'{mant} × {sup("10", "−%d" % -int(ex))}', "pl-num-t", "start" if right else "end"))
    for j, (lg, lab) in enumerate(((-9, "gate for 1 − F"), (-8, "gate for observables"))):
        o.append(L((X(lg), y0 + 30), (X(lg), yax), "pl-ideal") + T(X(lg) + 2, y0 + 12 + 11 * j, lab, "pl-caps", "end"))
    o.append(L((px0, yax), (px1, yax), "pl-ax") + log_ticks(-14, -8, X, yax, 2))
    o.append(L((394, y0 - 4), (394, 390), "pl-rule"))
    # ---- (d) the predictions, fixed before the data
    o.append(panel(404, y0, "(d)", "PREDICTIONS", "29 fixed before the data"))
    qx0, qw = 410, 172
    u = qw / 29
    for j, (lab, segs) in enumerate(CO_PRED):
        y = y0 + 48 + 52 * j
        o.append(T(qx0, y - 7, lab, "pl-caps", "start"))
        x = qx0
        for cls, n in segs:
            w = n * u
            if cls == "gate":
                o.append(f'<rect class="pl-box pl-box-ext" x="{n1(x + 0.6)}" y="{y}" width="{n1(w - 1.2)}" height="12" rx="1.5"/>')
            else:
                o.append(f'<rect class="{cls}" x="{n1(x + 0.6)}" y="{y}" width="{n1(w - 1.2)}" height="12" rx="1.5"/>')
            if n > 2:
                o.append(T(x + w / 2, y + 24, str(n), "pl-num-t"))
            x += w
    ky = y0 + 152
    keys = (("pl-bar-q", "supported"), ("pl-bar-g", "partial"), ("pl-bar-iv", "not supported"), ("pl-bar-lim", "exploratory"), ("gate", "not evaluable"))
    for j, (cls, lab) in enumerate(keys):
        x, y = qx0 + 88 * (j % 2), ky + 13 * (j // 2)
        rc = "pl-box pl-box-ext" if cls == "gate" else cls
        o.append(f'<rect class="{rc}" x="{x}" y="{y - 6.5}" width="8" height="8" rx="1.5"/>' + T(x + 12, y + 0.5, lab, "pl-caps", "start"))
    stage = svg_wrap(W_, H_, "".join(o), "Sizes of the Hilbert spaces from all product states to the gauge-invariant sector; the numerical "
                     "workflow from model and sectors through solvers and predeclared gates to observables, with an independent second code; "
                     "agreement of tensor-network and independent calculations with exact results; and the outcomes of 29 predictions fixed "
                     "before the data")
    return plate(4, "computation", "Verified Numerics", "complete sectors · independent checks · predeclared criteria", stage,
                 [("flow", "data flow"), ("dev", "independent check"), ("curve", "agreement reached"), ("limit", "predeclared tolerance")],
                 "All numbers from the M.Sc. thesis (Table II.1, Sec. II.5 and Ch. IV).",
                 "Fig. 4: Hilbert-space sizes, the verified numerical workflow, agreement with exact results and the outcomes of "
                 "predeclared predictions.")

# ---------------------------------------------------------------- Fig. 5: AI-augmented research
class XRng:
    """xorshift64*: the same stream on every Python version"""
    def __init__(self, seed):
        self.s = seed & 0xFFFFFFFFFFFFFFFF or 1
    def u(self):
        s = self.s; s ^= s >> 12; s ^= (s << 25) & 0xFFFFFFFFFFFFFFFF; s ^= s >> 27; self.s = s
        return ((s * 0x2545F4914F6CDD1D) & 0xFFFFFFFFFFFFFFFF) / 2.0 ** 64
    def n(self):
        return math.sqrt(-2 * math.log(self.u() or 1e-300)) * math.cos(2 * math.pi * self.u())

AI_BETA, AI_SIG, AI_STEP = 6.0, 0.25, 0.35
def ai_logpi(x):
    return -AI_BETA * (x * x - 1) ** 2
def ai_logq(x):
    s2 = 2 * AI_SIG * AI_SIG
    return math.log(0.5 * (math.exp(-(x - 1) ** 2 / s2) + math.exp(-(x + 1) ** 2 / s2)))
def ai_chain(kind, n, seed=12345):
    """Metropolis-Hastings on pi ~ exp(-6 (x^2 - 1)^2): a local random walk, or independent proposals from a two-Gaussian
    mixture fitted to the wells; the acceptance step keeps pi exact in both cases"""
    r = XRng(seed); x = 1.0; out = []
    for _ in range(n):
        if kind == "rw":
            y = x + AI_STEP * r.n(); la = ai_logpi(y) - ai_logpi(x)
        else:
            y = (1 if r.u() < 0.5 else -1) + AI_SIG * r.n(); la = ai_logpi(y) - ai_logpi(x) + ai_logq(x) - ai_logq(y)
        if la >= 0 or r.u() < math.exp(la):
            x = y
        out.append(x)
    return out
def ai_acf(xs, lags):
    n = len(xs); m = sum(xs) / n; d = [x - m for x in xs]; v = sum(t * t for t in d) / n
    return [sum(d[i] * d[i + k] for i in range(n - k)) / ((n - k) * v) for k in lags]

def fig5():
    W_, H_ = 600, 400
    o = []
    # ---- (a) the controlled loop
    o.append(panel(14, 18, "(a)", "CONTROLLED LOOP", "AI assists · checks decide"))
    bw, bh, sw = 112, 40, 100
    top, right, bot, left = (96, 54), (186, 136), (96, 218), (18, 136)
    o.append(pbox(*top, bw, bh, "FORMULATE", "model · method · criteria"))
    o.append(pbox(*right, sw, bh, "IMPLEMENT", "Claude Code · Codex", "dev"))
    o.append(pbox(*bot, bw, bh, "VERIFY", "identities · exact benchmarks", "strong"))
    o.append(pbox(*left, sw, bh, "INTERPRET", "physics · conclusions"))
    o.append(arrow((top[0] + bw - 12, top[1] + bh + 2), (right[0] + 34, right[1] - 3), "pl-signal", 4.4))
    o.append(arrow((right[0] + 34, right[1] + bh + 2), (bot[0] + bw - 12, bot[1] - 3), "pl-signal", 4.4))
    o.append(arrow((bot[0] + 12, bot[1] - 2), (left[0] + sw - 34, left[1] + bh + 3), "pl-signal", 4.4))
    o.append(arrow((left[0] + sw - 34, left[1] - 2), (top[0] + 12, top[1] + bh + 3), "pl-signal", 4.4))
    o.append(callout(152, 152, "HUMAN-LED", "AI as a tool", "middle"))
    # the local assistant feeds literature and review into the loop
    la = (96, 300)
    o.append(pbox(*la, bw, bh, "LOCAL ASSISTANT", "open weights · retrieval", "dev"))
    o.append(arrow((la[0] + bw / 2, la[1] - 2), (bot[0] + bw / 2, bot[1] + bh + 3), "pl-dev", 4.4, "pl-tip-dev"))
    o.append(T(la[0] + bw / 2 + 6, (la[1] + bot[1] + bh) / 2 + 3, "review · consistency", "pl-caps pl-goldt", "start"))
    o.append(T(20, 366, "Generated code enters the work only after", "pl-ts", "start"))
    o.append(T(20, 380, "the checks my own code has to pass.", "pl-ts", "start"))
    o.append(L((294, 10), (294, 392), "pl-rule"))
    # ---- (b) learned proposals: traces of the two chains
    o.append(panel(304, 18, "(b)", "LEARNED PROPOSALS", "two-well target · both chains exact"))
    n_tr, stride = 160, 1
    rw, ind = ai_chain("rw", 20000), ai_chain("ind", 20000)
    tx0, tx1 = 314, 580
    for j, (xs, cls, lab) in enumerate(((rw, "pl-curve", "local random walk · step 0.35"), (ind, "pl-curve-g", "learned mixture proposal"))):
        yc = 78 + 66 * j
        Y = lambda v: yc - 17 * v
        o.append(T(tx0, yc - 30, lab, "pl-caps" + (" pl-goldt" if j else ""), "start"))
        o.append(L((tx0, Y(1)), (tx1, Y(1)), "pl-ideal") + L((tx0, Y(-1)), (tx1, Y(-1)), "pl-ideal"))
        o.append(PL([(tx0 + (tx1 - tx0) * i / (n_tr - 1), Y(xs[i])) for i in range(0, n_tr, stride)], cls.replace("pl-curve", "pl-trace")))
        o.append(T(tx0 - 4, yc - 17 + 2.6, "+1", "pl-num-t", "end") + T(tx0 - 4, yc + 17 + 2.6, "−1", "pl-num-t", "end"))
    o.append(T(tx1, 190, f"first {n_tr} steps of 20,000", "pl-caps", "end"))
    o.append(L((304, 204), (586, 204), "pl-rule"))
    # ---- (c) autocorrelation of the two chains
    o.append(panel(304, 218, "(c)", "AUTOCORRELATION", "the cost a proposal has to save"))
    lags = list(range(0, 151, 5))
    ax0, ax1, ay0, ay1 = 330, 580, 262, 350
    X = lambda k: ax0 + (ax1 - ax0) * k / 150
    Y = lambda r: ay1 - (ay1 - ay0) * r
    o.append(L((ax0, ay1), (ax1, ay1), "pl-ax") + L((ax0, ay1), (ax0, ay0 - 6), "pl-ax"))
    for k in (0, 50, 100, 150):
        o.append(L((X(k), ay1), (X(k), ay1 + 3), "pl-ax") + T(X(k), ay1 + 13, str(k), "pl-num-t"))
    for v in (0, 1):
        o.append(L((ax0 - 3, Y(v)), (ax0, Y(v)), "pl-ax") + T(ax0 - 5, Y(v) + 2.6, str(v), "pl-num-t", "end"))
    r_rw, r_ind = ai_acf(rw, lags), ai_acf(ind, lags)
    o.append(PL([(X(k), Y(r)) for k, r in zip(lags, r_rw)], "pl-curve") + PL([(X(k), Y(max(-0.05, r))) for k, r in zip(lags, r_ind)], "pl-curve-g"))
    o.append(T(X(150), Y(r_rw[-1]) - 6, f"ρ(150) = {r_rw[-1]:.2f}", "pl-ts pl-tq", "end"))
    o.append(T(X(16), Y(0.12) - 2, f"ρ(5) = {abs(r_ind[1]):.2f}" if abs(r_ind[1]) < 0.005 else f"ρ(5) = {r_ind[1]:.2f}".replace("-", "−"), "pl-ts pl-tg", "start"))
    o.append(T(ax0 + 3, ay0 - 10, "ρ(k)", "pl-ts pl-ti", "start") + T((ax0 + ax1) / 2, ay1 + 26, "lag k (steps)", "pl-ts pl-ti"))
    o.append(T(304, 392, "α = min{1, π(x′) q(x) / π(x) q(x′)} keeps π exact", "pl-caps", "start"))
    stage = svg_wrap(W_, H_, "".join(o), "A human-led research loop in which formulation and interpretation stay with the researcher, "
                     "implementation is assisted by AI tools and every result passes verification, with a local assistant feeding review and "
                     "consistency checks; traces of a local random-walk sampler and of a learned mixture proposal on a two-well target; and "
                     "their autocorrelation functions")
    return plate(5, "ai", "Controlled Research Loop", "AI-augmented development, human-led · learned proposals tested exactly", stage,
                 [("flow", "loop direction"), ("dev", "AI tooling"), ("curve", "local random walk"), ("curve-gold", "learned proposal")],
                 "(b, c) Toy example computed for this page: a two-well target sampled by a local random walk and by a learned mixture "
                 "proposal, 20,000 steps each.",
                 "Fig. 5: a human-led research loop with AI tooling, and a learned proposal against a local random walk in an exact "
                 "Metropolis–Hastings sampler.")

# ---------------------------------------------------------------- Fig. 6: industrial interests
def in_pl(d, p):
    """logical error rate of the distance-d bit-flip repetition code with independent errors and majority decoding"""
    return sum(math.comb(d, k) * p ** k * (1 - p) ** (d - k) for k in range((d + 1) // 2, d + 1))
def in_lambda(x):
    """three levels |a>, |b> at 0 and a mediator |m> at Delta = 1, coupled with t = x: the exact shift of the bright state"""
    return (1 - math.sqrt(1 + 8 * x * x)) / 2

def fig6():
    W_, H_ = 600, 400
    o = []
    # ---- (a) the maturity map
    o.append(panel(14, 18, "(a)", "MATURITY MAP", "established base · developing directions"))
    cx, cy = 152, 116
    o.append(f'<ellipse class="pl-curve-gd" cx="{cx}" cy="{cy}" rx="108" ry="56"/>')
    o.append(f'<ellipse class="pl-curve" cx="{cx}" cy="{cy}" rx="66" ry="36"/>')
    o.append(callout(cx, cy - 2, "QUANTUM SIMULATION", "exact · tensor networks · HPC", "middle"))
    outer = ((-150, "QUANTUM ALGORITHMS", (22, 52), "start", (40, 56)), (-30, "ERROR CORRECTION", (282, 52), "end", (264, 56)),
             (150, "COLD-ATOM MAPPING", (22, 196), "start", (40, 186)), (30, "MACHINE LEARNING", (282, 196), "end", (264, 186)))
    for ang, lab, (lx, ly), anc, lp in outer:
        a = math.radians(ang); p = (cx + 108 * math.cos(a), cy + 56 * math.sin(a))
        o.append(L(lp, p, "pl-lead") + C(p, 2.6, "pl-dot-g") + T(lx, ly, lab, "pl-cap pl-goldt", anc))
    o.append(L((294, 10), (294, 392), "pl-rule"))
    # ---- (b) error correction: the repetition code
    o.append(panel(304, 18, "(b)", "ERROR CORRECTION", "bit-flip repetition code · majority vote"))
    ax0, ax1, ay0, ay1 = 334, 580, 58, 170
    X = lambda lg: ax0 + (ax1 - ax0) * (lg + 3) / (3 - math.log10(2))
    Y = lambda lg: ay1 - (ay1 - ay0) * (lg + 12) / 12
    o.append(L((ax0, ay1), (ax1, ay1), "pl-ax") + L((ax0, ay1), (ax0, ay0 - 6), "pl-ax"))
    for k in (-3, -2, -1):
        o.append(L((X(k), ay1), (X(k), ay1 + 3), "pl-ax") + T(X(k), ay1 + 13, sup("10", "−%d" % -k), "pl-num-t"))
    o.append(L((X(math.log10(0.5)), ay1), (X(math.log10(0.5)), ay1 + 3), "pl-ax") + T(X(math.log10(0.5)), ay1 + 13, "½", "pl-num-t"))
    for k in (0, -6, -12):
        o.append(L((ax0 - 3, Y(k)), (ax0, Y(k)), "pl-ax") + T(ax0 - 5, Y(k) + 2.6, sup("10", "−%d" % -k) if k else "1", "pl-num-t", "end"))
    ps = [10 ** (-3 + (3 - 0.30103) * i / 80) for i in range(81)]
    for d, cls, tc in ((1, "pl-curve-ivd", "pl-ivt"), (3, "pl-curve", "pl-tq"), (5, "pl-curve-d", "pl-tq"), (7, "pl-curve-g", "pl-tg")):
        o.append(PL([(X(math.log10(p)), Y(max(-12, math.log10(in_pl(d, p))))) for p in ps if math.log10(in_pl(d, p)) >= -12.2], cls))
        o.append(T(X(-3) + 4, Y(math.log10(in_pl(d, 1e-3))) + (11 if d > 1 else -5), f"d = {d}", f"pl-ts {tc}", "start"))
    o.append(C((X(math.log10(0.5)), Y(math.log10(0.5))), 2.4, "pl-dot-iv"))
    o.append(T(ax0 + 3, ay0 - 10, "logical error", "pl-ts pl-ti", "start") + T((ax0 + ax1) / 2, ay1 + 26, "physical error p", "pl-ts pl-ti"))
    o.append(L((304, 204), (586, 204), "pl-rule"))
    # ---- (c) second-order couplings from a detuned mediator
    o.append(panel(14, 218, "(c)", "SECOND-ORDER COUPLINGS", "detuned mediator · exact against perturbation theory"))
    ax0, ax1, ay0, ay1 = 142, 282, 262, 350
    X = lambda lg: ax0 + (ax1 - ax0) * (lg + 2) / 2
    Y = lambda lg: ay1 - (ay1 - ay0) * (lg + 4) / 4
    o.append(L((ax0, ay1), (ax1, ay1), "pl-ax") + L((ax0, ay1), (ax0, ay0 - 6), "pl-ax"))
    for k in (-2, -1, 0):
        o.append(L((X(k), ay1), (X(k), ay1 + 3), "pl-ax") + T(X(k), ay1 + 13, sup("10", "−%d" % -k) if k else "1", "pl-num-t"))
    for k in (0, -2, -4):
        o.append(L((ax0 - 3, Y(k)), (ax0, Y(k)), "pl-ax") + T(ax0 - 5, Y(k) + 2.6, sup("10", "−%d" % -k) if k else "1", "pl-num-t", "end"))
    xs = [10 ** (-2 + 1.6 * i / 64) for i in range(65)]
    err2 = [(x, abs(-2 * x * x - in_lambda(x)) / abs(in_lambda(x))) for x in xs]
    err4 = [(x, abs(-2 * x * x + 4 * x ** 4 - in_lambda(x)) / abs(in_lambda(x))) for x in xs]
    o.append(PL([(X(math.log10(x)), Y(math.log10(e))) for x, e in err2 if e > 1e-4], "pl-curve"))
    o.append(PL([(X(math.log10(x)), Y(math.log10(e))) for x, e in err4 if e > 1e-4], "pl-curve-g"))
    o.append(T(X(math.log10(0.4)), Y(math.log10(err2[-1][1])) - 6, "2nd order", "pl-ts pl-tq", "end"))
    o.append(T(X(math.log10(0.3)) + 4, Y(-1.75), "4th order", "pl-ts pl-tg", "start"))
    o.append(T(ax0 + 3, ay0 - 10, "relative error", "pl-ts pl-ti", "start") + T((ax0 + ax1) / 2, ay1 + 26, "coupling t / detuning Δ", "pl-ts pl-ti"))
    # the three levels
    lx, ly = 20, 276
    o.append(L((lx, ly + 70), (lx + 26, ly + 70), "pl-curve-iv") + L((lx + 44, ly + 70), (lx + 70, ly + 70), "pl-curve-iv") + L((lx + 22, ly + 10), (lx + 48, ly + 10), "pl-curve-g"))
    o.append(L((lx + 13, ly + 68), (lx + 30, ly + 12), "pl-arrow") + L((lx + 57, ly + 68), (lx + 40, ly + 12), "pl-arrow"))
    o.append(T(lx + 13, ly + 82, "|a⟩", "pl-ts pl-ti") + T(lx + 57, ly + 82, "|b⟩", "pl-ts pl-ti") + T(lx + 35, ly + 2, "|m⟩", "pl-ts pl-ti pl-tg"))
    o.append(T(lx + 14, ly + 42, "t", "pl-ts pl-ti pl-tq", "end") + T(lx + 56, ly + 42, "t", "pl-ts pl-ti pl-tq", "start"))
    o.append(L((lx + 78, ly + 70), (lx + 78, ly + 10), "pl-ideal") + T(lx + 81, ly + 44, "Δ", "pl-ts pl-ti", "start"))
    o.append(L((294, 212), (294, 392), "pl-rule"))
    # ---- (d) practice: the toolbox behind the results
    o.append(panel(304, 218, "(d)", "PRACTICE", "tools and habits behind every result"))
    chips = (("PYTHON", "NumPy · SciPy sparse"), ("JULIA", "ITensors · KrylovKit"), ("LINUX · BASH", "SLURM-managed HPC"),
             ("GIT · LATEX", "versions · documentation"))
    for j, (h, s) in enumerate(chips):
        x, y = 312 + 138 * (j % 2), 240 + 48 * (j // 2)
        o.append(pbox(x, y, 130, 38, h, s, "strong"))
    o.append(pbox(312, 340, 268, 38, "CRITERIA FIXED IN ADVANCE", "independent implementations · every outcome reported", "dev"))
    stage = svg_wrap(W_, H_, "".join(o), "A maturity map with quantum simulation as the established base and quantum algorithms, error "
                     "correction, machine learning and cold-atom mapping as developing directions; the logical error rate of the bit-flip "
                     "repetition code for distances one to seven; the error of second- and fourth-order perturbation theory for a detuned "
                     "mediator; and the tools and habits behind the work")
    return plate(6, "industry", "From Simulation to Quantum Technology", "established base · developing directions · engineering practice", stage,
                 [("ring-est", "established"), ("ring-dev", "developing"), ("curve", "computed, exact"), ("curve-gold", "higher order")],
                 "(b, c) Textbook models computed for this page: the bit-flip repetition code, and three levels coupled through one "
                 "detuned mediator.",
                 "Fig. 6: maturity map of the industrial interests, error suppression in the repetition code, second-order couplings "
                 "from a detuned mediator and the engineering practice behind the work.")


# ================================================================ card thumbnails: ink drawings of each plate on the paper cards
def _hexpts(cx, cy, r):
    return [(cx + r * math.cos(math.radians(90 + 60 * k)), cy + r * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
def thumb(key):
    o = []
    if key == "msc":
        a, b = _hexpts(42, 32, 18), _hexpts(73.2, 32, 18)
        o.append(PL(a, "cf-ink", closed=True) + PL(b, "cf-ink", closed=True))
        corridor = [(10.8, 50), (26.4, 41), (42, 50), (57.6, 41), (57.6, 23), (73.2, 14), (88.8, 23), (104.4, 14)]
        o.append(L((10.8, 50), (26.4, 41), "cf-ink") + L((88.8, 23), (104.4, 14), "cf-ink"))
        o.append(PL(corridor, "cf-key"))
        o.append(C((10.8, 50), 3.2, "cf-src") + C((104.4, 14), 3.2, "cf-src"))
    elif key == "heat":
        a0, b0 = 10 * HE_NM, 30 * HE_NM
        X = lambda x: 24 + 74 * (x - a0) / (b0 - a0)
        Y = lambda e: 59 - 54 * (e - 26) / 104
        xs = [a0 + (b0 - a0) * i / 400 for i in range(1, 400)]
        Vs = [he_V(x, 1e12, a0, b0) for x in xs]
        o.append(L((X(a0), 61), (X(a0), 3), "cf-ink") + L((X(b0), 61), (X(b0), 3), "cf-ink"))
        o.append(PL([(X(x), Y(v)) for x, v in zip(xs, Vs) if v <= 130], "cf-key"))
        for n, e in enumerate(he_levels(1e12, a0, b0)[:4]):
            inside = [x for x, v in zip(xs, Vs) if v < e]
            x1, x2 = X(inside[0]) + 3, X(inside[-1]) - 3
            if n % 2:                                              # odd level: two-fold once the barrier is in
                o.append(L((x1, Y(e) - 1.5), (x2, Y(e) - 1.5), "cf-lev") + L((x1, Y(e) + 1.5), (x2, Y(e) + 1.5), "cf-lev"))
                if n == 3:
                    o.append(f'<rect class="cf-gold" x="{n1(x1 - 3)}" y="{n1(Y(e) - 5)}" width="{n1(x2 - x1 + 6)}" height="10" rx="5"/>')
            else:
                o.append(L((x1, Y(e)), (x2, Y(e)), "cf-lev"))
    elif key == "bsc":
        top = [(18 + 22 * k, 19) for k in range(5)]; bot = [(29 + 22 * k, 47) for k in range(5)]
        zig = [p for k in range(5) for p in (top[k], bot[k])]
        o.append(PL(top, "cf-gold-l") + PL(bot, "cf-gold-l"))      # legs: J2
        o.append(PL(zig, "cf-key"))                                # zig-zag: J1
        for p in top + bot:
            o.append(C(p, 2.6, "cf-dot"))
    elif key == "cosmo":
        st = cx_setup(-1.5, 0)
        pts = [(8 + 104 * (2.7 * i / 90) / 2.7, 54 - 46 * cx_rho(2.7 * i / 90, -1.5, 0, 1.0, st)) for i in range(91)]
        o.append(L((6, 54), (114, 54), "cf-ink") + PL(pts, "cf-key"))
        pk = min(pts, key=lambda p: p[1])
        o.append(L((pk[0], 54), pk, "cf-gold-l") + C(pk, 2.6, "cf-dot"))
    elif key == "muon":
        o.append('<rect class="cf-ink" x="12" y="18" width="34" height="34"/>')
        o.append(PL([(46, 18), (62, 28), (62, 42), (46, 52)], "cf-ink"))
        o.append('<rect class="cf-ink" x="62" y="28" width="26" height="14" rx="3"/>')
        o.append(L((8, 6), (40, 50), "cf-trk") + C((27.6, 33), 2.4, "cf-dot"))
        o.append(PL([(90, 35), (96, 35), (98, 36), (100, 56), (102, 40), (105, 34.5), (116, 35)], "cf-key"))
    elif key == "local":
        o.append('<rect class="cf-key-l" x="4" y="8" width="84" height="48" rx="7"/>')
        for x in (12, 38, 64):
            o.append(f'<rect class="cf-core" x="{x}" y="20" width="16" height="11" rx="1.5"/>')
        o.append(L((28, 25.5), (38, 25.5), "cf-key") + L((54, 25.5), (64, 25.5), "cf-key"))
        o.append(L((20, 42.4), (20, 31.6), "cf-gold-l") + C((20, 45), 2.6, "cf-dot"))
        o.append(PL([(72, 31.6), (72, 45), (109, 45)], "cf-gold") + C((112, 45), 3, "cf-dot"))
    elif key == "theory":
        # the double well of Fig. 3 (c) with the tunnelling path between its minima
        pts = [(60 + 34 * t, 48 - 30 * (t * t - 1) ** 2) for t in [-1.42 + 2.84 * i / 48 for i in range(49)]]
        o.append(PL(pts, "cf-ink"))
        o.append(L((28, 41), (92, 41), "cf-gold-l"))
        o.append(C((26, 45.5), 2.6, "cf-dot") + C((94, 45.5), 2.6, "cf-dot"))
        o.append(L((14, 56), (106, 56), "cf-key"))
    elif key == "computation":
        # the Hilbert-space bars of Fig. 4 (a), log scale, and the gate
        for j, (w, cls) in enumerate(((92, "cf-ink"), (36, "cf-ink"), (24, "cf-key"), (40, "cf-gold-l"))):
            y = 14 + 11 * j + (3 if j == 3 else 0)
            o.append(f'<rect class="cf-core" x="14" y="{y - 3}" width="{w}" height="6" rx="1.5"/>' if j < 3 else L((14, y), (14 + w, y), cls))
        o.append(L((100, 8), (100, 56), "cf-key"))
        o.append(C((100, 30), 2.6, "cf-dot"))
    elif key == "ai":
        # the two chains of Fig. 5 (b): one stays in its well, the learned proposal hops
        rw, ind = ai_chain("rw", 48), ai_chain("ind", 48)
        o.append(PL([(12 + 96 * i / 47, 18 - 7 * v) for i, v in enumerate(rw)], "cf-ink"))
        o.append(PL([(12 + 96 * i / 47, 44 - 7 * v) for i, v in enumerate(ind)], "cf-gold-l"))
    elif key == "industry":
        # the repetition-code curves of Fig. 6 (b), meeting at p = 1/2
        for d, cls in ((1, "cf-ink"), (3, "cf-key"), (7, "cf-gold-l")):
            pts = []
            for i in range(25):
                lp = -3 + (3 - math.log10(2)) * i / 24; p = 10 ** lp
                pts.append((12 + 96 * (lp + 3) / (3 - math.log10(2)), 8 + 48 * (-math.log10(in_pl(d, p))) / 11))
            o.append(PL(pts, cls))
        o.append(C((108, 8 + 48 * math.log10(2) / 11), 2.6, "cf-dot"))
    return f'<svg viewBox="0 0 120 64" aria-hidden="true" focusable="false">{"".join(o)}</svg>'

CARD_FIG = {"theory": 3, "computation": 4, "ai": 5, "industry": 6, "msc": 7, "local": 8, "heat": 9, "bsc": 10, "cosmo": 11, "muon": 12}
def card_fig(key):
    return (f'<span class="card-fig" aria-hidden="true">{thumb(key)}'
            f'<span class="card-fig-n">Fig.&#8201;{CARD_FIG[key]}</span></span>')

def splice_cards(site_dir):
    """put the thumbnail of each plate on its card (idempotent)"""
    import re
    p = os.path.join(site_dir, "index.html")
    h = open(p, encoding="utf-8").read()
    h = re.sub(r'<span class="card-fig" aria-hidden="true">.*?</span></span>', "", h, flags=re.S)
    for key in ("theory", "computation", "ai", "industry"):
        h, n = re.subn(r'(<button class="profile-card-link" type="button" id="pc-%s".*?</button>)' % key,
                       lambda m: m.group(1) + card_fig(key), h, count=1, flags=re.S)
        assert n == 1, key
    for key in ("msc", "local", "heat", "bsc", "cosmo", "muon"):
        h, n = re.subn(r'(data-project="%s".*?<span class="project-open">.*?</span></span>)' % key,
                       lambda m: m.group(1) + card_fig(key), h, count=1, flags=re.S)
        assert n == 1, key
    open(p, "w", encoding="utf-8").write(h)
