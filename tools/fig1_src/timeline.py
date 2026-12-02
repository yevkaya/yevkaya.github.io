"""Timeline of the detailed view: protocol m(t), the four exclusive source classes of Eq. (II.15) and the electric response
tau_E^resp of Eq. (II.18), drawn from the exact real-time data of the thesis (tools/rt_data.json, output grid 0.025).

The horizontal axis is the position in the animation cycle, mapped piecewise linearly so that every chapter gets a
readable width; inside the ramp and inside the quench it is linear in the physical time t.  The two protocols are separate
calculations: the ramp ends with P_conn = 0.477, the quench starts from the m = 4 ground state with P_conn = 0.932, and the
axis is visibly broken between them.
"""
import json

import lattice
RT, M = lattice.RT, lattice.META
INS0, INS1 = M['INS']; WD0, WD1 = M['WD']
UR0, UR1, UQ0, UQ1 = M['U_R0'], M['U_R1'], M['U_Q0'], M['U_Q1']

# u -> x (fraction of the plot width)
X_VAC, X_STA, X_RAMP, X_HOLD, X_QUE = 0.085, 0.225, 0.525, 0.59, 0.905
XB = [(0.0, 0.0), (INS0, X_VAC), (UR0, X_STA), (UR1, X_RAMP), (UQ0, X_HOLD), (UQ1, X_QUE), (1.0, 1.0)]
def X(u):
    for (u0, x0), (u1, x1) in zip(XB, XB[1:]):
        if u <= u1: return x0 + (x1 - x0) * (u - u0) / (u1 - u0)
    return 1.0
X_GAP = X_RAMP + 0.014                   # the break: ramp end | gap | m = 4 ground state
X_INS1, X_WD0 = X(INS1), X(WD0)
def xr(t): return X_STA + (X_RAMP - X_STA) * t / 4
def xq(t): return X_HOLD + (X_QUE - X_HOLD) * t / 2

def f(x): return f"{x:.2f}".rstrip("0").rstrip(".")
def pct(x): return f"{100 * x:.3f}".rstrip("0").rstrip(".") + "%"

R, Q = RT['r'], RT['q']
NR, NQ = len(R['t']), len(Q['t'])
assert NR == 161 and NQ == 81 and abs(R['t'][-1] - 4) < 1e-9 and abs(Q['t'][-1] - 2) < 1e-9
for d in (R, Q):
    for i in range(len(d['t'])):
        assert abs(d['conn'][i] + d['f1'][i] + d['f2'][i] + d['f0'][i] - 1) < 2e-3, i     # exclusive classes sum to one

def series(d, x_of, pre=None, post=None):
    """[(x, conn, f1, f2, f0, tau)] with the first / last sample held from pre / to post"""
    pts = [(x_of(d['t'][i]), d['conn'][i], d['f1'][i], d['f2'][i], d['f0'][i], d['tau'][i]) for i in range(len(d['t']))]
    if pre is not None: pts = [(pre,) + pts[0][1:]] + pts
    if post is not None: pts = pts + [(post,) + pts[-1][1:]]
    return pts
BLOCKS = [series(R, xr, pre=X_INS1), series(Q, xq, pre=X_GAP, post=X_WD0)]

def area(pts, lo, hi):
    up = " L".join(f"{f(1000 * x)} {f(100 * (1 - hi(p)))}" for x, *p in pts)
    dn = " L".join(f"{f(1000 * x)} {f(100 * (1 - lo(p)))}" for x, *p in reversed(pts))
    return f"M{up} L{dn} Z"
def line(pts, y):
    return "M" + " L".join(f"{f(1000 * x)} {f(100 * (1 - y(p)))}" for x, *p in pts)
C1 = lambda p: p[0]
C2 = lambda p: p[0] + p[1]
C3 = lambda p: p[0] + p[1] + p[2]
ZERO, ONE = (lambda p: 0.0), (lambda p: 1.0)
TAU_MAX, M_MAX = 1.0, 4.6

def svg(body, cls=""):
    return f'<svg class="f1d-plot {cls}" viewBox="0 0 1000 100" preserveAspectRatio="none" aria-hidden="true" focusable="false">{body}</svg>'

