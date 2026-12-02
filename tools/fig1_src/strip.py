"""Fig. 1 compact card: one honeycomb strip, four moments of the evolution side by side (static composite).

The strip is the C2 patch completed by the two hexagons that its dangling links already belong to (H1 left, H4 right),
in the drawing coordinates of the live figure, so that H2-H3 coincide with the live C2 patch.  Each hexagon is one
region of the card: 01 vacuum (glueball ring resonance on H1), 02 a static source placed by hand (Q on H2), 03 the
formed flux tube (a singlet chain arching over H3), 04 string breaking (a vacuum pair cuts the chain on H4: Q ... q-bar
and q Q-bar), plus a matter cluster that re-forms from the vacuum.  The drawn configuration obeys the rules of the live
figure everywhere: n_L + n_R = 2 on every link, the corridor sector of the sources, and exactly one singlet per singly
occupied site (the glueball ring is drawn as the equal-weight superposition of its two Kekule coverings).
"""
import math, re

DC, RS = 18.0, 3.3
C30 = math.sqrt(3) / 2
TRI = {"A": [(-C30, -0.5), (C30, -0.5), (0.0, 1.0)], "B": [(0.0, -1.0), (-C30, 0.5), (C30, 0.5)]}
XS = {k: 100 + 77.83 * (k - 1) for k in range(9)}
YT, YU, YL, YB = 26.0, 70.935, 160.805, 205.74
YC = (YT + YB) / 2

V = {}
for k in (1, 3, 5, 7):
    V[f"T{k}"] = (XS[k], YT); V[f"B{k}"] = (XS[k], YB)
for k in (0, 2, 4, 6, 8):
    V[f"U{k}"] = (XS[k], YU); V[f"L{k}"] = (XS[k], YL)
A_SITES = {v for v in V if v[0] in "UB"}
LINKS = {}                                      # name -> (A end, B end)
for k in (0, 2, 4, 6, 8):
    LINKS[f"U{k}-L{k}"] = (f"U{k}", f"L{k}")
for k in (1, 3, 5, 7):
    LINKS[f"U{k-1}-T{k}"] = (f"U{k-1}", f"T{k}"); LINKS[f"U{k+1}-T{k}"] = (f"U{k+1}", f"T{k}")
    LINKS[f"B{k}-L{k-1}"] = (f"B{k}", f"L{k-1}"); LINKS[f"B{k}-L{k+1}"] = (f"B{k}", f"L{k+1}")
HEX = {1: ["B1", "L2", "U2", "T1", "U0", "L0"], 2: ["B3", "L4", "U4", "T3", "U2", "L2"],
       3: ["B5", "L6", "U6", "T5", "U4", "L4"], 4: ["B7", "L8", "U8", "T7", "U6", "L6"]}
HEXC = {h: (XS[2 * h - 1], YC) for h in HEX}
BAND_X = [XS[0], XS[2], XS[4], XS[6], XS[8]]     # the four hexagon columns

def f(x): return f"{x:.2f}".rstrip("0").rstrip(".")
def lerp(p, q, t): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
def dist(p, q): return math.hypot(q[0] - p[0], q[1] - p[1])
def unit(p, q):
    dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy); return dx / L, dy / L
def seg(p, q): return f"M{f(p[0])} {f(p[1])} L{f(q[0])} {f(q[1])}"
def Pd(pts): return "M" + " L".join(f"{f(x)} {f(y)}" for x, y in pts)

P, SV = {}, {}
for v in V:
    P[f"m:{v}"], SV[f"m:{v}"] = V[v], v
for lid, (a, b) in LINKS.items():
    for v, w in ((a, b), (b, a)):
        ux, uy = unit(V[v], V[w]); P[f"r:{lid}:{v}"], SV[f"r:{lid}:{v}"] = (V[v][0] + ux * DC, V[v][1] + uy * DC), v
