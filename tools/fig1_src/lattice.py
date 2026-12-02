"""Fig. 1, detailed view: colour-singlet storyboard on the C2 patch with the sources at the two ends of the patch.

Geometry, numbering and notation as in the previous tools/fig1.py (thesis Sec. II.1; singlet notation of Halimeh et al., PRX Quantum 5,
030358 (2024)).  The classical sources sit on vertex 1 (lower left) and vertex 12 (upper right), so that the string runs
across the whole patch: corridor 1-7-2-8-5-11-6-12, links l1, l3, l2, l10, l8, l12, l11.  This corridor is a schematic
choice of the figure; the exact data shown next to it are those of the R = 4 sector of the thesis (sources on 1 and 3).
The conserved labels of the drawn corridor follow from the rule of thesis Sec. II.2.2 (reference configuration with empty
A vertices, doubly occupied B vertices, links (0, 2), corridor links (1, 1)); every resting frame is checked against them,
against n_L + n_R = 2 on every link and against "exactly one singlet per singly occupied site".

Storyboard: the two mechanisms are one elementary step run in both directions
  vacuum     ring A resonates between its two Kekule coverings (glueball cluster, kappa > 0); matter clusters on l4, l12
  insert     sources placed by hand.  Dressed chain, representative of the dominant class at m = 0.5 (one flux-free
             endpoint, P_1ff = 0.64):  [Q with one fermion on its vertex] . {l3} . {l10} . {l12, l11}-Q-bar
  ramp       pairs away from the corridor annihilate; then pair annihilation at the junctions l8, l2, l1 fuses the
             clusters one by one: the string grows from Q-bar towards Q and connects last (P_conn overtakes P_1ff)
  quench     pair creation on l2 and l8 cuts the chain into three colour-neutral pieces; a third pair on l1 leaves Q
             without flux (the dominant class after the quench); pairs away from the corridor return
  withdraw   the insertion run backwards; the glueball cluster resonates again
"""
import json, math, re, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RT = json.load(open(os.path.join(HERE, '..', 'rt_data.json')))         # exact real-time data of the thesis (R = 4)

W, H = 620, 322
RAW = {1: (186, 791), 7: (276.5, 738.75), 2: (367, 791), 8: (457.5, 738.75), 3: (548, 791), 9: (638.5, 738.75),
       4: (276.5, 634.25), 5: (457.5, 634.25), 6: (638.5, 634.25), 10: (367, 582), 11: (548, 582), 12: (729, 582)}
S, X0, Y0 = 0.86, 100.0, 26.0
V = {k: (X0 + (x - 186) * S, Y0 + (y - 582) * S) for k, (x, y) in RAW.items()}
A_SITES = {1, 2, 3, 4, 5, 6}
LINKS = {1: (1, 7), 3: (2, 7), 2: (2, 8), 5: (3, 8), 4: (3, 9), 7: (4, 7), 10: (5, 8), 13: (6, 9),
         6: (4, 10), 9: (5, 10), 8: (5, 11), 12: (6, 11), 11: (6, 12)}          # (A end = L, B end = R)
PATH = [1, 3, 2, 10, 8, 12, 11]          # corridor 1-7-2-8-5-11-6-12, from the lower-left to the upper-right end
SRC_V = (1, 12)
HEXV = {"A": [7, 2, 8, 5, 10, 4], "B": [8, 3, 9, 6, 11, 5]}
DC, RS = 18.0, 3.3                       # centre-to-corner distance of a vertex triangle, site radius
C30 = math.sqrt(3) / 2
TRI = {"A": [(-C30, -0.5), (C30, -0.5), (0.0, 1.0)], "B": [(0.0, -1.0), (-C30, 0.5), (C30, 0.5)]}
ST = {"v": (0, 2), "a": (1, 1), "r": (2, 0)}
LV = (44.0, -18.0, 584.0, 270.0)         # viewBox of the stage: the patch with both source labels

def f(x): return f"{x:.2f}".rstrip("0").rstrip(".")
def lerp(p, q, t): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
def dist(p, q): return math.hypot(q[0] - p[0], q[1] - p[1])
def unit(p, q):
    dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy); return dx / L, dy / L
def perp(p, q):
    ux, uy = unit(p, q); return -uy, ux
def corner(v, lid):
    a, b = LINKS[lid]; w = b if v == a else a
    ux, uy = unit(V[v], V[w]); return (V[v][0] + ux * DC, V[v][1] + uy * DC)
def tri_pts(v):
    x, y = V[v]; return [(x + dx * DC, y + dy * DC) for dx, dy in TRI["A" if v in A_SITES else "B"]]

P, SV = {}, {}                           # site positions and the vertex each site belongs to
for v in V:
    P[f"m{v}"], SV[f"m{v}"] = V[v], v
for lid, (a, b) in LINKS.items():
    P[f"r{lid}L"], SV[f"r{lid}L"] = corner(a, lid), a
    P[f"r{lid}R"], SV[f"r{lid}R"] = corner(b, lid), b
P["Q"], SV["Q"] = (V[1][0], V[1][1] + DC), 1          # free bottom corner of vertex 1
P["Qb"], SV["Qb"] = (V[12][0], V[12][1] - DC), 12     # free top corner of vertex 12
HEXC = {h: (sum(V[k][0] for k in hv) / 6, sum(V[k][1] for k in hv) / 6) for h, hv in HEXV.items()}
CORR = [1, 7, 2, 8, 5, 11, 6, 12]
PC = (sum(V[k][0] for k in CORR) / 8, sum(V[k][1] for k in CORR) / 8)      # centre of the corridor
PCALL = (sum(HEXC[h][0] for h in HEXC) / 2, sum(HEXC[h][1] for h in HEXC) / 2)

# ---------------- time axis ----------------
CYCLE = 40.0
RES_A = (0.0, 0.043, 0.086)              # ring A resonance: K1 -> K2 -> K1
INS = (0.094, 0.122)                     # sources placed by hand
PIN = (0.102, 0.132)                     # ... which pins ring A to K1
U_R0, U_R1 = 0.160, 0.500                # formation ramp, t in [0, 4]; before it the m = 0.5 ground state is held
U_Q0, U_Q1 = 0.528, 0.860                # breaking quench, t in [0, 2]; the m = 4 ground state is held in between
WD = (0.872, 0.902)                      # sources removed by hand
RET = (0.922, 0.962)                     # the glueball cluster re-forms on ring A
def uR(t): return U_R0 + (U_R1 - U_R0) * t / 4
def uQ(t): return U_Q0 + (U_Q1 - U_Q0) * t / 2
U_STATIC = uQ(1.30)
MU_STAR = 9 / 8
def mu_of(u):
    if u < U_R0: return 0.5
    if u <= U_R1: return 0.5 + 3.5 * ((u - U_R0) / (U_R1 - U_R0))
    return 4.0 if u < U_Q0 else 0.5
# The order of the moves follows the exact data: the string grows towards Q, which stays flux free until the last
# fusion (P_conn overtakes P_1ff at t = 2.66); after the quench the chain is cut while P_conn falls, and Q is left
# without flux where the one-flux-free-endpoint class has taken over.
EV = dict(O6=(uR(0.38), uR(0.78)), O4=(uR(0.60), uR(1.00)),
          J8=(uR(1.10), uR(1.56)), J2=(uR(1.66), uR(2.12)), J1=(uR(2.36), uR(2.84)),
          B2=(uQ(0.14), uQ(0.68)), B8=(uQ(0.14), uQ(0.68)), B1=(uQ(0.74), uQ(1.20)),
          C6=(uQ(1.34), uQ(1.66)), C4=(uQ(1.52), uQ(1.84)))
def mid(w): return (w[0] + w[1]) / 2