GRAD = {"conn": ("#62aaea", "#2f70b0"), "1ff": ("#d6d3cc", "#a7a49d"), "2ff": ("#c59a4e", "#96723a"), "0ff": ("#5c7287", "#3d5063")}
def classes_svg():
    out = ['<defs>' + "".join(f'<linearGradient id="f1d-g-{k}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="100">'
                              f'<stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>' for k, (a, b) in GRAD.items()) + '</defs>']
    for pts in BLOCKS:
        out.append(f'<path class="f1d-a f1d-a-0ff" d="{area(pts, C3, ONE)}"/>')
        out.append(f'<path class="f1d-a f1d-a-2ff" d="{area(pts, C2, C3)}"/>')
        out.append(f'<path class="f1d-a f1d-a-1ff" d="{area(pts, C1, C2)}"/>')
        out.append(f'<path class="f1d-a f1d-a-conn" d="{area(pts, ZERO, C1)}"/>')
        out.append(f'<path class="f1d-gap" d="{line(pts, C3)}"/><path class="f1d-gap" d="{line(pts, C2)}"/>')
        out.append(f'<path class="f1d-gap" d="{line(pts, C1)}"/><path class="f1d-l f1d-l-conn" d="{line(pts, C1)}"/>')
    return svg("".join(out))

def tau_svg():
    out = ['<defs><linearGradient id="f1d-tg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b3d6f2" stop-opacity=".26"/>'
           '<stop offset="1" stop-color="#b3d6f2" stop-opacity="0"/></linearGradient></defs>']
    T = lambda p: p[4] / TAU_MAX
    for pts in BLOCKS:
        out.append(f'<path class="f1d-ta" d="{area(pts, ZERO, T)}"/><path class="f1d-l f1d-l-tau" d="{line(pts, T)}"/>')
    return svg("".join(out))

def m_svg():
    y = lambda m: f(100 * (1 - m / M_MAX))
    thr = f'<path class="f1d-thr" d="M0 {y(1.125)} L1000 {y(1.125)}"/>'
    d = f"M0 {y(0.5)} L{f(1000 * X_STA)} {y(0.5)} L{f(1000 * X_RAMP)} {y(4)} L{f(1000 * X_HOLD)} {y(4)} L{f(1000 * X_HOLD)} {y(0.5)} L1000 {y(0.5)}"
    return svg('<defs><linearGradient id="f1d-mg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#efedea" stop-opacity=".2"/>'
               '<stop offset="1" stop-color="#efedea" stop-opacity="0"/></linearGradient></defs>'
               f'<path class="f1d-ma" d="{d} L1000 100 L0 100 Z"/>{thr}<path class="f1d-l f1d-l-m" d="{d}"/>')

def at(d, t, k):
    i = round(t / 0.025); assert abs(d['t'][i] - t) < 1e-9; return d[k][i]
def note(x, y, text, cls="", side="r"):
    """a marked value: dot at (x, y) of the row (fractions; y from the top) and its label"""
    return (f'<span class="f1d-mk {cls}" style="left:{pct(x)};top:{pct(y)}"><i></i></span>'
            f'<span class="f1d-mt f1d-mt-{side} {cls}" style="left:{pct(x)};top:{pct(y)}">{text}</span>')