P["Q"], SV["Q"] = (V["B3"][0], V["B3"][1] + DC), "B3"                        # free bottom corner of B3
P["Qb"], SV["Qb"] = (V["L8"][0] + C30 * DC, V["L8"][1] + 0.5 * DC), "L8"     # free lower-right corner of L8
def r(lid, v): return f"r:{lid}:{v}"
def tri_pts(v):
    x, y = V[v]; return [(x + dx * DC, y + dy * DC) for dx, dy in TRI["A" if v in A_SITES else "B"]]

# ---------------- configuration ----------------
OCC = {}
for v in V:
    OCC[f"m:{v}"] = 0 if v in A_SITES else 2
for lid, (a, b) in LINKS.items():
    OCC[r(lid, a)], OCC[r(lid, b)] = 0, 2
STATE = {lid: "v" for lid in LINKS}            # v |0,2>, a |1,1>, r |2,0>, g glueball superposition
def setlink(lid, st):
    a, b = LINKS[lid]; STATE[lid] = st
    OCC[r(lid, a)], OCC[r(lid, b)] = {"v": (0, 2), "a": (1, 1), "r": (2, 0), "g": (0.5, 1.5)}[st]

# 01 glueball: the two Kekule coverings of H1 with equal weight
S1, S2 = ["B1-L2", "U2-T1", "U0-L0"], ["U2-L2", "U0-T1", "B1-L0"]
for lid in S1 + S2: setlink(lid, "g")
for v in HEX[1]: OCC[f"m:{v}"] = 1
# 02-04 corridor of the sources: Q (B3) ... Q-bar (L8); the vacuum pair has cut it on the sixth link
PATH = ["B3-L4", "U4-L4", "U4-T5", "U6-T5", "U6-L6", "B7-L6", "B7-L8"]
CUT = "B7-L6"
for lid in PATH: setlink(lid, "r" if lid == CUT else "a")
OCC["m:L6"], OCC["m:B7"] = 1, 1                 # q-bar on the B end, q on the A end of the cut link
# a matter cluster re-formed from the vacuum after the quench
MESON = "U8-T7"
setlink(MESON, "a"); OCC["m:U8"], OCC["m:T7"] = 1, 1

LOBES = []   # (p, q, colour layer, opacity)
for S in (S1, S2):
    for lid in S:
        for v in LINKS[lid]: LOBES.append((f"m:{v}", r(lid, v), "g", 0.5))
CHAIN = [("Q", r("B3-L4", "B3")), (r("B3-L4", "L4"), r("U4-L4", "L4")), (r("U4-L4", "U4"), r("U4-T5", "U4")),
         (r("U4-T5", "T5"), r("U6-T5", "T5")), (r("U6-T5", "U6"), r("U6-L6", "U6")), ("m:L6", r("U6-L6", "L6")),
         ("m:B7", r("B7-L8", "B7")), (r("B7-L8", "L8"), "Qb")]
for p, q in CHAIN: LOBES.append((p, q, "t", 1.0))
for v in LINKS[MESON]: LOBES.append((f"m:{v}", r(MESON, v), "t", 1.0))

def check():
    for lid, (a, b) in LINKS.items():
        assert abs(OCC[r(lid, a)] + OCC[r(lid, b)] - 2) < 1e-9, lid
    w = {}
    for p, q, c, o in LOBES:
        assert SV[p] == SV[q] and p != q, (p, q)
        for s in (p, q): w[s] = w.get(s, 0) + o
    single = {s for s, x in OCC.items() if abs(x - 1) < 1e-9} | {"Q", "Qb"}
    half = {s for s, x in OCC.items() if abs(x - 0.5) < 1e-9 or abs(x - 1.5) < 1e-9}
    for s in single: assert abs(w.get(s, 0) - 1) < 1e-9, (s, w.get(s))
    for s in half: assert abs(w.get(s, 0) - 0.5) < 1e-9, (s, w.get(s))
    for s in w: assert s in single or s in half, s
    # Gauss law: vacuum D, shifted by one unit at every end of a source-corridor link (A: -1, B: +1)
    D0 = {v: (0 if v in A_SITES else 2) - sum(0 if v == a else 2 for lid, (a, b) in LINKS.items() if v in (a, b)) for v in V}
    want = dict(D0)
    for lid in PATH:
        a, b = LINKS[lid]; want[a] -= 1; want[b] += 1
    for v in V:
        D = OCC[f"m:{v}"] - sum(OCC[r(lid, v)] for lid, (a, b) in LINKS.items() if v in (a, b))
        assert abs(D - want[v]) < 1e-9, (v, D, want[v])