# ---------------- tracks ----------------
def ease(x): return 0.5 - 0.5 * math.cos(math.pi * x)
class Track:
    def __init__(self, tid, typ, v0, smooth=True):
        self.id, self.typ, self.smooth = tid, typ, smooth
        self.keys = [(0.0, tuple(v0))]; self.cur = tuple(v0)
    def to(self, u0, u1, v):
        v = tuple(v)
        if u0 > self.keys[-1][0] + 1e-9:
            self.keys.append((u0, self.cur))
        self.keys.append((u1, v)); self.cur = v
        return self
    def key(self, u, v):
        self.keys.append((u, tuple(v))); self.cur = tuple(v); return self
    def close(self):
        if self.keys[-1][0] < 1:
            self.keys.append((1.0, self.cur))
        assert all(abs(a - b) < 1e-6 for a, b in zip(self.keys[0][1], self.keys[-1][1])), self.id
        us = [k[0] for k in self.keys]
        assert us == sorted(us), (self.id, us)
        return self
    def sample(self, u):
        k = self.keys
        if u <= k[0][0]: return k[0][1]
        for a, b in zip(k, k[1:]):
            if u <= b[0]:
                span = b[0] - a[0]; s = (u - a[0]) / span if span > 0 else 1
                s = ease(s) if self.smooth else s
                return tuple(x + (y - x) * s for x, y in zip(a[1], b[1]))
        return k[-1][1]
    def data(self):
        d = {"id": self.id, "t": self.typ, "k": [[round(u, 5)] + [round(x, 4) for x in v] for u, v in self.keys]}
        if not self.smooth: d["e"] = 0
        if hasattr(self, "seg"): d["s"] = self.seg
        return d
tracks = []
def T(tid, typ, v0, smooth=True):
    t = Track(tid, typ, v0, smooth); tracks.append(t); return t

# --- site occupations: vacuum V0 = ring A in covering K1 (l3, l10, l6) + matter clusters on l4, l12
OCC0 = {}
for v in V:
    OCC0[f"m{v}"] = 0 if v in A_SITES else 2
for lid in LINKS:
    OCC0[f"r{lid}L"], OCC0[f"r{lid}R"] = 0, 2
for lid in (3, 10, 6, 4, 12):
    a, b = LINKS[lid]; OCC0[f"m{a}"] += 1; OCC0[f"m{b}"] -= 1; OCC0[f"r{lid}L"], OCC0[f"r{lid}R"] = 1, 1
OCC = {s: T(f"f1-s-{s}", "occ", (o,)) for s, o in OCC0.items()}
def occ(s, w, val): OCC[s].to(w[0], w[1], (val,))
def link(lid, w, st): occ(f"r{lid}L", w, ST[st][0]); occ(f"r{lid}R", w, ST[st][1])
LOBE = {}
def lobe(name, p, q, layers, init):
    d = {"ln": T(f"f1-lb-{name}", "ln", P[p] + P[q]), "layers": layers}
    for c in layers:
        d[c] = T(f"f1-lb-{name}-{c}", "op", (init.get(c, 0.0),))
    LOBE[name] = d
def lb_to(name, w, p, q): LOBE[name]["ln"].to(w[0], w[1], P[p] + P[q])
def lb_op(name, c, w, val): LOBE[name][c].to(w[0], w[1], (val,))

K1A, K2A = [3, 10, 6], [2, 9, 7]
K1A_L = {"2a": ("m2", "r3L"), "7a": ("m7", "r3R"), "5a": ("m5", "r10L"), "8a": ("m8", "r10R"), "4a": ("m4", "r6L"), "10a": ("m10", "r6R")}
K2A_L = {"2b": ("m2", "r2L"), "8b": ("m8", "r2R"), "5b": ("m5", "r9L"), "10b": ("m10", "r9R"), "4b": ("m4", "r7L"), "7b": ("m7", "r7R")}
MC_L = {"3a": ("m3", "r4L"), "9a": ("m9", "r4R"), "6a": ("m6", "r12L"), "11a": ("m11", "r12R")}
for n, (p, q) in K1A_L.items(): lobe(n, p, q, "tg", {"g": 1})
for n, (p, q) in K2A_L.items(): lobe(n, p, q, "g", {})
for n, (p, q) in MC_L.items(): lobe(n, p, q, "t", {"t": 1})
lobe("L1", "Q", "m1", "it", {}); lobe("L12", "Qb", "r11R", "t", {})

# --- active links (|1,1>) and their glow
T_LINKS = [1, 3, 2, 10, 8, 12, 11, 6, 4]
G_LINKS = [3, 2, 10, 9, 6, 7]
AK = {}
for lid in T_LINKS: AK[(lid, "t")] = T(f"f1-ak{lid}t", "op", (1.0 if lid in (4, 12) else 0.0,))
for lid in G_LINKS: AK[(lid, "g")] = T(f"f1-ak{lid}g", "op", (1.0 if lid in K1A else 0.0,))
def ak(lid, c, w, val): AK[(lid, c)].to(w[0], w[1], (val,))
KG = {lid: T(f"f1-kg{lid}", "op", (1.0 if lid in (4, 12) else 0.0,)) for lid in T_LINKS}
RG = {"A": T("f1-rgA", "op", (1,))}
HL = {"A": T("f1-hlA", "op", (1,))}

GLYPHS, HALOS, BURSTS = [], [], {}
def frac(w, a): return w[0] + (w[1] - w[0]) * a
def sub_w(w, a, b): return (frac(w, a), frac(w, b))
def lmid(lid): return lerp(P[f"r{lid}L"], P[f"r{lid}R"], 0.5)
def glyph(gid, kind, pa, pb, wt, wo):
    """glyph moving pa -> pb over wt (eased, constant-speed samples), visible over wo = (in0, in1, out0, out1)"""
    tr = T(gid, "tr", pa, smooth=False).key(wt[0], pa)
    for k in range(1, 15):
        s = ease(k / 14); tr.key(wt[0] + (wt[1] - wt[0]) * k / 14, lerp(pa, pb, s))
    tr.key(max(wt[1], wo[3]) + 0.0015, pa)
    T(gid, "op", (0,)).key(wo[0], (0,)).key(wo[1], (1,)).key(wo[2], (1,)).key(wo[3], (0,))
    GLYPHS.append((gid, kind))
def halo(name, lid, w, r0, r1):
    """converging ring on the link: a vacuum fluctuation about to materialise"""
    T(f"f1-gh-{name}", "burst", (r0, 0)).key(w[0], (r0, 0)).key(frac(w, 0.20), (r1, 0.85)).key(frac(w, 0.27), (r1 * 0.8, 0)) \
        .key(frac(w, 0.27) + 0.001, (r0, 0))
    HALOS.append((name, lid))
def burst(name, lid, u, kind):
    tr = BURSTS.setdefault(name, (lid, T(f"f1-bu-{name}", "burst", (3, 0))))[1]
    if kind == "create":
        tr.key(u - 0.002, (3, 0)).key(u + 0.008, (13, 0.85)).key(u + 0.03, (21, 0)).key(u + 0.031, (3, 0))
    else:
        tr.key(u - 0.003, (3, 0)).key(u + 0.007, (11, 0.7)).key(u + 0.028, (18, 0)).key(u + 0.029, (3, 0))
def pair_create(ev, lid, r0, r1):
    w = EV[ev]; a, b = LINKS[lid]; m = lmid(lid)
    halo(ev, lid, w, r0, r1); burst(ev, lid, frac(w, 0.24), "create")
    glyph(f"f1-gq-{ev}", "q", m, P[f"m{a}"], sub_w(w, 0.24, 0.80), (frac(w, 0.21), frac(w, 0.29), frac(w, 0.74), frac(w, 0.86)))
    glyph(f"f1-gqb-{ev}", "qb", m, P[f"m{b}"], sub_w(w, 0.24, 0.80), (frac(w, 0.21), frac(w, 0.29), frac(w, 0.74), frac(w, 0.86)))
def pair_annihilate(ev, lid):
    w = EV[ev]; a, b = LINKS[lid]; m = lmid(lid)
    glyph(f"f1-gq-{ev}", "q", P[f"m{a}"], m, sub_w(w, 0.06, 0.60), (w[0], frac(w, 0.10), frac(w, 0.55), frac(w, 0.64)))
    glyph(f"f1-gqb-{ev}", "qb", P[f"m{b}"], m, sub_w(w, 0.06, 0.60), (w[0], frac(w, 0.10), frac(w, 0.55), frac(w, 0.64)))
    burst(ev, lid, frac(w, 0.60), "annihilate")

