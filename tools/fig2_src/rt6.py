"""Table rt6.json for chapter 06 of Fig. 2 (not run by the build; needs scipy and mpmath).

AdS5 black brane, f(z) = 1 - z^4 (z_h = 1), strip of width l: turning depth q = z*/z_h, the minimal-surface profile x(s),
s = z/z*, as a fraction of l/2, and the temperature-dependent part of the entanglement entropy relative to the thermal
entropy of the strip, dS / (s l L^2), on 49 equal steps of lT = l/pi from 0.03 to 1.5.  The half width and the finite
part are checked against an independent mpmath integration (agreement ~1e-9); J(0) = -H0/2 holds exactly.

    python3 rt6.py   ->   rt6.json next to this file
"""
import math, json, os
from scipy.integrate import quad
import mpmath as mp
def P5(s): return 1+s+s*s+s**3+s**4+s**5
def hw(q):
    g = lambda y: (lambda s: 2*s**3/(math.sqrt(1-q**4*s**4)*math.sqrt(P5(s))))(1-y*y)
    e = math.sqrt(max(1-q, 1e-300))
    pts = [p for p in (e, 3*e, 10*e, 30*e) if p < 1]
    return quad(g, 0, 1, epsabs=1e-14, epsrel=1e-12, limit=500, points=pts or None)[0]
def J(q):
    def h(y):
        s = 1 - y*y
        if s < 1e-3: return 2*y*(q**4*s/2 + s**3/2 + 3*q**8*s**5/8)
        return 2*(1/(s**3*math.sqrt(1-q**4*s**4)*math.sqrt(P5(s))) - y/s**3)
    e = math.sqrt(max(1-q, 1e-300))
    pts = [p for p in (e, 3*e, 10*e, 30*e) if p < 1]
    return quad(h, 0, 1, epsabs=1e-13, epsrel=1e-11, limit=500, points=pts or None)[0] - 0.5
H0 = math.sqrt(math.pi)*math.gamma(2/3)/math.gamma(1/6); J0 = -H0/2
def ratio(q):
    l = 2*q*hw(q); zs0 = l/(2*H0)
    dS = (J(q)/q**2 - J0/zs0**2)/math.pi
    return l, dS/(l/(2*math.pi))
# independent check with mpmath (direct s variable, tanh-sinh handles the endpoint)
def ratio_mp(q):
    mp.mp.dps = 30; q = mp.mpf(q)
    hwm = mp.quad(lambda s: s**3/(mp.sqrt(1-q**4*s**4)*mp.sqrt(1-s**6)), [0, 1-mp.sqrt(1-q), 1])
    Jm = mp.quad(lambda s: 1/(s**3*mp.sqrt(1-q**4*s**4)*mp.sqrt(1-s**6)) - 1/s**3, [0, 0.5, 1-mp.sqrt(1-q), 1]) - mp.mpf(1)/2
    l = 2*q*hwm; zs0 = l/(2*H0)
    return float(l), float((Jm/q**2 - J0/zs0**2)/mp.pi/(l/(2*mp.pi)))
for q in (0.5, 0.99, 0.99999):
    print(q, ratio(q), ratio_mp(q))
def q_of_l(l):
    lo, hi = 1e-6, 1 - 1e-9
    for _ in range(80):
        m = (lo+hi)/2
        if 2*m*hw(m) < l: lo = m
        else: hi = m
    return (lo+hi)/2
LT = [0.03 + (1.5-0.03)*i/48 for i in range(49)]
rows = []
S = [math.sin(math.pi/2*i/40) for i in range(41)]
for lt in LT:
    l = lt*math.pi; q = q_of_l(l); L, r = ratio(q)
    # profile: x(s) / (l/2), x(s) = q Int_s^1 t^3 / (sqrt(1-q^4 t^4) sqrt(1-t^6)) dt
    xs = []
    for s in S:
        ymax = math.sqrt(1-s)
        g = lambda y: (lambda t: 2*t**3/(math.sqrt(1-q**4*t**4)*math.sqrt(P5(t))))(1-y*y)
        e = math.sqrt(max(1-q, 1e-300)); pts = [p for p in (e, 3*e, 10*e) if p < ymax]
        v = quad(g, 0, ymax, epsabs=1e-13, epsrel=1e-11, limit=400, points=pts or None)[0] if ymax > 0 else 0.0
        xs.append(q*v/(l/2))
    rows.append(dict(lt=round(lt, 5), q=q, r=r, xs=[round(x, 4) for x in xs]))
    assert abs(xs[0]-1) < 2e-6, (lt, xs[0])
print([ (round(r['lt'],3), round(r['q'],6), round(r['r'],4)) for r in rows[::8]])
json.dump(dict(S=[round(s, 5) for s in S], rows=rows), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rt6.json'), 'w'))
