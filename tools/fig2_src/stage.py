"""Fig. 2 detailed view: the live stage.  The same slab as the compact card (boundary plane on top, AdS5 bulk below,
radial coordinate z pointing down) in the same projection and viewBox, so that the card can fly into it.  Everything
that moves is an empty element with a data-s name; ui3.js fills it every frame.  Static here: the plane, the binary
tiling, the Wilson-loop hemisphere and its chords, labels."""
import math, random, re
def f(v, n=2):
    """short number for SVG coordinates"""
    s = ("%." + str(n) + "f") % v
    s = s.rstrip("0").rstrip(".") if "." in s else s
    return "0" if s in ("-0", "") else s

VW, VH = 680, 262
YB, DV, KX, KY = 82.0, 128.0, 0.38, 0.32
U0, U1, UC, VC = 26.0, 600.0, 313.0, 64.0
DPURE = 168.0                                  # drawn depth of the pure-AdS bulk (it fades out there)
GOLD, TEAL, EMBER, MINT = '#e6a926', '#8ff0ea', '#d8684e', '#90c4ec'
R4 = 72.0                                      # radius of the circular Wilson loop on the stage
Z1 = 56.0                                      # depth of the string in chapter 01 (its ruler: one AdS radius there)


def P(u, v, w): return (u + KX * v, YB - KY * v + w)
def pd(pts, close=False): return 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in pts) + ('Z' if close else '')


def defs():
    return f'''<defs>
<linearGradient id="f2s-front" x1="0" y1="{f(YB)}" x2="0" y2="{f(YB + DPURE)}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{MINT}" stop-opacity=".1"/><stop offset=".55" stop-color="{MINT}" stop-opacity=".035"/><stop offset="1" stop-color="{MINT}" stop-opacity="0"/></linearGradient>
<linearGradient id="f2s-frontT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{MINT}" stop-opacity=".09"/><stop offset=".55" stop-color="{MINT}" stop-opacity=".03"/><stop offset="1" stop-color="{EMBER}" stop-opacity=".09"/></linearGradient>
<linearGradient id="f2s-side" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{MINT}" stop-opacity=".05"/><stop offset="1" stop-color="{MINT}" stop-opacity=".012"/></linearGradient>
<linearGradient id="f2s-edge" x1="0" y1="{f(YB)}" x2="0" y2="{f(YB + DPURE)}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#e3f1fc" stop-opacity=".34"/><stop data-s="edge1" offset="1" stop-color="#e3f1fc" stop-opacity="0"/></linearGradient>
<linearGradient id="f2s-plane" x1="0" y1="{f(YB - KY * DV)}" x2="0" y2="{f(YB)}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#b3d6f2" stop-opacity=".03"/><stop offset="1" stop-color="#b3d6f2" stop-opacity=".16"/></linearGradient>
<linearGradient id="f2s-hor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{EMBER}" stop-opacity=".1"/><stop offset="1" stop-color="{EMBER}" stop-opacity=".36"/></linearGradient>
<linearGradient id="f2s-heat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{EMBER}" stop-opacity="0"/><stop offset="1" stop-color="{EMBER}" stop-opacity=".2"/></linearGradient>
<linearGradient id="f2s-ws" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="#cce7ff" stop-opacity=".06"/><stop offset=".55" stop-color="#95c3e7" stop-opacity=".18"/><stop offset="1" stop-color="#5990b7" stop-opacity=".08"/></linearGradient>
<linearGradient id="f2s-rt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity=".05"/><stop offset="1" stop-color="{GOLD}" stop-opacity=".24"/></linearGradient>
<radialGradient id="f2s-oh"><stop offset="0" stop-color="{TEAL}" stop-opacity=".75"/><stop offset=".4" stop-color="{TEAL}" stop-opacity=".2"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>
<radialGradient id="f2s-ball" cx=".38" cy=".34" r=".72"><stop offset="0" stop-color="#e3f1fc" stop-opacity=".5"/><stop offset=".5" stop-color="{MINT}" stop-opacity=".2"/><stop offset="1" stop-color="{MINT}" stop-opacity=".05"/></radialGradient>
<radialGradient id="f2s-pt"><stop offset="0" stop-color="#f4f8fc" stop-opacity=".9"/><stop offset=".35" stop-color="#cbd5df" stop-opacity=".28"/><stop offset="1" stop-color="#cbd5df" stop-opacity="0"/></radialGradient>
<clipPath id="f2s-cf"><path data-s="clipf"/></clipPath>
<clipPath id="f2s-ct"><rect data-s="clipt" x="{f(U0)}" y="{f(YB)}" width="{f(U1 - U0)}" height="{f(DPURE)}"/></clipPath>
</defs>'''


