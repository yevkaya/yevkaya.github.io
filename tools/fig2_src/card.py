"""Fig. 2 compact card: the holographic dictionary in one picture.

The conformal boundary (where N = 4 SU(N) SYM lives) is the top plane; the AdS5 bulk lies below it, with the radial
coordinate z pointing down (UV at the boundary, IR deep inside); at finite temperature the bulk ends on a planar horizon.
Four entries of the dictionary are drawn at once, each anchored on the boundary:
  Wilson loop C          <->  string worldsheet: the hemisphere r^2 + z^2 = R^2 (exact minimal surface in AdS)
  local operator O_D(x)  <->  bulk field: level sets of the bulk-to-boundary propagator, spheres tangent at x (exact)
  region A (a strip)     <->  Ryu-Takayanagi minimal surface gamma_A (exact profile of the AdS5 strip)
  temperature T          <->  black-brane horizon at z_h = 1/(pi T)
The objects sit far above the horizon, where the geometry is pure AdS5 to high accuracy (corrections ~ (z/z_h)^4)."""
import math
def f(v, n=2):
    """short number for SVG coordinates"""
    s = ("%." + str(n) + "f") % v
    s = s.rstrip("0").rstrip(".") if "." in s else s
    return "0" if s in ("-0", "") else s

VW, VH = 680, 262
YB = 82.0                                   # front edge of the boundary plane
DV = 128.0                                  # depth of the plane (v direction)
KX, KY = 0.38, 0.32                         # oblique projection of v
WH = 158.0                                  # horizon depth (px)
U0, U1 = 26.0, 600.0                        # extent of the slab along u
GOLD, TEAL, EMBER = '#e6a926', '#8ff0ea', '#d8684e'


def P(u, v, w):
    return (u + KX * v, YB - KY * v + w)


def pd(pts, close=False):
    return 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in pts) + ('Z' if close else '')


def defs(p):
    return f'''<defs>
<linearGradient id="{p}-front" x1="0" y1="{f(YB)}" x2="0" y2="{f(YB + WH)}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#90c4ec" stop-opacity=".09"/><stop offset=".5" stop-color="#90c4ec" stop-opacity=".03"/><stop offset="1" stop-color="{EMBER}" stop-opacity=".06"/></linearGradient>
<linearGradient id="{p}-side" x1="{f(U1)}" y1="0" x2="{f(U1 + KX * DV)}" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#90c4ec" stop-opacity=".05"/><stop offset="1" stop-color="#90c4ec" stop-opacity=".015"/></linearGradient>
<linearGradient id="{p}-plane" x1="0" y1="{f(YB - KY * DV)}" x2="0" y2="{f(YB)}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#b3d6f2" stop-opacity=".03"/><stop offset="1" stop-color="#b3d6f2" stop-opacity=".15"/></linearGradient>
<linearGradient id="{p}-hor" x1="0" y1="{f(YB + WH - KY * DV)}" x2="0" y2="{f(YB + WH)}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{EMBER}" stop-opacity=".1"/><stop offset="1" stop-color="{EMBER}" stop-opacity=".34"/></linearGradient>
<linearGradient id="{p}-heat" x1="0" y1="{f(YB + WH - 70)}" x2="0" y2="{f(YB + WH)}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{EMBER}" stop-opacity="0"/><stop offset="1" stop-color="{EMBER}" stop-opacity=".16"/></linearGradient>
<linearGradient id="{p}-ws" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="#cce7ff" stop-opacity=".05"/><stop offset=".55" stop-color="#95c3e7" stop-opacity=".16"/><stop offset="1" stop-color="#5990b7" stop-opacity=".07"/></linearGradient>
<linearGradient id="{p}-rt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity=".05"/><stop offset="1" stop-color="{GOLD}" stop-opacity=".2"/></linearGradient>
<radialGradient id="{p}-oh"><stop offset="0" stop-color="{TEAL}" stop-opacity=".75"/><stop offset=".4" stop-color="{TEAL}" stop-opacity=".2"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>
<radialGradient id="{p}-spot"><stop offset="0" stop-color="#90c4ec" stop-opacity=".22"/><stop offset="1" stop-color="#90c4ec" stop-opacity="0"/></radialGradient>
</defs>'''