check()

# ---------------- colour-singlet outlines (same field and contour as the live figure) ----------------
SIG, LEV, GRID = 9.0, 1.68, 2.0
GX0, GY0, GNX, GNY = -30.0, -30.0, 380, 160
SQPI2 = math.sqrt(math.pi) * SIG / 2
def lmid(lid): a, b = LINKS[lid]; return lerp(V[a], V[b], 0.5)
def skeleton():
    segs = []
    def full(lid):
        a, b = LINKS[lid]; m = lerp(V[a], V[b], 0.5)
        segs.append((V[a], m)); segs.append((V[b], m))
    for lid in PATH:
        if lid != CUT: full(lid)
    full(MESON)
    for key in ("Q", "Qb"):
        v = SV[key]; ux, uy = unit(V[v], P[key])
        segs.append(((P[key][0] + 4 * ux, P[key][1] + 4 * uy), V[v]))
    return [(a[0], a[1], b[0], b[1], 1.0) for a, b in segs]
def ol_loops(segs):
    R = 3 * SIG; F = {}
    for ax, ay, bx, by, w in segs:
        L = math.hypot(bx - ax, by - ay); ux, uy = (bx - ax) / L, (by - ay) / L
        for j in range(max(0, math.floor((min(ay, by) - R - GY0) / GRID)), min(GNY - 1, math.ceil((max(ay, by) + R - GY0) / GRID)) + 1):
            y = GY0 + j * GRID
            for i in range(max(0, math.floor((min(ax, bx) - R - GX0) / GRID)), min(GNX - 1, math.ceil((max(ax, bx) + R - GX0) / GRID)) + 1):
                x = GX0 + i * GRID; dx, dy = x - ax, y - ay
                t = dx * ux + dy * uy; d = dx * uy - dy * ux
                if d * d > R * R or t < -R or t > L + R: continue
                F[(i, j)] = F.get((i, j), 0.0) + w * math.exp(-d * d / SIG ** 2) * SQPI2 * (math.erf((L - t) / SIG) + math.erf(t / SIG))
    f_ = lambda i, j: F.get((i, j), 0.0)
    pts, nb = {}, {}
    def ept(e):
        if e not in pts:
            k, ij = e % 2, e // 2; i, j = ij % GNX, ij // GNX
            if k == 0:
                a, b = f_(i, j), f_(i + 1, j); pts[e] = (GX0 + (i + (LEV - a) / (b - a)) * GRID, GY0 + j * GRID)
            else:
                a, b = f_(i, j), f_(i, j + 1); pts[e] = (GX0 + i * GRID, GY0 + (j + (LEV - a) / (b - a)) * GRID)
        return e
    def lk(a, b):
        nb.setdefault(ept(a), []).append(ept(b)); nb.setdefault(b, []).append(a)
    cells = {(i + di, j + dj) for (i, j) in F for di in (-1, 0) for dj in (-1, 0)}
    for i, j in cells:
        v0, v1, v2, v3 = f_(i, j), f_(i + 1, j), f_(i + 1, j + 1), f_(i, j + 1)
        c = (v0 > LEV) | (v1 > LEV) << 1 | (v2 > LEV) << 2 | (v3 > LEV) << 3
        if c in (0, 15): continue
        e0, e1, e2, e3 = 2 * (j * GNX + i), 2 * (j * GNX + i + 1) + 1, 2 * ((j + 1) * GNX + i), 2 * (j * GNX + i) + 1
        inside_c = (v0 + v1 + v2 + v3) / 4 > LEV
        table = {1: [(e3, e0)], 2: [(e0, e1)], 3: [(e3, e1)], 4: [(e1, e2)], 6: [(e0, e2)], 7: [(e3, e2)], 8: [(e2, e3)],
                 9: [(e0, e2)], 11: [(e1, e2)], 12: [(e1, e3)], 13: [(e0, e1)], 14: [(e3, e0)],
                 5: [(e0, e1), (e2, e3)] if inside_c else [(e3, e0), (e1, e2)],
                 10: [(e3, e0), (e1, e2)] if inside_c else [(e0, e1), (e2, e3)]}
        for a, b in table[c]: lk(a, b)
    loops, seen = [], set()
    for e0_ in nb:
        if e0_ in seen: continue
        loop, prev, cur = [], None, e0_
        while cur not in seen:
            seen.add(cur); loop.append(pts[cur])
            n0 = nb[cur]; nxt = n0[0] if n0[0] != prev else n0[-1]
            prev, cur = cur, nxt
        loops.append(loop)
    return loops