def tiling():
    """binary tiling of the front face (pure AdS5): rows halve towards the boundary, every tile has the same proper size"""
    out = []
    for k in range(-3, 3):
        w1, w0 = 36.0 * 2 ** k, 36.0 * 2 ** (k + 1)
        out.append(f'M{f(U0)} {f(YB + w1)}H{f(U1)}')
        n = int((U1 - U0) / w0) + 1
        out.append(''.join(f'M{f(U0 + i * w0)} {f(YB + w1)}V{f(YB + w0)}' for i in range(1, n) if U0 + i * w0 < U1 - 1))
    return f'<g clip-path="url(#f2s-ct)"><path class="f2s-tl" d="{"".join(out)}"/></g>'


def plane():
    fl, fr, br, bl = P(U0, 0, 0), P(U1, 0, 0), P(U1, DV, 0), P(U0, DV, 0)
    out = [f'<path class="f2s-pl" d="{pd([fl, fr, br, bl], True)}" fill="url(#f2s-plane)"/>',
           f'<path data-s="tint" class="f2s-tint" d="{pd([fl, fr, br, bl], True)}"/>']
    g = []
    for i in range(1, 12):
        u = U0 + (U1 - U0) * i / 12; a, b = P(u, 0, 0), P(u, DV, 0); g.append(f'M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}')
    for j in (0.33, 0.66):
        a, b = P(U0, DV * j, 0), P(U1, DV * j, 0); g.append(f'M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}')
    out.append(f'<path class="f2s-plg" d="{"".join(g)}"/>')
    out.append(f'<path class="f2s-bd" d="M{f(fl[0])} {f(fl[1])}H{f(fr[0])}L{f(br[0])} {f(br[1])}"/>')
    return ''.join(out)


def base():
    return ('<g class="f2s-base"><path data-s="front" fill="url(#f2s-front)"/><path data-s="frontT" fill="url(#f2s-frontT)" opacity="0"/>'
            '<path data-s="side" fill="url(#f2s-side)"/>' + tiling() +
            '<g data-s="hor" opacity="0"><path data-s="heat" fill="url(#f2s-heat)"/><path data-s="floor" class="f2s-hor" fill="url(#f2s-hor)"/>'
            '<path data-s="fgrid" class="f2s-fgrid"/><path data-s="floorl" class="f2s-horl"/></g>'
            '<path data-s="edges" class="f2s-edge"/>' + plane() + '</g>')


# ---- chapter layers ----------------------------------------------------------------------------------------------
def c1():
    a, b = P(430, VC, Z1), P(430 + Z1, VC, Z1)
    return ('<g class="f2s-ch" data-ch="0"><circle data-s="c1p" r="0" fill="url(#f2s-pt)"/><path data-s="c1g" class="f2s-strg"/><path data-s="c1s" class="f2s-str"/>'
            f'<path class="f2s-rul" d="M{f(a[0])} {f(a[1])}H{f(b[0])}M{f(a[0])} {f(a[1] - 4)}v8M{f(b[0])} {f(b[1] - 4)}v8"/>'
            f'<text class="f2s-t f2s-t-n" x="{f((a[0] + b[0]) / 2)}" y="{f(a[1] - 8)}" text-anchor="middle"><tspan font-style="italic">R</tspan></text>'
            f'<text data-s="c1l" class="f2s-t f2s-t-n" x="0" y="0"><tspan font-style="italic">ℓ</tspan><tspan class="f2s-ts" dy="3">s</tspan></text></g>')