# --- colour-singlet outlines (see tools/fig1.py): one contour per colour-singlet object
SIG, LEV, GRID = 9.0, 1.68, 2.0          # kernel width, contour level (half-width 13.5 on a straight skeleton), grid step
GX0, GY0 = -14.0, -14.0
GNX, GNY = int((W + 28) / GRID) + 2, int((H + 28) / GRID) + 2
SQPI2 = math.sqrt(math.pi) * SIG / 2
BS_LIST, BI, BW = [], {}, {}
def bseg(name, a, m, p, q, w):
    BI[name] = T(f"f1-bi-{name}", "bi", (p, q)); BW[name] = T(f"f1-bw-{name}", "bw", (w,))
    BI[name].seg = BW[name].seg = len(BS_LIST); BS_LIST.append((name, a, m))
GX0, GY0 = -14.0, -36.0
GNY = int((H + 50) / GRID) + 2
OL_LINKS = [1, 3, 2, 10, 8, 12, 11, 6, 4]
for lid in OL_LINKS:
    a, b = LINKS[lid]; mid_ = lerp(V[a], V[b], 0.5)
    for v in (a, b):
        bseg(f"{lid}.{v}", V[v], mid_, 0.0, 0.0 if lid in (1, 2, 8, 11) else 1.0, 1.0 if lid in (4, 12) else 0.0)
for key, v in (("Q", 1), ("Qb", 12)):                     # the stub reaches 4 units past the source, so its cap clears the ring
    ux, uy = unit(V[v], P[key])
    bseg(key, (P[key][0] + 4 * ux, P[key][1] + 4 * uy), V[v], 0.0, 1.0, 0.0)
def ol_iv(name, w, p, q): BI[name].to(w[0], w[1], (p, q))
def ol_w(name, w, val): BW[name].to(w[0], w[1], (val,))
def ol_set(name, u, p=None, q=None, wt=None):
    """instantaneous change, only while the half-segment is invisible (zero length or zero weight)"""
    if p is not None or q is not None:
        cp, cq = BI[name].cur
        BI[name].key(u, (cp, cq)).key(u, (cp if p is None else p, cq if q is None else q))
    if wt is not None:
        BW[name].key(u, BW[name].cur).key(u, (wt,))
def halves(lid): return [f"{lid}.{v}" for v in LINKS[lid]]
GC = {"A": T("f1-gcA", "burst", (60, 1))}
# a thin ring marks the link on which an elementary step takes place
EVM = []
def mark(ev, lid):
    w = EV[ev]
    T(f"f1-ev-{ev}", "burst", (19, 0)).key(w[0] - 0.004, (19, 0)).key(frac(w, 0.10), (14.5, 0.9)).key(frac(w, 0.86), (14.5, 0.9)).key(w[1] + 0.004, (19, 0))
    EVM.append((ev, lid))

# ======== storyboard ========
# vacuum: ring A resonates K1 <-> K2 (Tr U_p swaps the two Kekule coverings)
a0, am, a1 = RES_A
for n in K1A_L: lb_op(n, "g", (a0, am), 0); lb_op(n, "g", (am, a1), 1)
for n in K2A_L: lb_op(n, "g", (a0, am), 1); lb_op(n, "g", (am, a1), 0)
for lid in K1A: ak(lid, "g", (a0, am), 0); ak(lid, "g", (am, a1), 1); link(lid, (a0, am), "v"); link(lid, (am, a1), "a")
for lid in K2A: ak(lid, "g", (a0, am), 1); ak(lid, "g", (am, a1), 0); link(lid, (a0, am), "a"); link(lid, (am, a1), "v")

# sources placed by hand on vertices 1 and 12: the corridor labels.  Dressed chain:
#   Q + one fermion on its vertex (l1 reversed) . {l3} . (l2 reversed) . {l10} . (l8 reversed) . {l12, l11} - Q-bar
occ("m1", INS, 1); occ("m6", INS, 0)
for lid in (1, 2, 8): link(lid, INS, "r")
link(11, INS, "a"); ak(11, "t", INS, 1); KG[11].to(*INS, (1,))
lb_op("L1", "i", INS, 1); lb_op("L12", "t", INS, 1)
lb_to("6a", sub_w(INS, 0.15, 0.95), "r11L", "r12L")
for n in K1A_L: lb_op(n, "g", PIN, 0); lb_op(n, "t", PIN, 1)
for lid in K1A: ak(lid, "g", PIN, 0); ak(lid, "t", PIN, 1); KG[lid].to(*PIN, (1,))
RG["A"].to(*PIN, (0,)); HL["A"].to(*PIN, (0,))
for key in ("Q", "Qb"): ol_w(key, (frac(INS, 0.45), INS[1] + 0.006), 1)
for nm in halves(11): ol_set(nm, INS[0], wt=1.0); ol_iv(nm, sub_w(INS, 0.2, 1.0), 0.0, 1.0)
for lid in K1A:
    for nm in halves(lid): ol_w(nm, PIN, 1)
GC["A"].to(*PIN, (68, 0)).key(PIN[1] + 0.002, (72, 0))
for v in SRC_V:
    T(f"f1-src{v}", "op", (0,)).to(*INS, (1,)).to(*sub_w(WD, 0.0, 0.55), (0,))
    T(f"f1-ins{v}", "burst", (36, 0)).key(INS[0], (36, 0)).key(INS[1], (8.5, 0.9)).key(INS[1] + 0.02, (8.5, 0)) \
        .key(WD[0], (8.5, 0)).key(WD[0] + 0.004, (8.5, 0.9)).key(frac(WD, 0.6), (36, 0))
    T(f"f1-srch{v}", "op", (0,)).to(frac(INS, 0.45), INS[1], (1,)).to(*sub_w(WD, 0.0, 0.55), (0,))
    T(f"f1-insf{v}", "op", (0,)).key(INS[0], (0,)).key(frac(INS, 0.42), (1,)).key(INS[1] + 0.022, (0,))
    T(f"f1-insb{v}", "burst", (96, 0)).key(INS[0], (96, 0)).key(frac(INS, 0.22), (74, 0.5)).key(INS[1], (13.5, 0.8)).key(INS[1] + 0.018, (13.5, 0)) \
        .key(INS[1] + 0.019, (96, 0))
T("f1-iflash", "op", (0,)).key(INS[0], (0,)).key(mid(INS), (1,)).key(INS[1] + 0.012, (0,))
T("f1-wflash", "op", (0,)).key(WD[0], (0,)).key(frac(WD, 0.45), (1,)).key(WD[1] + 0.012, (0,))

# formation ramp: the pairs away from the corridor annihilate (q and q-bar meet on the link) ...
def annihilate(ev, lid, la, lb_):
    w = EV[ev]; a, b = LINKS[lid]
    occ(f"m{a}", sub_w(w, 0.04, 0.40), 0); occ(f"m{b}", sub_w(w, 0.04, 0.40), 2); link(lid, sub_w(w, 0.30, 0.70), "v")
    lb_op(la, "t", sub_w(w, 0.12, 0.50), 0); lb_op(lb_, "t", sub_w(w, 0.12, 0.50), 0)
    ak(lid, "t", sub_w(w, 0.36, 0.72), 0); KG[lid].to(*sub_w(w, 0.30, 0.70), (0,))
    pair_annihilate(ev, lid)
    for nm in halves(lid): ol_iv(nm, sub_w(w, 0.06, 0.60), 1.0, 1.0); ol_w(nm, sub_w(w, 0.44, 0.63), 0)
annihilate("O6", 6, "4a", "10a")
annihilate("O4", 4, "3a", "9a")
# ... then pair annihilation at the junctions fuses the clusters: the string grows from Q-bar towards Q
def join(ev, lid, sw):
    w = EV[ev]; a, b = LINKS[lid]
    occ(f"m{a}", sub_w(w, 0.04, 0.40), OCC[f"m{a}"].cur[0] - 1); occ(f"m{b}", sub_w(w, 0.04, 0.40), OCC[f"m{b}"].cur[0] + 1)
    link(lid, sub_w(w, 0.45, 0.90), "a")
    for name, ends in sw: lb_to(name, sub_w(w, 0.08, 0.52), *ends)
    ak(lid, "t", sub_w(w, 0.50, 0.94), 1); KG[lid].to(*sub_w(w, 0.50, 0.94), (1,))
    pair_annihilate(ev, lid)
    for nm in halves(lid): ol_set(nm, w[0], wt=1.0); ol_iv(nm, sub_w(w, 0.06, 0.60), 0.0, 1.0)