def slab(p):
    fl, fr = P(U0, 0, 0), P(U1, 0, 0)
    bl, br = P(U0, DV, 0), P(U1, DV, 0)
    flb, frb, brb, blb = P(U0, 0, WH), P(U1, 0, WH), P(U1, DV, WH), P(U0, DV, WH)
    out = [f'<path d="{pd([fl, fr, frb, flb], True)}" fill="url(#{p}-front)"/>',
           f'<path d="{pd([fr, br, brb, frb], True)}" fill="url(#{p}-side)"/>']
    # binary tiling of the front face: rows halve towards the boundary, tiles have equal proper size
    for k in range(1, 7):
        w1, w0 = WH * 2.0 ** -k, WH * 2.0 ** -(k - 1)
        opv = [0, .05, .07, .08, .085, .085, .08][k]
        out.append(f'<path class="f2-tl" d="M{f(fl[0])} {f(YB + w1)}H{f(fr[0])}" style="stroke-opacity:{opv}"/>')
        dx = 1.0 * w0
        n = int((U1 - U0) / dx) + 1
        d = ''.join(f'M{f(U0 + i * dx)} {f(YB + w1)}V{f(YB + w0)}' for i in range(1, n) if U0 + i * dx < U1 - 1)
        out.append(f'<path class="f2-tl" d="{d}" style="stroke-opacity:{opv * (0.5 if k == 1 else 0.8)}"/>')
    # horizon: the floor of the slab, glowing
    out.append(f'<path d="M{f(flb[0])} {f(flb[1] - 70)}H{f(frb[0])}V{f(frb[1])}H{f(flb[0])}Z" fill="url(#{p}-heat)"/>')
    out.append(f'<path class="f2-hor" d="{pd([flb, frb, brb, blb], True)}" fill="url(#{p}-hor)"/>')
    out.append(f'<path class="f2-horl" d="M{f(flb[0])} {f(flb[1])}H{f(frb[0])}L{f(brb[0])} {f(brb[1])}"/>')
    # edges of the slab
    out.append(f'<path class="f2-edge" d="M{f(fr[0])} {f(fr[1])}V{f(frb[1])}M{f(br[0])} {f(br[1])}V{f(brb[1])}M{f(fl[0])} {f(fl[1])}V{f(flb[1])}"/>')
    # boundary plane with a light grid
    out.append(f'<path class="f2-pl" d="{pd([fl, fr, br, bl], True)}" fill="url(#{p}-plane)"/>')
    for i in range(1, 12):
        u = U0 + (U1 - U0) * i / 12
        a, b = P(u, 0, 0), P(u, DV, 0)
        out.append(f'<path class="f2-plg" d="M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}"/>')
    for j in (0.33, 0.66):
        a, b = P(U0, DV * j, 0), P(U1, DV * j, 0)
        out.append(f'<path class="f2-plg" d="M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}"/>')
    out.append(f'<path class="f2-bd" d="M{f(fl[0])} {f(fl[1])}H{f(fr[0])}L{f(br[0])} {f(br[1])}"/>')
    return ''.join(out)


def wilson(p, uc=128.0, vc=64.0, r=56.0):
    """circular loop of radius r on the boundary and its worldsheet, the hemisphere u^2 + v^2 + w^2 = r^2"""
    loop = [P(uc + r * math.cos(t), vc + r * math.sin(t), 0) for t in [2 * math.pi * i / 96 for i in range(97)]]
    # outline of the hemisphere in this projection: the vertical semicircle below the centre and the back rim of the loop
    sil = [P(uc + r * math.cos(math.pi * i / 96), vc, r * math.sin(math.pi * i / 96)) for i in range(97)]
    body = [P(uc + r * math.cos(math.pi * i / 96), vc + r * math.sin(math.pi * i / 96), 0) for i in range(97)]   # back rim
    mesh = []
    for k in (0.3, 0.55, 0.78, 0.93):                   # latitude circles at depth w = k r
        rho = r * math.sqrt(1 - k * k)
        pts = [P(uc + rho * math.cos(t), vc + rho * math.sin(t), k * r) for t in [2 * math.pi * i / 72 for i in range(73)]]
        front_pts = [q for q, t in zip(pts, [2 * math.pi * i / 72 for i in range(73)]) if math.sin(t) <= 0.05]
        back_pts = [q for q, t in zip(pts, [2 * math.pi * i / 72 for i in range(73)]) if math.sin(t) >= -0.05]
        mesh.append(f'<path class="f2-mesh f2-mesh-b" d="{pd(back_pts)}"/>')
        mesh.append(f'<path class="f2-mesh" d="{pd(front_pts)}"/>')
    for ph in [math.pi * i / 6 for i in range(6)]:     # meridians
        pts = [P(uc + r * math.cos(a) * math.cos(ph), vc + r * math.cos(a) * math.sin(ph), r * math.sin(a)) for a in [math.pi / 2 * i / 30 for i in range(31)]]
        pts2 = [P(uc - r * math.cos(a) * math.cos(ph), vc - r * math.cos(a) * math.sin(ph), r * math.sin(a)) for a in [math.pi / 2 * i / 30 for i in range(31)]]
        for q, s in ((pts, math.sin(ph)), (pts2, -math.sin(ph))):
            mesh.append(f'<path class="f2-mesh{" f2-mesh-b" if s > 0.05 else ""}" d="{pd(q)}"/>')
    shell = sil + body
    bottom = P(uc, vc, r)
    return (f'<g class="f2o f2o-w" data-k="w"><path d="{pd(shell, True)}" fill="url(#{p}-ws)"/>' + ''.join(mesh)
            + f'<path class="f2-sil" d="{pd(sil)}"/>'
            + f'<path class="f2-loopg" d="{pd(loop)}"/><path class="f2-loop" d="{pd(loop)}"/>'
            + f'<circle class="f2-zdot" cx="{f(bottom[0])}" cy="{f(bottom[1])}" r="2.2"/></g>')