def c2():
    return ('<g class="f2s-ch" data-ch="1"><path data-s="c2sh" class="f2s-sh"/><path data-s="c2d" class="f2s-drop"/>'
            '<ellipse data-s="c2b" class="f2s-ball" fill="url(#f2s-ball)"/><ellipse data-s="c2o" class="f2s-ballo"/>'
            '<text data-s="c2l" class="f2s-t f2s-t-m" x="0" y="0"><tspan font-style="italic">ρ</tspan> = 0.6 <tspan font-style="italic">R</tspan></text>'
            '<text data-s="c2e" class="f2s-t f2s-t-m" x="0" y="0">∝ <tspan font-style="italic">z</tspan></text></g>')


def c3():
    x0, y0 = P(UC, VC, 0)
    fills = ''.join(f'<circle data-s="c3f{i}" class="f2s-ff" cx="{f(x0)}"/>' for i in range(5))
    rings = ''.join(f'<circle data-s="c3r{i}" class="f2s-fr" cx="{f(x0)}"/>' for i in range(5))
    ells = ''.join(f'<ellipse data-s="c3e{i}" class="f2s-fe" cx="{f(x0)}" cy="{f(y0)}" transform="rotate(-6.47 {f(x0)} {f(y0)})"/>' for i in range(3))
    return (f'<g class="f2s-ch" data-ch="2"><g clip-path="url(#f2s-cf)">{fills}{rings}</g>{ells}'
            f'<circle cx="{f(x0)}" cy="{f(y0)}" r="13" fill="url(#f2s-oh)"/><circle class="f2s-op" cx="{f(x0)}" cy="{f(y0)}" r="3.2"/>'
            f'<text class="f2s-t f2s-t-f" x="{f(x0 + 14)}" y="{f(y0 - 8)}"><tspan font-style="italic">O</tspan><tspan class="f2s-ts" dy="4">Δ</tspan><tspan dy="-4">(</tspan><tspan font-style="italic">x</tspan>)</text>'
            f'<text data-s="c3l" class="f2s-t f2s-t-f" x="0" y="0"><tspan font-style="italic">φ</tspan>(<tspan font-style="italic">z</tspan>, <tspan font-style="italic">x</tspan>)</text></g>')


def chords(n=12, seed=7):
    """a fixed planar (non-crossing) chord diagram with n chords on the loop: the rainbow diagrams of the circular loop"""
    rnd = random.Random(seed)
    while True:                                  # a random Dyck word, accepted if its chords are well spread
        word, opn = [], 0
        for i in range(2 * n):
            left = 2 * n - i
            if opn == 0 or (opn < left and rnd.random() < 0.5 and opn + 1 <= left - opn - 1 + opn): word.append(1); opn += 1
            else: word.append(-1); opn -= 1
        if opn == 0 and sum(1 for w in word if w > 0) == n and max(sum(word[:j]) for j in range(1, 2 * n)) <= 4: break
    ang = [2 * math.pi * (i + 0.5 + 0.3 * (rnd.random() - 0.5)) / (2 * n) + 0.35 for i in range(2 * n)]
    stack, pairs = [], []
    for i, w in enumerate(word):
        if w > 0: stack.append(i)
        else: pairs.append((stack.pop(), i))
    pairs.sort(key=lambda p: -abs(math.sin((ang[p[1]] - ang[p[0]]) / 2)))       # long chords first
    return [(ang[a], ang[b]) for a, b in pairs]