def build():
    yP = lambda p: 1 - p
    yT = lambda t: 1 - t / TAU_MAX
    yM = lambda m: 1 - m / M_MAX
    tmin = min(range(NQ), key=lambda i: Q['tau'][i]); cmin = min(range(NQ), key=lambda i: Q['conn'][i])
    # the minima quoted in the thesis (the file is rounded to four decimals, so t = 1.725 and 1.75 tie)
    assert abs(Q['t'][tmin] - 1.6) < 1e-9 and at(Q, 1.75, 'conn') - Q['conn'][cmin] < 1e-4
    chapters = [("01", "Vacuum", 0.0, X_VAC, 0.0), ("02", "Static Charges", X_VAC, X_STA, INS0),
                ("03", "Flux Tube", X_STA, X_HOLD, UR0), ("04", "String Breaking", X_HOLD, X_QUE, UQ0)]
    rail = "".join(
        f'<button class="f1d-chb" type="button" data-ch="{k}" data-u="{u:.4f}" style="left:{pct(x0)};width:{pct(x1 - x0)}" '
        f'aria-label="Go to {n} {t}"><span class="f1d-chb-n">{n}</span><span class="f1d-chb-t">{t}</span></button>'
        for k, (n, t, x0, x1, u) in enumerate(chapters))
    rail += (f'<button class="f1d-chb f1d-chb-end" type="button" data-ch="4" data-u="{WD0:.4f}" style="left:{pct(X_QUE)};width:{pct(1 - X_QUE)}" '
             'aria-label="Go to the end of the cycle: sources removed"><span class="f1d-chb-n">↺</span><span class="f1d-chb-t">Vacuum</span></button>')
    rail += "".join(f'<i class="f1d-stp f1d-stp-{k}" style="left:{pct(X(u))}"></i>' for k, u in M['STEPS'] if k not in ("vac", "ins", "bulk", "quench", "wd"))
    rail += '<span class="f1d-rail-line" aria-hidden="true"><i class="f1d-rail-fill"></i></span>'

    row_m = (m_svg()
             + f'<span class="f1d-in f1d-in-ramp" style="left:{pct(X_STA)};top:30%">Ramp&#8194;<i>m</i>: 0.5 → 4</span>'
             + f'<span class="f1d-in f1d-in-que" style="left:{pct(X_HOLD)};top:{pct(yM(2.6))}">Quench&#8194;<i>m</i>: 4 → 0.5</span>'
             + f'<span class="f1d-thr-t" style="top:{pct(yM(1.125))}"><i>m</i>*<sub>1</sub> = 9<i>g</i>²/16</span>'
             + f'<span class="f1d-mk" style="left:{pct(xr((1.125 - 0.5) * 4 / 3.5))};top:{pct(yM(1.125))}"><i></i></span>')
    nosrc = (f'<span class="f1d-void" style="left:0;width:{pct(X_INS1)}"><b>No Sources</b></span>'
             f'<span class="f1d-void" style="left:{pct(X_WD0)};width:{pct(1 - X_WD0)}"></span>'
             f'<span class="f1d-brk" style="left:{pct(X_RAMP)};width:{pct(X_GAP - X_RAMP)}"></span>')
    row_p = (classes_svg() + nosrc
             + f'<span class="f1d-grid" style="top:50%"></span>'
             + f'<span class="f1d-lab f1d-lab-ink" style="left:{pct(xr(0.62))};top:{pct(yP(0.36))}">One Flux-Free Endpoint</span>'
             + f'<span class="f1d-lab f1d-lab-ink" style="left:{pct(xq(0.19))};top:{pct(yP(0.40))}">Connected</span>'
             + f'<span class="f1d-lab f1d-lab-ink f1d-lab-b" style="left:{pct(xq(1.28))};top:{pct(yP(0.36))}">One Flux-Free Endpoint</span>'
             + note(xr(4), yP(at(R, 4, 'conn')), f"{at(R, 4, 'conn'):.3f}", "is-ink", "lt")
             + note(xq(0), yP(at(Q, 0, 'conn')), f"{at(Q, 0, 'conn'):.3f}", "is-ink", "rb2")
             + note(xq(1.75), yP(at(Q, 1.75, 'conn')), f"{at(Q, 1.75, 'conn'):.3f} at <i>t</i> = 1.75", "is-ink", "lt2"))
    row_t = (tau_svg() + nosrc.replace('<b>No Sources</b>', '')
             + f'<span class="f1d-grid" style="top:50%"></span>'
             + note(xr(0), yT(at(R, 0, 'tau')), f"{at(R, 0, 'tau'):.3f}", "", "rt")
             + note(xr(4), yT(at(R, 4, 'tau')), f"{at(R, 4, 'tau'):.3f}", "", "lt")
             + note(xq(0), yT(at(Q, 0, 'tau')), f"{at(Q, 0, 'tau'):.3f}", "", "rt")
             + note(xq(1.6), yT(at(Q, 1.6, 'tau')), f"{at(Q, 1.6, 'tau'):.3f} at <i>t</i> = 1.6", "", "ct"))
    ticks = "".join(f'<span class="f1d-tk{" f1d-tk-2" if t in (1, 3) else ""}" style="left:{pct(xr(t))}">{t}</span>' for t in (0, 1, 2, 3, 4))
    ticks += "".join(f'<span class="f1d-tk{" f1d-tk-2" if t in (0.5, 1.5) else ""}" style="left:{pct(xq(t))}">{f(t)}</span>' for t in (0, 0.5, 1, 1.5, 2))
    ticks += (f'<span class="f1d-seg" style="left:{pct(X_INS1)};width:{pct(X_STA - X_INS1)}"><b>GS</b><i><i>m</i> = 0.5</i></span>'
              f'<span class="f1d-seg f1d-seg-gs" style="left:{pct(X_GAP)};width:{pct(X_HOLD - X_GAP)}"><b>GS</b><i><i>m</i> = 4</i></span>')
    seps = "".join(f'<span class="f1d-sep" style="left:{pct(x)}"></span>' for x in (X_VAC, X_STA, X_HOLD, X_QUE))

    def gut(t, u, hi="", lo=""):
        return (f'<div class="f1d-g"><span class="f1d-g-t">{t}</span><span class="f1d-g-u">{u}</span>'
                + (f'<span class="f1d-g-hi">{hi}</span>' if hi else '') + (f'<span class="f1d-g-lo">{lo}</span>' if lo else '') + '</div>')
    PLAY = ('<button class="f1d-play" type="button" aria-label="Pause the time evolution" title="Space"><svg viewBox="0 0 16 16" aria-hidden="true">'
            '<path class="f1d-ic-pause" d="M4.6 3.2h2.2v9.6H4.6zM9.2 3.2h2.2v9.6H9.2z"/><path class="f1d-ic-play" d="M5 2.9v10.2L13 8z"/></svg></button>')
    grid = (
        f'<div class="f1d-g f1d-g-play">{PLAY}</div><div class="f1d-rail">{rail}</div>'
        + gut('<i>m</i>', 'J', '4', '0.5') + f'<div class="f1d-row f1d-row-m">{row_m}</div>'
        + gut('<i>P</i>', 'Source Classes', '1', '0') + f'<div class="f1d-row f1d-row-p">{row_p}</div>'
        + gut('<i>τ</i><sub>E</sub><sup>resp</sup>', '<i>J</i>/<i>a</i>', f(TAU_MAX), '0') + f'<div class="f1d-row f1d-row-t">{row_t}</div>'
        + gut('<i>t</i>', '<i>ħ</i>/<i>J</i>') + f'<div class="f1d-axis">{ticks}</div>'
        + f'<div class="f1d-over">{seps}'
          '<div class="f1d-scrub" role="slider" tabindex="0" aria-orientation="horizontal" aria-label="Position in the time evolution" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"></div>'
          '<div class="f1d-hov" aria-hidden="true"><i class="f1d-hov-l"></i><div class="f1d-tip"></div></div>'
          '<div class="f1d-ph" aria-hidden="true"><i class="f1d-ph-l"></i><i class="f1d-ph-k"></i><i class="f1d-ph-d f1d-ph-dp"></i><i class="f1d-ph-d f1d-ph-dt"></i>'
          '<span class="f1d-ph-t">—</span></div></div>')
    legend = ('<ul class="f1d-leg" aria-label="Legend">'
              '<li><i class="f1d-sw f1d-sw-conn"></i>Connected</li>'
              '<li><i class="f1d-sw f1d-sw-1ff"></i>One Flux-Free Endpoint</li>'
              '<li><i class="f1d-sw f1d-sw-2ff"></i>Two Flux-Free Endpoints</li>'
              '<li><i class="f1d-sw f1d-sw-0ff"></i>Disconnected, Neither</li></ul>')
    html = ('<section class="f1d-card f1d-tl" data-in aria-label="Timeline: protocol, source classes and electric response from the exact real-time data">'
            f'<div class="f1d-tl-grid">{grid}</div>'
            f'<div class="f1d-tl-foot">{legend}<p class="f1d-src"><b>Exact</b> · <i>R</i> = 4 · 27,580 States</p></div></section>')
    cfg = dict(XB=[[round(u, 5), round(x, 5)] for u, x in XB], TAU_MAX=TAU_MAX, M_MAX=M_MAX, XINS1=round(X_INS1, 5), XWD0=round(X_WD0, 5))
    # characteristic values (Table IV.1 of the thesis), read from the data
    rows = [("Ramp", R, t) for t in (0, 1.5, 4)] + [("Quench", Q, t) for t in (0, 1.6, 1.75)]
    table = [(name, t, at(d, t, 'tau'), at(d, t, 'conn'), at(d, t, 'f1'), at(d, t, 'f2'), at(d, t, 'f0')) for name, d, t in rows]
    return html, cfg, table

if __name__ == "__main__":
    h, c, t = build(); print(len(h), c); [print(r) for r in t]