join("J8", 8, [("5a", ("r8L", "r10L")), ("11a", ("r8R", "r12R"))]); mark("J8", 8)
join("J2", 2, [("2a", ("r2L", "r3L")), ("8a", ("r2R", "r10R"))]); mark("J2", 2)
join("J1", 1, [("L1", ("Q", "r1L")), ("7a", ("r1R", "r3R"))]); mark("J1", 1)
lb_op("L1", "i", sub_w(EV["J1"], 0.08, 0.52), 0); lb_op("L1", "t", sub_w(EV["J1"], 0.08, 0.52), 1)
T("f1-ol", "op", (0.9,)).to(EV["J1"][1] - 0.006, EV["J1"][1] + 0.004, (1,)).to(EV["J1"][1] + 0.004, EV["J1"][1] + 0.03, (0.9,))

# breaking quench: pair creation on l2 and l8 cuts the chain into three pieces; a third pair on l1 leaves Q flux free
T("f1-qf", "burst", (20, 0)).key(U_Q0 - 0.001, (20, 0)).key(U_Q0 + 0.008, (70, 0.8)).key(U_Q0 + 0.04, (96, 0)).key(U_Q0 + 0.041, (20, 0))
T("f1-lflash", "op", (0,)).key(U_Q0 - 0.001, (0,)).key(U_Q0 + 0.005, (1,)).key(U_Q0 + 0.05, (0,))
def cut(ev, lid, sw, r0, r1, labels):
    w = EV[ev]; a, b = LINKS[lid]
    pair_create(ev, lid, r0, r1)
    ak(lid, "t", sub_w(w, 0.20, 0.42), 0); KG[lid].to(*sub_w(w, 0.20, 0.42), (0,))
    link(lid, sub_w(w, 0.30, 0.66), "r")
    occ(f"m{a}", sub_w(w, 0.55, 0.85), OCC[f"m{a}"].cur[0] + 1); occ(f"m{b}", sub_w(w, 0.55, 0.85), OCC[f"m{b}"].cur[0] - 1)
    for name, ends in sw: lb_to(name, sub_w(w, 0.50, 0.90), *ends)
    for cid in labels: LQ[cid] = T(cid, "op", (0,)).to(*sub_w(w, 0.78, 0.96), (1,)).to(*sub_w(WD, 0.0, 0.45), (0,))
    for nm in halves(lid): ol_iv(nm, sub_w(w, 0.24, 0.80), 0.0, 0.0)
LQ = {}
cut("B2", 2, [("2a", ("m2", "r3L")), ("8a", ("m8", "r10R"))], 26, 4.6, ["f1-lq2", "f1-lqb8"]); mark("B2", 2)
cut("B8", 8, [("5a", ("m5", "r10L")), ("11a", ("m11", "r12R"))], 26, 4.6, ["f1-lq5", "f1-lqb11"]); mark("B8", 8)
cut("B1", 1, [("L1", ("Q", "m1")), ("7a", ("m7", "r3R"))], 22, 4.4, ["f1-lqb7"]); mark("B1", 1)
lb_op("L1", "t", sub_w(EV["B1"], 0.50, 0.90), 0); lb_op("L1", "i", sub_w(EV["B1"], 0.50, 0.90), 1)
T("f1-capg", "op", (0,)).to(EV["J1"][1] + 0.002, EV["J1"][1] + 0.022, (1,)).to(U_Q0 - 0.002, U_Q0 + 0.014, (0,))
T("f1-capb", "op", (0,)).to(frac(EV["B2"], 0.62), frac(EV["B2"], 0.9), (1,)).to(*sub_w(WD, 0.0, 0.4), (0,))
PF = [("B2", 2), ("B8", 8), ("B1", 1)]
for ev, lid in PF:
    w = EV[ev]
    T(f"f1-pf-{ev}", "burst", (9, 0)).key(frac(w, 0.19), (9, 0)).key(frac(w, 0.27), (24, 0.95)).key(frac(w, 0.56), (40, 0)).key(frac(w, 0.56) + 0.001, (9, 0))
VQ = [("B2", "m2"), ("B2", "m8"), ("B8", "m5"), ("B8", "m11"), ("B1", "m1"), ("B1", "m7")]
for ev, site in VQ:
    w = EV[ev]
    T(f"f1-vq-{site}", "burst", (17, 0)).key(frac(w, 0.52), (17, 0)).key(frac(w, 0.9), (7.6, 1)).key(WD[0], (7.6, 1)).key(frac(WD, 0.4), (13, 0)).key(frac(WD, 0.4) + 0.001, (17, 0))
# pairs away from the corridor return
def create(ev, lid, la, lb_):
    w = EV[ev]; a, b = LINKS[lid]
    pair_create(ev, lid, 14, 3.6)
    link(lid, sub_w(w, 0.30, 0.66), "a")
    occ(f"m{a}", sub_w(w, 0.55, 0.85), 1); occ(f"m{b}", sub_w(w, 0.55, 0.85), 1)
    lb_op(la, "t", sub_w(w, 0.55, 0.90), 1); lb_op(lb_, "t", sub_w(w, 0.55, 0.90), 1)
    ak(lid, "t", sub_w(w, 0.30, 0.70), 1); KG[lid].to(*sub_w(w, 0.30, 0.70), (1,))
    for nm in halves(lid): ol_set(nm, w[0], wt=1.0); ol_iv(nm, sub_w(w, 0.24, 0.80), 0.0, 1.0)
create("C6", 6, "4a", "10a")
create("C4", 4, "3a", "9a")

# sources removed by hand: the insertion run backwards
lb_op("L1", "i", sub_w(WD, 0.0, 0.5), 0); lb_op("L12", "t", sub_w(WD, 0.0, 0.5), 0)
occ("m1", sub_w(WD, 0.15, 0.85), 0); occ("m6", sub_w(WD, 0.15, 0.85), 1)
for lid in (1, 2, 8, 11): link(lid, sub_w(WD, 0.15, 0.85), "v")
ak(11, "t", sub_w(WD, 0.10, 0.60), 0); KG[11].to(*sub_w(WD, 0.10, 0.60), (0,))
lb_to("6a", sub_w(WD, 0.25, 0.95), "m6", "r12L")
for key in ("Q", "Qb"): ol_w(key, sub_w(WD, 0.05, 0.50), 0)
for nm in halves(11): ol_iv(nm, sub_w(WD, 0.10, 0.70), 0.0, 0.0)
for lid in (1, 2, 8, 11):
    for nm in halves(lid): ol_set(nm, WD[1] + 0.003, wt=0.0)
# ... and the glueball cluster resonates again
for n in K1A_L: lb_op(n, "t", RET, 0); lb_op(n, "g", RET, 1)
for lid in K1A: ak(lid, "t", RET, 0); ak(lid, "g", RET, 1); KG[lid].to(*RET, (0,))
RG["A"].to(*RET, (1,)); HL["A"].to(*sub_w(RET, 0.45, 1.0), (1,))
for lid in K1A:
    for nm in halves(lid): ol_w(nm, RET, 0)
GC["A"].to(*RET, (60, 1))
T("f1-mfB", "op", (1,)).to(INS[0] - 0.004, INS[0] + 0.008, (0,)).to(*sub_w(RET, 0.55, 1.0), (1,))
for t in tracks:
    t.close()
TR = {t.id + ":" + t.typ: t for t in tracks}

# ======== exactness check of every discrete frame, against the sector labels of the thesis ========
# labels of the drawn corridor, by the rule of Sec. II.2.2: reference configuration with the corridor links in (1, 1)
D_SRC = {v: (0 if v in A_SITES else 2) - sum((1 if lid in PATH else (0 if v == a else 2)) for lid, (a, b) in LINKS.items() if v in (a, b)) for v in V}
assert sum(D_SRC.values()) == 12 - 2 * 13          # N = 12, as in the vacuum
D_VAC = dict(zip(range(1, 13), (0, 0, 0, 0, 0, 0, -4, -4, -2, -2, -2, 0)))               # thesis Eq. (II.9)
for v in V:                                                                         # ... which is the staggered reference
    assert D_VAC[v] == (0 if v in A_SITES else 2) - sum(0 if v == a else 2 for lid, (a, b) in LINKS.items() if v in (a, b))