def c4():
    r, uc, vc = R4, UC, VC
    loop = [P(uc + r * math.cos(t), vc + r * math.sin(t), 0) for t in [2 * math.pi * i / 120 for i in range(121)]]
    sil = [P(uc + r * math.cos(math.pi * i / 96), vc, r * math.sin(math.pi * i / 96)) for i in range(97)]
    body = [P(uc + r * math.cos(math.pi * i / 96), vc + r * math.sin(math.pi * i / 96), 0) for i in range(97)]
    mesh = []
    T72 = [2 * math.pi * i / 72 for i in range(73)]
    for k in (0.3, 0.55, 0.78, 0.93):
        rho = r * math.sqrt(1 - k * k)
        pts = [P(uc + rho * math.cos(t), vc + rho * math.sin(t), k * r) for t in T72]
        mesh.append(f'<path class="f2s-mesh f2s-mesh-b" d="{pd([q for q, t in zip(pts, T72) if math.sin(t) >= -0.05])}"/>')
        mesh.append(f'<path class="f2s-mesh" d="{pd([q for q, t in zip(pts, T72) if math.sin(t) <= 0.05])}"/>')
    for ph in [math.pi * i / 6 for i in range(6)]:
        A = [math.pi / 2 * i / 30 for i in range(31)]
        p1 = [P(uc + r * math.cos(a) * math.cos(ph), vc + r * math.cos(a) * math.sin(ph), r * math.sin(a)) for a in A]
        p2 = [P(uc - r * math.cos(a) * math.cos(ph), vc - r * math.cos(a) * math.sin(ph), r * math.sin(a)) for a in A]
        for q, s in ((p1, math.sin(ph)), (p2, -math.sin(ph))):
            mesh.append(f'<path class="f2s-mesh{" f2s-mesh-b" if s > 0.05 else ""}" d="{pd(q)}"/>')
    ch = ''.join(f'<path data-s="c4c{i}" class="f2s-chd" d="{pd([P(uc + r * math.cos(a), vc + r * math.sin(a), 0), P(uc + r * math.cos(b), vc + r * math.sin(b), 0)])}"/>'
                 for i, (a, b) in enumerate(chords()))
    bot = P(uc, vc, r); W = P(uc - r * 0.8, vc - r * 0.6, 0)
    return ('<g class="f2s-ch" data-ch="3">' + ch +
            f'<g data-s="c4h"><path d="{pd(sil + body, True)}" fill="url(#f2s-ws)"/>' + ''.join(mesh) +
            f'<path class="f2s-sil" d="{pd(sil)}"/><circle class="f2s-zdot" cx="{f(bot[0])}" cy="{f(bot[1])}" r="2.4"/>'
            f'<text class="f2s-t f2s-t-w" x="{f(bot[0] + 10)}" y="{f(bot[1] + 15)}"><tspan font-style="italic">Σ</tspan></text></g>'
            f'<path class="f2s-loopg" d="{pd(loop)}"/><path class="f2s-loop" d="{pd(loop)}"/>'
            f'<text class="f2s-t f2s-t-w" x="{f(W[0] - 8)}" y="{f(W[1] - 6)}" text-anchor="end"><tspan font-style="italic">W</tspan>(<tspan font-style="italic">C</tspan>)</text></g>')


def c5():
    return ('<g class="f2s-ch" data-ch="4"><text data-s="c5l" class="f2s-t f2s-t-h" x="0" y="0"><tspan font-style="italic">z</tspan><tspan class="f2s-ts" dy="3">h</tspan>'
            '<tspan dy="-3"> = 1/π</tspan><tspan font-style="italic">T</tspan></text><path data-s="c5d" class="f2s-dropT"/></g>')


def c6():
    return ('<g class="f2s-ch" data-ch="5"><path data-s="c6b" class="f2s-rtb"/><path data-s="c6f" fill="url(#f2s-rt)"/><path data-s="c6k" class="f2s-rt f2s-rt-b"/>'
            '<path data-s="c6g" class="f2s-rtg"/><path data-s="c6c" class="f2s-rt"/>'
            '<text data-s="c6a" class="f2s-t f2s-t-r" x="0" y="0"><tspan font-style="italic">A</tspan></text>'
            '<text data-s="c6l" class="f2s-t f2s-t-r" x="0" y="0"><tspan font-style="italic">γ</tspan><tspan class="f2s-ts" dy="4" font-style="italic">A</tspan></text></g>')