def rt(p, uc=300.0, ell=62.0, v0=12.0, v1=116.0):
    """Ryu-Takayanagi surface of a strip of width ell, extruded along v (exact AdS5 profile)"""
    hw = math.sqrt(math.pi) * math.gamma(2 / 3) / math.gamma(1 / 6)      # = 0.4312 : l/2 = hw z*
    zs = ell / (2 * hw)
    prof = []
    for i in range(0, 61):
        s = math.sin(math.pi / 2 * i / 60)                                  # s = z / z*, dense near s = 1
        # x(s) = z* Int_s^1 t^3 dt / sqrt(1 - t^6); with t = 1 - y^2 the integrand becomes 2 t^3 / sqrt(1 + t + ... + t^5)
        n, acc, ymax = 200, 0.0, math.sqrt(max(1 - s, 0))
        for j in range(n):
            y = (j + 0.5) / n * ymax; t = 1 - y * y
            acc += 2 * t ** 3 / math.sqrt(1 + t + t * t + t ** 3 + t ** 4 + t ** 5) * ymax / n
        prof.append((zs * acc, zs * s))
    # normalise the half width to ell/2 exactly (the quadrature is accurate to ~1e-3)
    k = (ell / 2) / prof[0][0]
    prof = [(x * k, z) for x, z in prof]
    curve = lambda v: [P(uc - x, v, z) for x, z in prof] + [P(uc + x, v, z) for x, z in reversed(prof)]
    front, back = curve(v0), curve(v1)
    gen = ''.join(f'<path class="f2-rtg" d="{pd([P(uc + sgn * x, v0, z), P(uc + sgn * x, v1, z)])}"/>'
                  for x, z in (prof[0], prof[20], prof[38], prof[60]) for sgn in (-1, 1))
    band = [P(uc - ell / 2, v0, 0), P(uc + ell / 2, v0, 0), P(uc + ell / 2, v1, 0), P(uc - ell / 2, v1, 0)]
    hull = back + list(reversed(front))
    return (f'<g class="f2o f2o-r" data-k="r"><path class="f2-rtb" d="{pd(band, True)}"/>'
            f'<path d="{pd([front[0]] + back + [front[-1]] + list(reversed(front)), True)}" fill="url(#{p}-rt)"/>'
            f'<path class="f2-rt f2-rt-b" d="{pd(back)}"/>' + gen + f'<path class="f2-rt" d="{pd(front)}"/></g>'), zs


def field(p, uc=462.0, vc=64.0):
    """bulk-to-boundary propagator K ~ (z / (z^2 + r^2))^D: its level sets are spheres tangent to the boundary at x"""
    x0, y0 = P(uc, vc, 0)
    rings = ''.join(f'<circle class="f2-fr" cx="{f(x0)}" cy="{f(y0 + a)}" r="{f(a)}" style="stroke-opacity:{o}"/>'
                    for a, o in ((9, .95), (19, .8), (32, .6), (48, .42), (67, .26)))
    plane = ''.join(f'<ellipse class="f2-fe" cx="{f(x0)}" cy="{f(y0)}" rx="{f(a)}" ry="{f(a * 0.42)}" style="stroke-opacity:{o}"/>' for a, o in ((9, .7), (18, .4)))
    return (f'<g class="f2o f2o-f" data-k="f"><circle cx="{f(x0)}" cy="{f(y0 + 28)}" r="50" fill="url(#{p}-oh)" opacity=".38"/>'
            + rings + plane + f'<circle cx="{f(x0)}" cy="{f(y0)}" r="12" fill="url(#{p}-oh)"/>'
            f'<circle class="f2-op" cx="{f(x0)}" cy="{f(y0)}" r="3"/></g>')