def inside(pt, loop):
    x, y = pt; c = False
    for (x1, y1), (x2, y2) in zip(loop, loop[1:] + loop[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c
def ol_d(loops, step=2.2):
    out = []
    for lp in loops:
        area = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(lp, lp[1:] + lp[:1]))
        if area < 0: lp = lp[::-1]
        k0 = min(range(len(lp)), key=lambda k: 0.8 * lp[k][0] + 0.6 * lp[k][1]); lp = lp[k0:] + lp[:k0]
        pts = [lp[0]]
        for q_ in lp[1:]:
            if math.hypot(q_[0] - pts[-1][0], q_[1] - pts[-1][1]) >= step: pts.append(q_)
        n = len(pts)
        if n < 3: continue
        md = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        r1 = lambda x: f"{round(x * 10) / 10:g}"
        m0 = md(pts[-1], pts[0]); d = f"M{r1(m0[0])} {r1(m0[1])}"
        for k in range(n):
            q_ = md(pts[k], pts[(k + 1) % n]); d += f"Q{r1(pts[k][0])} {r1(pts[k][1])} {r1(q_[0])} {r1(q_[1])}"
        out.append(d + "Z")
    return "".join(out)
LOOPS = ol_loops(skeleton())
OBJ = [["Q", "m:B3", "m:L4", "m:U4", "m:T5", "m:U6", "m:L6"], ["m:B7", "m:L8", "Qb"], ["m:U8", "m:T7"]]
assert len(LOOPS) == len(OBJ), len(LOOPS)
for obj in OBJ:
    assert sum(all(inside(P[s], lp) for s in obj) for lp in LOOPS) == 1, obj
for lp in LOOPS:
    sites = {s for s in ["Q", "Qb"] + [f"m:{v}" for v in V] if inside(P[s], lp)}
    assert any(sites == set(o) for o in OBJ), sorted(sites)

# ---------------- svg ----------------
VB = (-6.0, -4.0, 679.0, 246.0)
def text(x, y, s, cls, anchor="middle", extra=""):
    return f'<text class="{cls}" x="{f(x)}" y="{f(y)}" text-anchor="{anchor}"{extra}>{s}</text>'
def sub(b, i): return f'{b}<tspan class="f1-sub" dy="2.6">{i}</tspan><tspan dy="-2.6"> </tspan>'
def fill_op(o): return o if o <= 1 else 1 - 0.45 * (o - 1)

# the tube glow follows the time of each region (P_conn: faint at insertion, full in the formed tube, gone after the cut)
GLOW = {"B3-L4": 0.34, "U4-L4": 0.78, "U4-T5": 1.0, "U6-T5": 1.0, "U6-L6": 0.86, "B7-L8": 0.3, MESON: 0.26}

def build(uid="k"):
    g = lambda n: f"f1{uid}-{n}"                  # ids of this copy (classes use f1c-)
    out = [f'<svg class="f1c-svg" viewBox="{" ".join(f(x) for x in VB)}" aria-hidden="true" focusable="false" preserveAspectRatio="xMidYMid meet">']
    x0, x1 = VB[0], VB[0] + VB[2]
    out.append('<defs>'
               f'<radialGradient id="{g("burst")}"><stop offset="0" stop-color="#f2fffd" stop-opacity=".95"/>'
               '<stop offset=".4" stop-color="#8ff0ea" stop-opacity=".35"/><stop offset="1" stop-color="#8ff0ea" stop-opacity="0"/></radialGradient>'
               f'<radialGradient id="{g("gold")}"><stop offset="0" stop-color="#f0b43a" stop-opacity=".13"/>'
               '<stop offset=".6" stop-color="#e69f00" stop-opacity=".045"/><stop offset="1" stop-color="#e69f00" stop-opacity="0"/></radialGradient>'
               f'<radialGradient id="{g("ivory")}"><stop offset="0" stop-color="#eef5fb" stop-opacity=".2"/>'
               '<stop offset=".5" stop-color="#b3d6f2" stop-opacity=".06"/><stop offset="1" stop-color="#b3d6f2" stop-opacity="0"/></radialGradient>'
               f'<radialGradient id="{g("flux")}"><stop offset="0" stop-color="#90c4ec" stop-opacity=".22"/>'
               '<stop offset=".55" stop-color="#5e9fd4" stop-opacity=".07"/><stop offset="1" stop-color="#5e9fd4" stop-opacity="0"/></radialGradient>'
               f'<radialGradient id="{g("spark")}"><stop offset="0" stop-color="#c9f4f1" stop-opacity=".2"/>'
               '<stop offset=".5" stop-color="#8ff0ea" stop-opacity=".05"/><stop offset="1" stop-color="#8ff0ea" stop-opacity="0"/></radialGradient>'
               f'<radialGradient id="{g("qglow")}"><stop offset="0" stop-color="#f6f9fc" stop-opacity=".34"/>'
               '<stop offset=".35" stop-color="#cfe4f5" stop-opacity=".12"/><stop offset="1" stop-color="#cfe4f5" stop-opacity="0"/></radialGradient>'
               f'<linearGradient id="{g("shaft")}" gradientUnits="userSpaceOnUse" x1="{f(XS[3] - 34)}" y1="0" x2="{f(XS[3] + 34)}" y2="0">'
               '<stop offset="0" stop-color="#d6e8f7" stop-opacity="0"/><stop offset=".5" stop-color="#d6e8f7" stop-opacity=".11"/>'
               '<stop offset="1" stop-color="#d6e8f7" stop-opacity="0"/></linearGradient>'
               f'<linearGradient id="{g("shaftv")}" gradientUnits="userSpaceOnUse" x1="0" y1="{f(VB[1])}" x2="0" y2="{f(P["Q"][1] + 6)}">'
               '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".55" stop-color="#fff" stop-opacity=".55"/>'
               '<stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>'
               f'<mask id="{g("shaftm")}" maskUnits="userSpaceOnUse" x="{f(XS[3] - 40)}" y="{f(VB[1])}" width="80" height="{f(P["Q"][1] + 10 - VB[1])}">'
               f'<rect x="{f(XS[3] - 40)}" y="{f(VB[1])}" width="80" height="{f(P["Q"][1] + 10 - VB[1])}" fill="url(#{g("shaftv")})"/></mask>'
               f'<linearGradient id="{g("fuse")}" gradientUnits="userSpaceOnUse" x1="{f(XS[3])}" y1="0" x2="{f(XS[4] + 30)}" y2="0">'
               '<stop offset="0" stop-color="#90c4ec" stop-opacity=".25"/><stop offset="1" stop-color="#90c4ec" stop-opacity="1"/></linearGradient>'
               '</defs>')
    # ambient light of each region
    out.append('<g class="f1c-amb">'
               f'<ellipse cx="{f(HEXC[1][0])}" cy="{f(YC)}" rx="118" ry="112" fill="url(#{g("gold")})"/>'
               f'<ellipse cx="{f(P["Q"][0])}" cy="{f(P["Q"][1] - 18)}" rx="96" ry="92" fill="url(#{g("ivory")})"/>'
               f'<ellipse cx="{f(HEXC[3][0])}" cy="{f(YU - 6)}" rx="132" ry="104" fill="url(#{g("flux")})"/>'
               f'<ellipse cx="{f(lmid(CUT)[0])}" cy="{f(lmid(CUT)[1])}" rx="92" ry="80" fill="url(#{g("spark")})"/>'
               f'<rect x="{f(XS[3] - 34)}" y="{f(VB[1])}" width="68" height="{f(P["Q"][1] + 4 - VB[1])}" fill="url(#{g("shaft")})" mask="url(#{g("shaftm")})"/>'
               '</g>')
    # glueball ring glow (H1)
    ring = [V[v] for v in HEX[1]]
    out.append('<g class="f1-rg">'
               f'<path class="f1-rg-g1" d="{Pd(ring + [ring[0]])} Z"/><path class="f1-rg-g2" d="{Pd(ring + [ring[0]])} Z"/></g>')
    # tube glow
    tg = ['<g class="f1c-tube">']
    for lid in PATH + [MESON]:
        if lid == CUT: continue
        a, b = LINKS[lid]; d = seg(P[r(lid, a)], P[r(lid, b)])
        st = f' style="stroke:url(#{g("fuse")})"' if lid == "B3-L4" else ""
        tg.append(f'<g class="f1-kg" style="opacity:{GLOW[lid]}"><path class="f1-kg1" d="{d}"/><path class="f1-kg2" d="{d}"/>'
                  f'<path class="f1c-kg0" d="{d}"{st}/></g>')
    tg.append('</g>')
    out.extend(tg)
    # lattice
    out.append('<g class="f1-tris">' + "".join(f'<path class="f1-tri" d="{Pd(tri_pts(v))} Z"/>' for v in V) + '</g>')
    out.append('<g class="f1-links">' + "".join(f'<path class="f1-lk" d="{seg(P[r(l, a)], P[r(l, b)])}"/>' for l, (a, b) in LINKS.items()) + '</g>')
    ak = ['<g class="f1-aks">']
    for lid, st in STATE.items():
        a, b = LINKS[lid]; d = seg(P[r(lid, a)], P[r(lid, b)])
        if st == "a": ak.append(f'<path class="f1-ak f1-ak-t" d="{d}"/>')
        if st == "g": ak.append(f'<path class="f1-ak f1-ak-g" d="{d}" style="opacity:.5"/>')
    ak.append('</g>')
    out.extend(ak)
    lb = ['<g class="f1-lobes">']
    for p, q, c, o in LOBES:
        d = f"M{P[p][0]:.2f} {P[p][1]:.2f}L{P[q][0]:.2f} {P[q][1]:.2f}"
        lb.append(f'<g class="f1-lb f1-lb-{c}" style="opacity:{o}"><path class="f1-lo" d="{d}"/><path class="f1-lm" d="{d}"/><path class="f1-lc" d="{d}"/></g>')
    lb.append('</g>')
    out.extend(lb)
    sites = ['<g class="f1-sites">']
    for s, o in OCC.items():
        x, y = P[s]
        sites.append(f'<g class="f1-st"><circle class="f1-sh" cx="{f(x)}" cy="{f(y)}" r="{f(RS + 2.3)}" style="opacity:{max(0, o - 1):.3f}"/>'
                     f'<circle class="f1-sr" cx="{f(x)}" cy="{f(y)}" r="{f(RS)}"/>'
                     f'<circle class="f1-sf" cx="{f(x)}" cy="{f(y)}" r="{f(RS - 0.25)}" style="opacity:{fill_op(o):.3f}"/></g>')
    sites.append('</g>')
    out.extend(sites)
    # the vacuum pair that cut the chain, and the one that re-formed a matter cluster
    m = lmid(CUT); mm = lmid(MESON)
    out.append(f'<circle class="f1-burst" cx="{f(m[0])}" cy="{f(m[1])}" r="21" style="opacity:.92;fill:url(#{g("burst")})"/>')
    out.append(f'<circle class="f1-burst" cx="{f(mm[0])}" cy="{f(mm[1])}" r="11" style="opacity:.34;fill:url(#{g("burst")})"/>')
    out.append(f'<circle class="f1-ghalo" cx="{f(m[0])}" cy="{f(m[1])}" r="10.5" style="opacity:.6"/>')
    # sources: Q placed by hand (insertion rings), Q-bar at the far end of the corridor
    qx, qy = P["Q"]
    out.append(f'<circle cx="{f(qx)}" cy="{f(qy)}" r="30" fill="url(#{g("qglow")})"/>'
               f'<circle class="f1-ins" cx="{f(qx)}" cy="{f(qy)}" r="13.5" style="opacity:.7"/>'
               f'<circle class="f1-ins" cx="{f(qx)}" cy="{f(qy)}" r="21.5" style="opacity:.34"/>'
               f'<circle class="f1-ins" cx="{f(qx)}" cy="{f(qy)}" r="30" style="opacity:.13"/>')
    for key, lab, (lx, ly), anc in (("Q", "Q", (-11.5, 5), "end"), ("Qb", "Q̄", (0, 23.5), "middle")):
        x, y = P[key]
        out.append(f'<g class="f1-srcg"><circle class="f1-src" cx="{f(x)}" cy="{f(y)}" r="7.6"/>'
                   f'<circle class="f1-srcs" cx="{f(x)}" cy="{f(y)}" r="{f(RS + 0.5)}"/>'
                   + text(x + lx, y + ly, lab, "f1-srcl", anc) + '</g>')
    # glueball marker and the outlines of the colour singlets
    c = HEXC[1]
    out.append(f'<g class="f1-gc"><circle class="f1-gc-g" cx="{f(c[0])}" cy="{f(c[1])}" r="60"/>'
               f'<circle class="f1-gc-c" cx="{f(c[0])}" cy="{f(c[1])}" r="60"/></g>')
    d = ol_d(LOOPS)
    out.append(f'<g class="f1-ol" style="opacity:.9"><path class="f1-ol-g" d="{d}"/><path class="f1-ol-p" d="{d}"/></g>')
    out.append('<g class="f1-hl">' + text(c[0], c[1] + 4.5, f'Tr {sub("U", "p")}', "f1-plaq-t") + '</g>')
    lab = ['<g class="f1-labels">']
    lab.append(text(V["L6"][0] + 9.5, V["L6"][1] - 4, "q̄", "f1-ch", "start"))
    lab.append(text(V["B7"][0] - 12.5, V["B7"][1] + 14, "q", "f1-ch", "end"))
    lab.append('</g>')
    out.extend(lab)
    # hover: everything but the chosen region recedes (feathered at the hexagon columns)
    vy0, vy1 = VB[1] - 10, VB[1] + VB[3] + 10
    dim = [f'<linearGradient id="{g("vfade")}" gradientUnits="userSpaceOnUse" x1="0" y1="{f(vy0)}" x2="0" y2="{f(vy1)}">'
           '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".14" stop-color="#fff" stop-opacity="1"/>'
           '<stop offset=".86" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
           f'<mask id="{g("vmask")}" maskUnits="userSpaceOnUse" x="{f(x0 - 40)}" y="{f(vy0)}" width="{f(x1 - x0 + 80)}" height="{f(vy1 - vy0)}">'
           f'<rect x="{f(x0 - 40)}" y="{f(vy0)}" width="{f(x1 - x0 + 80)}" height="{f(vy1 - vy0)}" fill="url(#{g("vfade")})"/></mask>',
           f'<g class="f1c-spots" mask="url(#{g("vmask")})">']
    W = 18.0
    for k in range(4):
        xa = x0 - 40 if k == 0 else BAND_X[k]; xb = x1 + 40 if k == 3 else BAND_X[k + 1]
        span = (x1 + 40) - (x0 - 40)
        o = lambda x: f"{(x - (x0 - 40)) / span:.4f}"
        stops = [(x0 - 40, 1), (xa - W, 1), (xa + W, 0), (xb - W, 0), (xb + W, 1), (x1 + 40, 1)]
        stops = [(x, a) for x, a in stops if x0 - 40 <= x <= x1 + 40]
        dim.append(f'<linearGradient id="{g(f"spot{k}")}" gradientUnits="userSpaceOnUse" x1="{f(x0 - 40)}" y1="0" x2="{f(x1 + 40)}" y2="0">'
                   + "".join(f'<stop offset="{o(x)}" stop-color="#08121b" stop-opacity="{a}"/>' for x, a in stops) + '</linearGradient>')
        dim.append(f'<rect class="f1c-spot" data-i="{k}" x="{f(x0 - 40)}" y="{f(VB[1] - 10)}" width="{f(span)}" height="{f(VB[3] + 20)}" fill="url(#{g(f"spot{k}")})"/>')
    dim.append('</g>')
    out.extend(dim)
    out.append('</svg>')
    return "".join(out)

BAR = lambda x: f'<span class="f1c-bar">{x}</span>'
HEXW = XS[2] - XS[0]
PANELS = [
    dict(u=0.03, dx=HEXW, n="01", t="Vacuum", chip="<i>κ</i> &gt; 0", gold=True, d="Glueball Ring Resonance",
         a="Vacuum: the glueball ring resonance"),
    dict(u=0.097, dx=-HEXW, n="02", t="Static Charges", chip="<i>q</i><sup>3</sup> = ±1", d="<i>Q</i> And " + BAR("<i>Q</i>") + " Placed By Hand",
         a="Static charges: the sources Q and anti-Q placed by hand"),
    dict(u=0.30, dx=0, n="03", t="Flux Tube", chip="<i>m</i>: 0.5 → 4", d="One Colour-Singlet Chain",
         a="Flux tube: one chain of colour singlets"),
    dict(u=0.508, dx=0, n="04", t="String Breaking", chip="<i>m</i>: 4 → 0.5", d="A Vacuum <i>q</i>&#8201;" + BAR("<i>q</i>") + " Pair Cuts It",
         a="String breaking: a quark-antiquark pair from the vacuum cuts the string"),
]
GO = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M4 2.6v6.8L9.6 6z"/></svg>'

def board():
    head = "".join(f'<span class="f1c-h" data-i="{k}"><span class="f1c-n">{p["n"]}</span><span class="f1c-t">{p["t"]}</span>'
                   f'<span class="f1c-go">{GO}</span></span>' for k, p in enumerate(PANELS))
    desc = "".join(f'<span class="f1c-d" data-i="{k}"><span class="f1c-chip{" is-gold" if p.get("gold") else ""}">{p["chip"]}</span>'
                   f'<span class="f1c-dt">{p["d"]}</span></span>' for k, p in enumerate(PANELS))
    hits = "".join(f'<button class="f1c-hit" type="button" data-i="{k}" data-u="{p["u"]}" data-dx="{f(p["dx"])}" '
                   f'aria-label="{p["n"]} {p["a"]}. Play the time evolution from this moment."></button>' for k, p in enumerate(PANELS))
    return ('<div class="f1c" role="group" aria-label="Four moments of the time evolution, one per region of a honeycomb strip">'
            f'<div class="f1c-head" aria-hidden="true">{head}<span class="f1c-tax"><i>t</i></span></div>'
            f'<div class="f1c-fig">{build()}</div>'
            f'<div class="f1c-desc" aria-hidden="true">{desc}</div>'
            f'<div class="f1c-hits">{hits}</div></div>')

if __name__ == "__main__":
    s = build(); print(len(s))