def s5(x, y, r=11):
    out = [f'<circle class="f2s-s5" cx="{f(x)}" cy="{f(y)}" r="{r}"/>']
    for k in (-0.55, 0, 0.55):
        out.append(f'<ellipse class="f2s-s5m" cx="{f(x)}" cy="{f(y + k * r)}" rx="{f(r * math.sqrt(1 - k * k))}" ry="{f(r * 0.28 * math.sqrt(1 - k * k))}"/>')
    out.append(f'<ellipse class="f2s-s5m" cx="{f(x)}" cy="{f(y)}" rx="{f(r * 0.42)}" ry="{f(r)}"/>')
    return ''.join(out)


def labels():
    bl, br = P(U0, DV, 0), P(U1, DV, 0)
    return (f'<text class="f2s-k" x="{f(bl[0] + 6)}" y="{f(bl[1] - 8)}">BOUNDARY · <tspan class="f2s-ki">N</tspan> = 4 SU(<tspan class="f2s-ki">N</tspan>) SYM · 3+1D</text>'
            '<text data-s="lbulk" class="f2s-k f2s-k-dim" x="0" y="0">AdS<tspan class="f2s-ks" dy="2">5</tspan><tspan dy="-2"> BULK · STRINGS AND GRAVITY</tspan></text>'
            '<text data-s="lhor" class="f2s-k f2s-k-hor" x="0" y="0" text-anchor="end">HORIZON · <tspan class="f2s-ki">T</tspan> = 1/π<tspan class="f2s-ki">z</tspan><tspan class="f2s-ks" dy="2">h</tspan></text>'
            f'<g class="f2s-s5g">{s5(br[0] + 4, br[1] - 18)}<text class="f2s-t f2s-t-s5" x="{f(br[0] + 19)}" y="{f(br[1] - 13.5)}">× <tspan font-style="italic">S</tspan><tspan class="f2s-ts" dy="-6">5</tspan></text></g>')


def axis():
    x = 12.0
    return (f'<g class="f2s-axg"><path data-s="ax" class="f2s-ax"/><path data-s="axh" class="f2s-axh"/>'
            f'<text class="f2s-axk" x="{f(x)}" y="{f(YB - 6)}" text-anchor="middle">UV</text>'
            f'<text data-s="axz" class="f2s-axz" x="{f(x + 7)}" y="0">z</text><text data-s="axir" class="f2s-axk" x="{f(x)}" y="0" text-anchor="middle">IR</text></g>')


def svg():
    return (f'<svg class="f2s-svg" viewBox="0 0 {VW} {VH}" role="img" aria-label="The bulk below the boundary plane, drawn for the entry of the dictionary that is shown">'
            + inert(defs() + base() + c1() + c2() + c3() + c4() + c5() + c6() + labels() + axis()) + '</svg>')


def inert(s):
    """Give the elements that ui.js fills an empty starting shape (a lone moveto, zero radii), so the static markup is
    valid SVG.  Nothing is drawn from these values, exactly as with the attributes absent; ui.js overwrites them."""
    s = re.sub(r'<path(?![^>]*\sd=)', '<path d="M0 0"', s)
    s = re.sub(r'<circle(?![^>]*\sr=)', '<circle r="0"', s)
    return re.sub(r'<ellipse(?![^>]*\srx=)', '<ellipse rx="0" ry="0"', s)


CONST = dict(YB=YB, DV=DV, KX=KX, KY=KY, U0=U0, U1=U1, UC=UC, VC=VC, DPURE=DPURE, R4=R4, Z1=Z1)

if __name__ == '__main__':
    s = svg(); print(len(s)); print(chords()[:3])