def s5(x, y, r=13):
    out = [f'<circle class="f2-s5" cx="{f(x)}" cy="{f(y)}" r="{r}"/>']
    for k in (-0.55, 0, 0.55):
        out.append(f'<ellipse class="f2-s5m" cx="{f(x)}" cy="{f(y + k * r)}" rx="{f(r * math.sqrt(1 - k * k))}" ry="{f(r * 0.28 * math.sqrt(1 - k * k))}"/>')
    out.append(f'<ellipse class="f2-s5m" cx="{f(x)}" cy="{f(y)}" rx="{f(r * 0.42)}" ry="{f(r)}"/>')
    return ''.join(out)


def labels():
    fl = P(U0, 0, 0); bl = P(U0, DV, 0); frb = P(U1, 0, WH)
    L = []
    L.append(f'<text class="f2-k" x="{f(bl[0] + 6)}" y="{f(bl[1] - 8)}">BOUNDARY · <tspan class="f2-ki">N</tspan> = 4 SU(<tspan class="f2-ki">N</tspan>) SYM · 3+1D</text>')
    L.append(f'<text class="f2-k f2-k-dim" x="{f(fl[0] + 8)}" y="{f(YB + WH - 10)}">AdS<tspan class="f2-ks" dy="2">5</tspan><tspan dy="-2"> BULK · STRINGS AND GRAVITY</tspan></text>')
    L.append(f'<text class="f2-k f2-k-hor" x="{f(frb[0] - 8)}" y="{f(frb[1] - 10)}" text-anchor="end">HORIZON · <tspan class="f2-ki">T</tspan> = 1/π<tspan class="f2-ki">z</tspan><tspan class="f2-ks" dy="2">h</tspan></text>')
    return ''.join(L)


def axis():
    x = 12.0
    return (f'<path class="f2-ax" d="M{f(x)} {f(YB)}V{f(YB + WH - 4)}"/><path class="f2-axh" d="M{f(x - 3.5)} {f(YB + WH - 9)}L{f(x)} {f(YB + WH - 2)}L{f(x + 3.5)} {f(YB + WH - 9)}"/>'
            f'<text class="f2-axk" x="{f(x)}" y="{f(YB - 6)}" text-anchor="middle">UV</text>'
            f'<text class="f2-axz" x="{f(x + 7)}" y="{f(YB + WH * 0.5)}">z</text>'
            f'<text class="f2-axk" x="{f(x)}" y="{f(YB + WH + 12)}" text-anchor="middle">IR</text>')


def tags(zs_rt):
    """symbols next to each object (math lettering, like a textbook figure)"""
    W = P(128 - 56 * 0.8, 64 - 56 * 0.6, 0); S = P(128, 64, 56)
    A = P(300, 116, 0); G = P(300 + 31, 12, zs_rt * 0.62)
    O = P(462, 64, 0)
    T = []
    T.append(f'<text class="f2-t f2-t-w" x="{f(W[0] - 6)}" y="{f(W[1] - 6)}" text-anchor="end"><tspan font-style="italic">W</tspan>(<tspan font-style="italic">C</tspan>)</text>')
    T.append(f'<text class="f2-t f2-t-w" x="{f(S[0] + 10)}" y="{f(S[1] + 16)}"><tspan font-style="italic">Σ</tspan></text>')
    T.append(f'<text class="f2-t f2-t-r" x="{f(A[0] + 8)}" y="{f(A[1] - 4)}"><tspan font-style="italic">A</tspan></text>')
    T.append(f'<text class="f2-t f2-t-r" x="{f(G[0] + 9)}" y="{f(G[1] + 4)}"><tspan font-style="italic">γ</tspan><tspan class="f2-ts" dy="4" font-style="italic">A</tspan></text>')
    T.append(f'<text class="f2-t f2-t-f" x="{f(O[0] + 12)}" y="{f(O[1] - 7)}"><tspan font-style="italic">O</tspan><tspan class="f2-ts" dy="4">Δ</tspan><tspan dy="-4">(</tspan><tspan font-style="italic">x</tspan>)</text>')
    T.append(f'<text class="f2-t f2-t-f" x="{f(O[0] + 52)}" y="{f(O[1] + 78)}"><tspan font-style="italic">φ</tspan>(<tspan font-style="italic">z</tspan>, <tspan font-style="italic">x</tspan>)</text>')
    return ''.join(T)