def check(u, sector):
    n = {s: TR[f"f1-s-{s}:occ"].sample(u)[0] for s in OCC}
    for s, x in n.items():
        assert abs(x - round(x)) < 1e-6, (u, s, x)
    n = {s: int(round(x)) for s, x in n.items()}
    src = sector == "src"
    for lid in LINKS:
        assert n[f"r{lid}L"] + n[f"r{lid}R"] == 2, (u, lid)
    D = {v: n[f"m{v}"] - sum(n[f"r{lid}L"] if v == a else n[f"r{lid}R"] for lid, (a, b) in LINKS.items() if v in (a, b)) for v in V}
    want = D_SRC if src else D_VAC
    assert D == want, (u, sector, {v: (D[v], want[v]) for v in V if D[v] != want[v]})
    assert sum(n[f"m{v}"] for v in V) == 12, (u, "N")                                # N = 12 in both sectors
    single = {s for s, x in n.items() if x == 1} | ({"Q", "Qb"} if src else set())
    seen = []
    for name, d in LOBE.items():
        if sum(TR[f"f1-lb-{name}-{c}:op"].sample(u)[0] for c in d["layers"]) < 0.5:
            continue
        x1, y1, x2, y2 = d["ln"].sample(u)
        ends = [min(P, key=lambda s: dist(P[s], (x, y))) for x, y in ((x1, y1), (x2, y2))]
        assert all(dist(P[e], (x, y)) < 1e-3 for e, (x, y) in zip(ends, ((x1, y1), (x2, y2)))), (u, name)
        assert SV[ends[0]] == SV[ends[1]] and ends[0] != ends[1], (u, name, ends)
        seen += ends
    assert sorted(seen) == sorted(single), (u, sector, sorted(set(seen) ^ single))
    for lid in LINKS:
        act = sum(TR[f"f1-ak{lid}{c}:op"].sample(u)[0] for c in "tg" if f"f1-ak{lid}{c}:op" in TR)
        assert (act > 0.5) == (n[f"r{lid}L"] == 1), (u, lid, act)
    # source classes of the frame: connected, or flux-free endpoints
    act = {lid for lid in LINKS if n[f"r{lid}L"] == 1}
    ff = [not any(lid in act for lid, (a, b) in LINKS.items() if s in (a, b)) for s in SRC_V]
    comp = {1}
    while True:
        nxt = {w for lid in act for (a, b) in [LINKS[lid]] for v, w in ((a, b), (b, a)) if v in comp} - comp
        if not nxt: break
        comp |= nxt
    return "conn" if 12 in comp else ("2ff" if all(ff) else "1ff" if any(ff) else "0ff")
CHECKS = [(0.0, "vac"), (RES_A[1], "vac"), (INS[0] - 0.003, "vac"), (U_R0 - 0.004, "src"), (uR(1.05), "src"), (uR(1.61), "src"),
          (uR(2.24), "src"), (uR(2.95), "src"), (U_Q0 - 0.006, "src"), (uQ(0.71), "src"), (uQ(1.27), "src"),
          (uQ(1.96), "src"), (WD[1] + 0.006, "vac"), (0.9995, "vac")]
CLASSES = [check(u, sector) if sector == "src" else (check(u, sector) and None) for u, sector in CHECKS]
assert [c for c in CLASSES if c] == ["1ff", "1ff", "1ff", "1ff", "conn", "conn", "0ff", "1ff", "1ff"], CLASSES
# the class of the drawn frame, as a function of u (None: no sources); switches where the deciding link changes state
def _sw(ev, a, b): return frac(EV[ev], (a + b) / 2)
DRAWN = [[0.0, None], [mid(INS), "1ff"], [_sw("J1", 0.45, 0.90), "conn"], [frac(EV["B2"], 0.5), "0ff"], [frac(EV["B1"], 0.5), "1ff"], [frac(WD, 0.3), None]]
def cls_at(u):
    n = {s_: TR[f"f1-s-{s_}:occ"].sample(u)[0] for s_ in OCC}
    if any(abs(x - round(x)) > 1e-6 for x in n.values()): return "moving"
    act = {lid for lid in LINKS if round(n[f"r{lid}L"]) == 1}
    ff = [not any(lid in act for lid, (a_, b_) in LINKS.items() if s_ in (a_, b_)) for s_ in SRC_V]
    comp = {1}
    while True:
        nxt = {w_ for lid in act for (a_, b_) in [LINKS[lid]] for v_, w_ in ((a_, b_), (b_, a_)) if v_ in comp} - comp
        if not nxt: break
        comp |= nxt
    return "conn" if 12 in comp else ("2ff" if all(ff) else "1ff" if any(ff) else "0ff")
for (ua, ca), (ub, cb) in zip(DRAWN, DRAWN[1:] + [[1.0, None]]):
    if ca:
        got = {cls_at(ua + (ub - ua) * k / 200) for k in range(1, 200)} - {"moving"}
        assert got == {ca}, (ua, ub, ca, got)

# ======== colour-singlet outlines: field, contour (mirrors the runtime) and their own check ========
def ol_segments(u):
    segs = []
    for name, a, m in BS_LIST:
        p, q = TR[f"f1-bi-{name}:bi"].sample(u); w = TR[f"f1-bw-{name}:bw"].sample(u)[0]
        if w < 0.004 or q - p < 1e-4:
            continue
        segs.append((a[0] + (m[0] - a[0]) * p, a[1] + (m[1] - a[1]) * p, a[0] + (m[0] - a[0]) * q, a[1] + (m[1] - a[1]) * q, w))
    return segs
def ol_loops(u):
    segs = ol_segments(u)
    if not segs:
        return []
    R = 3 * SIG; F = {}
    for ax, ay, bx, by, w in segs:
        L = math.hypot(bx - ax, by - ay); ux, uy = (bx - ax) / L, (by - ay) / L
        for j in range(max(0, math.floor((min(ay, by) - R - GY0) / GRID)), min(GNY - 1, math.ceil((max(ay, by) + R - GY0) / GRID)) + 1):
            y = GY0 + j * GRID
            for i in range(max(0, math.floor((min(ax, bx) - R - GX0) / GRID)), min(GNX - 1, math.ceil((max(ax, bx) + R - GX0) / GRID)) + 1):
                x = GX0 + i * GRID; dx, dy = x - ax, y - ay
                t = dx * ux + dy * uy; d = dx * uy - dy * ux
                if d * d > R * R or t < -R or t > L + R:
                    continue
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
        if c in (0, 15):
            continue
        e0, e1, e2, e3 = 2 * (j * GNX + i), 2 * (j * GNX + i + 1) + 1, 2 * ((j + 1) * GNX + i), 2 * (j * GNX + i) + 1
        inside_c = (v0 + v1 + v2 + v3) / 4 > LEV
        table = {1: [(e3, e0)], 2: [(e0, e1)], 3: [(e3, e1)], 4: [(e1, e2)], 6: [(e0, e2)], 7: [(e3, e2)], 8: [(e2, e3)],
                 9: [(e0, e2)], 11: [(e1, e2)], 12: [(e1, e3)], 13: [(e0, e1)], 14: [(e3, e0)],
                 5: [(e0, e1), (e2, e3)] if inside_c else [(e3, e0), (e1, e2)],
                 10: [(e3, e0), (e1, e2)] if inside_c else [(e0, e1), (e2, e3)]}
        for a, b in table[c]:
            lk(a, b)
    loops, seen = [], set()
    for e0_ in nb:
        if e0_ in seen:
            continue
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
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            c = not c
    return c