def svg(p='f2k'):
    rt_svg, zs = rt(p)
    spots = ''.join(f'<ellipse class="f2c-spot" data-k="{k}" cx="{f(x)}" cy="{f(y)}" rx="{rx}" ry="{ry}" fill="url(#{p}-spot)"/>'
                    for k, x, y, rx, ry in (('w', 152, 104, 92, 72), ('r', 322, 112, 70, 80), ('f', 486, 112, 92, 84), ('t', 360, 230, 300, 30)))
    br = P(U1, DV, 0)
    return (f'<svg class="f2c-svg" viewBox="0 0 {VW} {VH}" aria-hidden="true" focusable="false">' + defs(p) + slab(p) + spots
            + field(p) + rt_svg + wilson(p) + labels() + tags(zs) + axis()
            + f'<g class="f2-s5g">{s5(br[0] + 4, br[1] - 18, 11)}<text class="f2-t f2-t-s5" x="{f(br[0] + 19)}" y="{f(br[1] - 13.5)}">× <tspan font-style="italic">S</tspan><tspan class="f2-ts" dy="-6">5</tspan></text></g>'
            + '</svg>')


DICT = [
    ('w', 'Wilson Loop', 'String Worldsheet', '⟨<i>W</i>(<i>C</i>)⟩ = e<sup>−<i>S</i><sub>NG</sub>[<i>Σ</i>]</sup>', 'Wilson loop and string worldsheet'),
    ('f', 'Local Operator', 'Bulk Field', '<i>m</i>²<i>R</i>² = <i>Δ</i>(<i>Δ</i> − 4)', 'local operator and bulk field'),
    ('r', 'Entanglement', 'Minimal Surface', '<i>S</i><sub><i>A</i></sub> = Area(<i>γ</i><sub><i>A</i></sub>) / 4<i>G</i><sub>N</sub>', 'entanglement entropy and minimal surface'),
    ('t', 'Temperature', 'Horizon', '<i>T</i> = 1 / π<i>z</i><sub>h</sub>', 'temperature and black-brane horizon'),
]


def board(entry):
    cells = ''.join(f'<button class="f2c-dc" type="button" data-k="{k}" data-ch="{entry[k]}" aria-label="{aria}: open the detailed view at this entry">'
                    f'<i class="f2c-sw f2c-sw-{k}"></i><span class="f2c-pair">{a}<span class="f2c-eq">⟷</span>{b}</span><span class="f2c-f">{fm}</span></button>'
                    for k, a, b, fm, aria in DICT)
    hits = ''.join(f'<button class="f2c-hit" type="button" data-k="{k}" data-ch="{entry[k]}" style="left:{l}%;top:{t}%;width:{w}%;height:{h}%" '
                   f'aria-label="{dict((d[0], d[4]) for d in DICT)[k]}: open the detailed view at this entry" tabindex="-1"></button>'
                   for k, l, t, w, h in (('w', 9, 16, 26, 46), ('r', 40, 18, 15, 52), ('f', 60, 16, 24, 54), ('t', 6, 78, 88, 15)))
    return ('<div class="f2c" role="group" aria-label="The holographic dictionary in one picture">'
            f'<div class="f2c-fig">{svg()}<div class="f2c-hits">{hits}</div></div>'
            f'<div class="f2c-dict">{cells}</div>'
            '<p class="f2c-par"><i>λ</i> = <i>g</i><sub>YM</sub>²<i>N</i> = <i>R</i>⁴/<i>α</i>′²&#8195;·&#8195;<i>G</i><sub>5</sub> = π<i>R</i>³ / 2<i>N</i>²&#8195;·&#8195;'
            'SO(2,4) × SO(6)</p></div>')


CAPTION = ('<p class="f1-note f1-caption f2c-note">One system, two descriptions: the gauge theory on the boundary is string theory in the bulk. '
           'Drawn in coordinates (<i>x</i>, <i>z</i>); every shape is an exact solution in AdS<sub>5</sub>.</p>')

if __name__ == '__main__':
    print(len(board({'w': 3, 'f': 2, 'r': 5, 't': 4})))