TUBE = ("Q", "m1", "m7", "m2", "m8", "m5", "m11", "m6", "m12", "Qb")
QB3 = ("Qb", "m12", "m6", "m11")
OBJ = {
    "vac": [("m3", "m9"), ("m6", "m11")],
    "pin": [("Q", "m1"), ("m2", "m7"), ("m5", "m8"), QB3, ("m4", "m10"), ("m3", "m9")],
    "dressed": [("Q", "m1"), ("m2", "m7"), ("m5", "m8"), QB3],
    "j8": [("Q", "m1"), ("m2", "m7"), QB3 + ("m5", "m8")],
    "j2": [("Q", "m1"), QB3 + ("m5", "m8", "m2", "m7")],
    "tube": [TUBE],
    "b28": [("Q", "m1", "m7", "m2"), ("m8", "m5"), QB3],
    "wd": [("m2", "m7"), ("m5", "m8"), ("m4", "m10"), ("m3", "m9"), ("m6", "m11")],
}
OL_CHECKS = [(0.0, "vac"), (RES_A[1], "vac"), (INS[0] - 0.003, "vac"), (U_R0 - 0.004, "pin"), (uR(1.05), "dressed"), (uR(1.61), "j8"),
             (uR(2.24), "j2"), (uR(2.95), "tube"), (U_Q0 - 0.006, "tube"), (uQ(0.71), "b28"), (uQ(1.27), "dressed"),
             (uQ(1.96), "pin"), (WD[1] + 0.006, "wd"), (0.9995, "vac")]
for u, key in OL_CHECKS:
    loops = ol_loops(u); want = OBJ[key]
    assert len(loops) == len(want), (u, key, len(loops), len(want))
    for obj in want:
        hits = [k for k, lp in enumerate(loops) if all(inside(P[s], lp) for s in obj)]
        assert len(hits) == 1, (u, key, obj, hits)
    for lp in loops:                                     # no outline swallows a site of another object
        sites = {s for s in ("Q", "Qb", *[f"m{v}" for v in V]) if inside(P[s], lp)}
        assert any(sites == set(obj) for obj in want), (u, key, sorted(sites))

def data_at(u):
    if u < INS[1] or u > WD[0]:
        return None
    if u <= U_R1:
        d, t = RT["r"], max(0.0, 4 * (u - U_R0) / (U_R1 - U_R0))
    else:
        d, t = RT["q"], (0.0 if u < U_Q0 else min(2.0, 2 * (u - U_Q0) / (U_Q1 - U_Q0)))
    i = min(int(t / 0.025), len(d["t"]) - 2); w = (t - d["t"][i]) / 0.025
    return {k: d[k][i] * (1 - w) + d[k][i + 1] * w for k in ("conn", "f1", "f2", "f0", "tau")}

# ---------------- svg ----------------
svg = []
def text(x, y, s, cls, anchor="middle", extra=""):
    return f'<text class="{cls}" x="{f(x)}" y="{f(y)}" text-anchor="{anchor}"{extra}>{s}</text>'
def sub(b, i, cls="f1-sub"):
    return f'{b}<tspan class="{cls}" dy="2.6">{i}</tspan><tspan dy="-2.6"> </tspan>'
def sup(b, i, cls="f1-sub"):
    return f'{b}<tspan class="{cls}" dy="-4.4">{i}</tspan><tspan dy="4.4"> </tspan>'
def Pd(pts):
    return "M" + " L".join(f"{f(x)} {f(y)}" for x, y in pts)
def P1(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
def st(tid, typ):
    return TR[f"{tid}:{typ}"].sample(U_STATIC)
def op_style(tid):
    return f'style="opacity:{st(tid, "op")[0]:.3f}"'
def seg(p, q):
    return f"M{f(p[0])} {f(p[1])} L{f(q[0])} {f(q[1])}"
D0 = data_at(U_STATIC)
svg.append('<defs><radialGradient id="f1-srch-g"><stop offset="0" stop-color="#ffffff" stop-opacity=".5"/><stop offset=".32" stop-color="#cfe6f8" stop-opacity=".2"/>'
           '<stop offset="1" stop-color="#cfe6f8" stop-opacity="0"/></radialGradient>'
           '<radialGradient id="f1-insf-g"><stop offset="0" stop-color="#ffffff" stop-opacity=".95"/><stop offset=".25" stop-color="#e3f1fc" stop-opacity=".45"/>'
           '<stop offset="1" stop-color="#b3d6f2" stop-opacity="0"/></radialGradient>'
           '<radialGradient id="f1-pf-g"><stop offset="0" stop-color="#f2fffd" stop-opacity=".95"/><stop offset=".35" stop-color="#8ff0ea" stop-opacity=".4"/>'
           '<stop offset="1" stop-color="#8ff0ea" stop-opacity="0"/></radialGradient></defs>')
svg.append('<defs><radialGradient id="f1-burst-g"><stop offset="0" stop-color="#f2fffd" stop-opacity=".95"/>'
           '<stop offset=".4" stop-color="#8ff0ea" stop-opacity=".35"/><stop offset="1" stop-color="#8ff0ea" stop-opacity="0"/></radialGradient></defs>')

# ----- underlay: glow of the glueball ring and of the off-corridor bonds -----
under = ['<defs><radialGradient id="f1-plaq-g"><stop offset="0" stop-color="#e69f00" stop-opacity=".12"/>'
         '<stop offset="1" stop-color="#e69f00" stop-opacity="0"/></radialGradient></defs>']
ring = [V[k] for k in HEXV["A"]]; c = HEXC["A"]
under.append(f'<g id="f1-rgA" class="f1-rg" {op_style("f1-rgA")}>'
             f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="58" fill="url(#f1-plaq-g)"/>'
             f'<path class="f1-rg-g1" d="{Pd(ring + [ring[0]])} Z"/><path class="f1-rg-g2" d="{Pd(ring + [ring[0]])} Z"/></g>')

# ----- vertices: triangles of sites -----
svg.append('<g class="f1-tris">' + "".join(f'<path class="f1-tri" d="{Pd(tri_pts(v))} Z"/>' for v in V) + '</g>')
svg.append('<g class="f1-links">' + "".join(f'<path class="f1-lk" d="{seg(P[f"r{lid}L"], P[f"r{lid}R"])}"/>' for lid in LINKS) + '</g>')
def kg(lid):
    d = seg(P[f"r{lid}L"], P[f"r{lid}R"])
    return f'<g id="f1-kg{lid}" class="f1-kg" {op_style(f"f1-kg{lid}")}><path class="f1-kg1" d="{d}"/><path class="f1-kg2" d="{d}"/></g>'
D0c = D0["conn"] if D0 else 0
tube_markup = "".join(kg(l) for l in PATH)
under.append('<g class="f1-bondglow">' + "".join(kg(l) for l in T_LINKS if l not in PATH) + '</g>')
akl = []
for (lid, c_) in AK:
    akl.append(f'<path id="f1-ak{lid}{c_}" class="f1-ak f1-ak-{c_}" d="{seg(P[f"r{lid}L"], P[f"r{lid}R"])}" {op_style(f"f1-ak{lid}{c_}")}/>')
svg.append('<g class="f1-aks">' + "".join(akl) + '</g>')
svg.append(f'<g id="f1-lflash" class="f1-lflash" {op_style("f1-lflash")}>'
           + "".join(f'<path class="f1-link-flash" d="{seg(P[f"r{lid}L"], P[f"r{lid}R"])}"/>' for lid in LINKS) + '</g>')
svg.append(f'<g id="f1-iflash" class="f1-iflash" {op_style("f1-iflash")}>'
           + "".join(f'<path class="f1-link-iflash" d="{seg(P[f"r{lid}L"], P[f"r{lid}R"])}"/>' for lid in (1, 2, 8, 11)) + '</g>')
svg.append(f'<g id="f1-wflash" class="f1-iflash" {op_style("f1-wflash")}>'
           + "".join(f'<path class="f1-link-iflash" d="{seg(P[f"r{lid}L"], P[f"r{lid}R"])}"/>' for lid in PATH) + '</g>')
lb = ['<g class="f1-lobes">']
for name, d in LOBE.items():
    x1, y1, x2, y2 = st(f"f1-lb-{name}", "ln"); dd = f"M{x1:.2f} {y1:.2f}L{x2:.2f} {y2:.2f}"
    lb.append(f'<g id="f1-lb-{name}">')
    for c_ in d["layers"]:
        lb.append(f'<g id="f1-lb-{name}-{c_}" class="f1-lb f1-lb-{c_}" {op_style(f"f1-lb-{name}-{c_}")}>'
                  f'<path class="f1-lo" d="{dd}"/><path class="f1-lm" d="{dd}"/><path class="f1-lc" d="{dd}"/></g>')
    lb.append('</g>')
lb.append('</g>')
svg.extend(lb)
def fill_op(o): return o if o <= 1 else 1 - 0.45 * (o - 1)
sites = ['<g class="f1-sites">']
for s in OCC:
    x, y = P[s]; o = st(f"f1-s-{s}", "occ")[0]
    sites.append(f'<g id="f1-s-{s}" class="f1-st"><circle class="f1-sh" cx="{f(x)}" cy="{f(y)}" r="{f(RS + 2.3)}" style="opacity:{max(0, o - 1):.3f}"/>'
                 f'<circle class="f1-sr" cx="{f(x)}" cy="{f(y)}" r="{f(RS)}"/>'
                 f'<circle class="f1-sf" cx="{f(x)}" cy="{f(y)}" r="{f(RS - 0.25)}" style="opacity:{fill_op(o):.3f}"/></g>')
sites.append('</g>')
svg.extend(sites)
for name, lid in HALOS:
    m = lmid(lid); r, o = st(f"f1-gh-{name}", "burst")
    svg.append(f'<circle id="f1-gh-{name}" class="f1-ghalo" cx="{f(m[0])}" cy="{f(m[1])}" r="{f(r)}" style="opacity:{o:.3f}"/>')
for gid, kind in GLYPHS:
    x, y = st(gid, "tr")
    core = '<circle class="f1-g-c" r="2.25"/>' if kind == "q" else '<circle class="f1-g-o" r="2.05"/>'
    svg.append(f'<g id="{gid}" class="f1-g f1-g-{kind}" transform="translate({f(x)} {f(y)})" {op_style(gid)}>'
               f'<circle class="f1-g-h" r="6.4"/>{core}</g>')
for name, (lid, tr) in BURSTS.items():
    m = lerp(P[f"r{lid}L"], P[f"r{lid}R"], 0.5); r, o = tr.sample(U_STATIC)
    svg.append(f'<circle id="f1-bu-{name}" class="f1-burst" cx="{f(m[0])}" cy="{f(m[1])}" r="{f(r)}" style="opacity:{o:.3f}"/>')

# ----- sources (placed by hand) -----
SRC = {1: ("Q", "+1", "Q", (-13.5, 6.0), (-12, 20), "end", "end"), 12: ("Q̄", "−1", "Qb", (13.5, 5.5), (13, -11), "start", "start")}
for v, (lab, q3, key, (lx, ly), (qx, qy), anc, qanc) in SRC.items():
    x, y = P[key]; r, o = st(f"f1-ins{v}", "burst")
    svg.append(f'<circle id="f1-srch{v}" class="f1-srch" cx="{f(x)}" cy="{f(y)}" r="27" {op_style(f"f1-srch{v}")}/>')
    svg.append(f'<circle id="f1-insf{v}" class="f1-insf" cx="{f(x)}" cy="{f(y)}" r="58" {op_style(f"f1-insf{v}")}/>')
    rb, ob = st(f"f1-insb{v}", "burst")
    svg.append(f'<circle id="f1-insb{v}" class="f1-ins f1-insb" cx="{f(x)}" cy="{f(y)}" r="{f(rb)}" style="opacity:{ob:.3f}"/>')
    svg.append(f'<circle id="f1-ins{v}" class="f1-ins" cx="{f(x)}" cy="{f(y)}" r="{f(r)}" style="opacity:{o:.3f}"/>')
    svg.append(f'<g id="f1-src{v}" class="f1-srcg" {op_style(f"f1-src{v}")}><circle class="f1-src" cx="{f(x)}" cy="{f(y)}" r="8.8"/>'
               f'<circle class="f1-srcs" cx="{f(x)}" cy="{f(y)}" r="{f(RS + 0.5)}"/>'
               + text(x + lx, y + ly, lab, "f1-srcl", anc) + text(x + qx, y + qy, f'{sup("q", "3")}= {q3}', "f1-srcq", qanc) + '</g>')

# ----- labels -----
LBL = []
for lid, (a, b) in LINKS.items():
    pa, pb = P[f"r{lid}L"], P[f"r{lid}R"]; mx, my = (pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2
    nx, ny = perp(pa, pb)
    hs = [h for h, hv in HEXV.items() if a in hv and b in hv]
    if len(hs) == 2:
        nx, ny = -1.0, 0.0
    else:
        c = HEXC[hs[0]] if hs else PCALL
        if (mx + nx - c[0]) ** 2 + (my + ny - c[1]) ** 2 < (mx - c[0]) ** 2 + (my - c[1]) ** 2:
            nx, ny = -nx, -ny
    if lid in (4, 6, 7):
        nx, ny = -nx, -ny
    off = 12.0 if len(hs) == 2 else 10.5
    dy = 15 if len(hs) == 2 else 0
    LBL.append(text(mx + nx * off, my + ny * off + 3 + dy, sub("ℓ", lid, "f1-sub f1-sub-id"), "f1-lid"))
VLBL = {1: (-13.5, -5, "end"), 2: (12.5, 9, "start"), 3: (14.5, 3.5, "start"), 4: (-13.5, 9, "end"), 5: (0, -14.5, "middle"),
        6: (13.5, 9, "start"), 7: (-13.5, -5, "end"), 8: (-13.5, -5, "end"), 9: (13.5, -5, "start"), 10: (13.5, -5, "start"),
        11: (-12.5, -9, "end"), 12: (19, 15.5, "start")}
for v, (dx, dy, anc) in VLBL.items():
    LBL.append(text(V[v][0] + dx, V[v][1] + dy, v, "f1-vid", anc))
CH = {"f1-lq2": (V[2][0] - 12, V[2][1] + 13, "q", "end"), "f1-lqb8": (V[8][0] + 12, V[8][1] - 5.5, "q̄", "start"),
      "f1-lq5": (V[5][0] - 12, V[5][1] + 11, "q", "end"), "f1-lqb11": (V[11][0] + 12, V[11][1] - 8, "q̄", "start"),
      "f1-lqb7": (V[7][0] + 12, V[7][1] - 6, "q̄", "start")}
for cid, (x, y, s_, anc) in CH.items():
    LBL.append(text(x, y, s_, "f1-ch", anc, f' id="{cid}" {op_style(cid)}'))

# ----- annotation layer: singlet outlines, glueball marker, captions -----
OL_STEP = 2.2
def ol_d(loops):
    """closed quadratic B-splines through the contour points; each loop is oriented one way and starts at its extreme
    point along (0.8, 0.6), so the dash pattern stays put while the outline morphs (identical to the runtime)"""
    out = []
    for lp in loops:
        area = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(lp, lp[1:] + lp[:1]))
        if area < 0:
            lp = lp[::-1]
        k0 = min(range(len(lp)), key=lambda k: 0.8 * lp[k][0] + 0.6 * lp[k][1])
        lp = lp[k0:] + lp[:k0]
        pts = [lp[0]]
        for q_ in lp[1:]:
            if math.hypot(q_[0] - pts[-1][0], q_[1] - pts[-1][1]) >= OL_STEP:
                pts.append(q_)
        n = len(pts)
        if n < 3:
            continue
        md = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        r1 = lambda x: f"{round(x * 10) / 10:g}"
        m0 = md(pts[-1], pts[0]); d = f"M{r1(m0[0])} {r1(m0[1])}"
        for k in range(n):
            q_ = md(pts[k], pts[(k + 1) % n]); d += f"Q{r1(pts[k][0])} {r1(pts[k][1])} {r1(q_[0])} {r1(q_[1])}"
        out.append(d + "Z")
    return "".join(out)
ann = ['<defs><radialGradient id="f1-flash-g"><stop offset="0" stop-color="#e9fffb" stop-opacity=".6"/>'
       '<stop offset=".45" stop-color="#8ff0ea" stop-opacity=".14"/><stop offset="1" stop-color="#8ff0ea" stop-opacity="0"/></radialGradient></defs>']
r, o = st("f1-qf", "burst")
ann.append(f'<circle id="f1-qf" class="f1-qflash" cx="{f(PC[0])}" cy="{f(PC[1])}" r="{f(r)}" style="opacity:{o:.3f}"/>')
OL0 = ol_d(ol_loops(U_STATIC))
ann.append(f'<g id="f1-ol" class="f1-ol" {op_style("f1-ol")}><path id="f1-ol-g" class="f1-ol-g" d="{OL0}"/>'
           f'<path id="f1-ol-p" class="f1-ol-p" d="{OL0}"/></g>')
ann.append('<g class="f1-labels">' + "".join(LBL) + '</g>')
c = HEXC["A"]; r, o = st("f1-gcA", "burst")
ann.append(f'<g id="f1-gcA" class="f1-gc" style="opacity:{o:.3f}">'
           f'<circle class="f1-gc-g" cx="{f(c[0])}" cy="{f(c[1])}" r="{f(r)}"/><circle class="f1-gc-c" cx="{f(c[0])}" cy="{f(c[1])}" r="{f(r)}"/></g>')
ann.append(f'<g id="f1-hlA" class="f1-hl" {op_style("f1-hlA")}>' + text(c[0], c[1] - 1, f'Tr {sub("U", "p")}', "f1-plaq-t")
           + text(c[0], c[1] + 10.5, "GLUEBALL CLUSTER", "f1-plaq-c") + text(c[0], c[1] + 20, "Ring Resonance · κ &gt; 0", "f1-plaq-s") + '</g>')
for ev, lid in PF:
    m = lmid(lid); r, o = st(f"f1-pf-{ev}", "burst")
    ann.append(f'<circle id="f1-pf-{ev}" class="f1-pf" cx="{f(m[0])}" cy="{f(m[1])}" r="{f(r)}" style="opacity:{o:.3f}"/>')
for ev, site in VQ:
    r, o = st(f"f1-vq-{site}", "burst")
    ann.append(f'<circle id="f1-vq-{site}" class="f1-vq" cx="{f(P[site][0])}" cy="{f(P[site][1])}" r="{f(r)}" style="opacity:{o:.3f}"/>')
cB = HEXC["B"]
ann.append(f'<g id="f1-capg" class="f1-cap2 f1-cap2-g" {op_style("f1-capg")}>' + text(cB[0] + 2, cB[1] + 2, "Flux Tube Formed", "f1-cap2-t")
           + text(cB[0] + 2, cB[1] + 14, "CONFINEMENT-LIKE STRING", "f1-cap2-s") + '</g>')
ann.append(f'<g id="f1-capb" class="f1-cap2 f1-cap2-b" {op_style("f1-capb")}>' + text(cB[0] + 2, cB[1] + 2, "String Broken", "f1-cap2-t")
           + text(cB[0] + 2, cB[1] + 14, "SCREENING-LIKE REGIME", "f1-cap2-s") + '</g>')
for ev, lid in EVM:
    m = lmid(lid); r, o = st(f"f1-ev-{ev}", "burst")
    ann.append(f'<circle id="f1-ev-{ev}" class="f1-evm" cx="{f(m[0])}" cy="{f(m[1])}" r="{f(r)}" style="opacity:{o:.3f}"/>')
# matter clusters: one caption at the centre of the free ring, a leader to each cluster
c = HEXC["B"]; m12, m4 = lerp(V[6], V[11], 0.5), lerp(V[3], V[9], 0.5)
ann.append(f'<g id="f1-mfB" class="f1-co f1-mf" {op_style("f1-mfB")}>'
           f'<path class="f1-co-l" d="{seg((c[0] + 12, c[1] - 12), (m12[0] - 10, m12[1] + 17))}"/>'
           f'<path class="f1-co-l" d="{seg((c[0] + 12, c[1] + 16), (m4[0] - 10, m4[1] - 17))}"/>'
           + text(c[0] - 4, c[1] + 1, "MATTER CLUSTERS", "f1-co-t") + text(c[0] - 4, c[1] + 10, "q q̄ Colour Singlets", "f1-co-s") + '</g>')

desc = ("Animated figure on the C2 honeycomb patch in the colour-singlet notation of Halimeh et al. (PRX Quantum 5, 030358, 2024): "
        "each vertex is a triangle of sites with the matter site in the centre and one rishon site per link end at the corners; a lobe "
        "joining two sites of a vertex is an SU(2) colour singlet, a halo marks a doubly occupied site. In the vacuum a glueball "
        "cluster, six singlets around one hexagon swapped between two coverings by the plaquette term, sits next to two matter clusters. "
        "Static sources Q and Q-bar are placed at the lower-left and upper-right ends of the patch. During the formation ramp the "
        "quark-antiquark pairs between the singlet clusters of the corridor annihilate one after the other, and the clusters fuse into "
        "one flux tube, a chain of singlets across the whole patch. After the breaking quench pairs created on corridor links cut the "
        "chain into colour-neutral pieces and leave Q without flux. Once the sources are removed the glueball cluster resonates again.")
VBS = " ".join(f(x) for x in LV)
svg_markup = (f'<svg class="f1" viewBox="{VBS}" role="img" aria-labelledby="f1-title" aria-describedby="f1-desc">'
              '<title id="f1-title">Colour-singlet clusters, flux-tube formation and string breaking on the C2 patch</title>'
              f'<desc id="f1-desc">{desc}</desc>' + "".join(svg) + '</svg>')
def layer(cls, body, attrs=""):
    return f'<svg class="f1-layer {cls}" viewBox="{VBS}" aria-hidden="true" focusable="false"{attrs}>' + body + '</svg>'
stage_markup = ('<div class="f1-stage">' + layer("f1-under", "".join(under))
                + layer("f1-tglow", tube_markup, f' id="f1-tube" style="opacity:{0.15 + 0.85 * D0c:.3f}"')
                + svg_markup + layer("f1-ann", "".join(ann)) + '</div>')

# ---------------- runtime ----------------
STEPS = [["vac", 0.0], ["ins", INS[0]], ["gs", INS[1] + 0.014], ["bulk", U_R0], ["j8", EV["J8"][0] - 0.004], ["j2", EV["J2"][0] - 0.004],
         ["j1", EV["J1"][0] - 0.004], ["tube", EV["J1"][1] + 0.004], ["gs4", U_R1 + 0.0005], ["quench", U_Q0], ["b28", EV["B2"][0] - 0.002],
         ["b1", EV["B1"][0] - 0.004], ["pairs", EV["B1"][1] + 0.004], ["wd", WD[0] - 0.003], ["ret", RET[0] - 0.004]]
assert all(a[1] < b[1] for a, b in zip(STEPS, STEPS[1:]))
CFG = dict(STEPS=[[k, round(u, 5)] for k, u in STEPS], UR0=U_R0, UR1=U_R1, UQ0=U_Q0, UQ1=U_Q1, INS0=INS[0], INS1=INS[1], WD0=WD[0], WD1=WD[1], CYCLE=CYCLE, USTATIC=U_STATIC,
           DRAWN=[[round(u, 5), c] for u, c in DRAWN],
           SIG=SIG, LEV=LEV, GRID=GRID, GX0=GX0, GY0=GY0, GNX=GNX, GNY=GNY, STEP=OL_STEP,
           BG=[[round(a[0], 3), round(a[1], 3), round(m[0], 3), round(m[1], 3)] for _, a, m in BS_LIST])
RTJS = {s: {k: RT[s][k] for k in ("conn", "f1", "f2", "f0", "tau")} for s in ("r", "q")}
DATA = [t.data() for t in tracks]

META = dict(LV=LV, EV=EV, DRAWN=DRAWN, STEPS=STEPS, INS=INS, PIN=PIN, WD=WD, RET=RET, RES_A=RES_A, U_R0=U_R0, U_R1=U_R1, U_Q0=U_Q0, U_Q1=U_Q1, CYCLE=CYCLE)

def runtime_js(flat=False):
    """the figure runtime: tracks, exact data, outline contouring and the render loop"""
    rd = lambda n: open(os.path.join(HERE, n), encoding='utf-8').read()
    speed = [1.0] * 240 if flat else json.load(open(os.path.join(HERE, 'speed.json')))
    js = (rd('runtime_head.js').replace("__CFG__", json.dumps(CFG)).replace("__DATA__", json.dumps(DATA, separators=(",", ":")))
          .replace("__RT__", json.dumps(RTJS, separators=(",", ":"))).replace("__CORE__", rd('runtime_core.js')) + rd('runtime_tail.js'))
    js = js.replace("__SPEED__", json.dumps(speed))
    assert not re.search(r"__[A-Z]+__", js)
    return js

if __name__ == "__main__":
    print(len(svg_markup), "svg chars;", len(tracks), "tracks;", len(CHECKS), "resting frames checked; classes:", [c for c in CLASSES if c])
