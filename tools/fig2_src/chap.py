"""Fig. 2 detailed view: six entries of the holographic dictionary, one parameter each.

For every chapter: the parameter the explorer sweeps (and the reader drags), one exact function of it that is plotted,
and the axis scales.  The plots are drawn here; the browser gets the scales as JSON and evaluates the same functions
for the moving marker (ui3.js).  Physics (Poincare AdS5, z the radial coordinate, R the AdS radius):
  01  l_s / R = lambda^(-1/4)                                   (R^4 / alpha'^2 = lambda)
  02  mu / mu_0 = z_0 / z                                        (warp factor R / z of ds^2 = R^2 (dz^2 + dx^2) / z^2)
  03  m^2 R^2 = Delta (Delta - 4), BF bound -4                   (Breitenlohner-Freedman; Gubser-Klebanov-Polyakov, Witten)
  04  ln <W_circle> = ln( 2 I_1(sqrt lambda) / sqrt lambda )    (Erickson-Semenoff-Zarembo, Drukker-Gross, Pestun)
  05  s / N^2 = (pi^2 / 2) T^3 at strong coupling, (2 pi^2 / 3) T^3 free    (Gubser-Klebanov-Peet)
  06  Delta S_A / (s Vol A) for a strip in the AdS5 black brane (Ryu-Takayanagi; quadrature, table rt6.json)"""
import math, json, os

ZETA3 = 1.2020569031595942
RT6 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rt6.json')))


def I1(x):
    s, t, k = 0.0, x / 2, 0
    while True:
        s += t; k += 1
        t *= (x / 2) ** 2 / (k * (k + 1))
        if t < 1e-17 * s: return s


def lnW(l):
    x = math.sqrt(l)
    return 0.0 if x == 0 else math.log(2 * I1(x) / x)


def ladder_n(l):
    """order n of the largest term (lambda/4)^n / (n! (n+1)!) of the rainbow sum"""
    best, nb, a = 0.0, 0, 1.0
    for n in range(0, 400):
        if n: a *= (l / 4) / (n * (n + 1))
        if a > best: best, nb = a, n
    return nb


def f_weak(l): return 1 - 3 * l / (2 * math.pi ** 2) + (3 + math.sqrt(2)) * l ** 1.5 / math.pi ** 3
def f_strong(l): return 0.75 + 45 / 32 * ZETA3 * l ** -1.5


def rt6(lt):
    rows = RT6['rows']; a = (lt - rows[0]['lt']) / (rows[-1]['lt'] - rows[0]['lt']) * (len(rows) - 1)
    i = max(0, min(len(rows) - 2, int(a))); w = min(1.0, max(0.0, a - i))
    return rows[i]['r'] * (1 - w) + rows[i + 1]['r'] * w


# chapter specification -----------------------------------------------------------------------------------------
#   x: parameter range and scale; y: plotted quantity; ticks: (value, label)
CH = [
    dict(k='c1', n='01', rail='Coupling', col='#cbd5df',
         x=dict(lo=0.05, hi=2000.0, log=True), y=dict(lo=0.12, hi=2.6, log=True),
         xt=[(0.1, '0.1'), (1, '1'), (10, '10'), (100, '100'), (1000, '1000')], ylab=('<i>ℓ</i><sub>s</sub> / <i>R</i>', 'String Length'), yhi='2.6', ylo='0.12',
         fn=lambda l: l ** -0.25),
    dict(k='c2', n='02', rail='Depth', col='#90c4ec',
         x=dict(lo=0.2, hi=3.0, log=False), y=dict(lo=0.0, hi=5.5, log=False),
         xt=[(0.5, '0.5'), (1, '1'), (1.5, '1.5'), (2, '2'), (2.5, '2.5'), (3, '3')], ylab=('<i>μ</i> / <i>μ</i><sub>0</sub>', 'Energy Scale'), yhi='5.5', ylo='0',
         fn=lambda z: 1 / z),
    dict(k='c3', n='03', rail='Fields', col='#8ff0ea',
         x=dict(lo=1.0, hi=8.0, log=False), y=dict(lo=-6.0, hi=34.0, log=False),
         xt=[(k, str(k)) for k in range(1, 9)], ylab=('<i>m</i>²<i>R</i>²', 'Mass'), yhi='34', ylo='−6',
         fn=lambda d: d * (d - 4)),
    dict(k='c4', n='04', rail='Wilson Loops', col='#e3f1fc',
         x=dict(lo=0.05, hi=400.0, log=True), y=dict(lo=0.0, hi=16.0, log=False),
         xt=[(0.1, '0.1'), (1, '1'), (10, '10'), (100, '100')], ylab=('ln⟨<i>W</i>⟩', 'Circular Loop'), yhi='16', ylo='0',
         fn=lnW),
    dict(k='c5', n='05', rail='Temperature', col='#d8684e',
         x=dict(lo=0.75, hi=3.0, log=False), y=dict(lo=0.0, hi=190.0, log=False),
         xt=[(1, '1'), (1.5, '1.5'), (2, '2'), (2.5, '2.5'), (3, '3')], ylab=('<i>s</i> / <i>N</i>²<i>T</i><sub>0</sub>³', 'Entropy'), yhi='190', ylo='0',
         fn=lambda t: math.pi ** 2 / 2 * t ** 3),
    dict(k='c6', n='06', rail='Entanglement', col='#e6a926',
         x=dict(lo=0.03, hi=1.5, log=False), y=dict(lo=0.0, hi=1.1, log=False),
         xt=[(0.25, '0.25'), (0.5, '0.5'), (0.75, '0.75'), (1, '1'), (1.25, '1.25'), (1.5, '1.5')], ylab=('Δ<i>S</i><sub><i>A</i></sub> / <i>s</i>&#8201;Vol', 'Thermal Share'), yhi='1.1', ylo='0',
         fn=rt6),
]


def X(c, p):
    x = c['x']
    return math.log(p / x['lo']) / math.log(x['hi'] / x['lo']) if x['log'] else (p - x['lo']) / (x['hi'] - x['lo'])


def Pinv(c, s):
    x = c['x']
    return x['lo'] * (x['hi'] / x['lo']) ** s if x['log'] else x['lo'] + (x['hi'] - x['lo']) * s


def Y(c, y):
    q = c['y']
    if q['log']: return math.log(y / q['lo']) / math.log(q['hi'] / q['lo'])
    return (y - q['lo']) / (q['hi'] - q['lo'])


def pts(c, fn, s0=0.0, s1=1.0, n=240, clip=True):
    out = []
    for i in range(n + 1):
        s = s0 + (s1 - s0) * i / n; p = Pinv(c, s); y = Y(c, fn(p))
        if clip and (y > 1.04 or y < -0.04): continue
        out.append((1000 * s, 100 * (1 - y)))
    return out


def d(pp, close_to=None):
    s = 'M' + 'L'.join(f'{x:.1f} {y:.2f}' for x, y in pp)
    if close_to is not None: s += f'L{pp[-1][0]:.1f} {close_to}L{pp[0][0]:.1f} {close_to}Z'
    return s


def hline(c, y): return f'M0 {100 * (1 - Y(c, y)):.2f}H1000'
def vline(c, p): return f'M{1000 * X(c, p):.1f} 0V100'


def lab(c, p, y, html, cls='', dx=0):
    """an HTML label placed at plot coordinates (percent), so that the text is not stretched with the plot"""
    return (f'<span class="f2d-lab {cls}" style="left:{100 * X(c, p) + dx:.2f}%;top:{100 * (1 - Y(c, y)):.2f}%">{html}</span>')


def plot(i):
    c = CH[i]; k = c['k']; out = []; html = []
    G = lambda name, a, b: (f'<linearGradient id="f2d-{k}-{name}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}" stop-opacity=".3"/>'
                            f'<stop offset="1" stop-color="{b}" stop-opacity="0"/></linearGradient>')
    defs = G('a', c['col'], c['col'])
    if k == 'c1':
        out.append(f'<path class="f2d-ref" d="{hline(c, 1.0)}"/>')
        main = pts(c, c['fn'])
        out.append(f'<path class="f2d-area" d="{d(main, 100)}" fill="url(#f2d-{k}-a)"/><path class="f2d-l f2d-l-main" d="{d(main)}"/>')
        html += [lab(c, 0.066, 0.2, 'Gauge Theory<br>Perturbative', 'f2d-lab-zone f2d-lab-r0'), lab(c, 1600, 0.62, 'Classical<br>Gravity', 'f2d-lab-zone f2d-lab-r'),
                 lab(c, 1.0, 1.0, '<i>ℓ</i><sub>s</sub> = <i>R</i>', 'f2d-lab-ref f2d-lab-up')]
    elif k == 'c2':
        out.append(f'<path class="f2d-ref" d="{hline(c, 1.0)}"/><path class="f2d-ref" d="{vline(c, 1.0)}"/>')
        main = pts(c, c['fn'])
        out.append(f'<path class="f2d-area" d="{d(main, 100)}" fill="url(#f2d-{k}-a)"/><path class="f2d-l f2d-l-main" d="{d(main)}"/>')
        html += [lab(c, 0.34, 4.6, 'Ultraviolet · Near The Boundary', 'f2d-lab-zone f2d-lab-r0'), lab(c, 2.93, 2.2, 'Infrared · Deep Inside', 'f2d-lab-zone f2d-lab-r'),
                 lab(c, 1.0, 1.0, '<i>z</i> = <i>z</i><sub>0</sub>', 'f2d-lab-ref f2d-lab-ne')]
    elif k == 'c3':
        a = X(c, 2.0)
        out.append(f'<rect class="f2d-zone f2d-zone-h" x="0" y="0" width="{1000 * a:.1f}" height="100"/>')
        out.append(f'<path class="f2d-ref f2d-ref-bf" d="{hline(c, -4.0)}"/><path class="f2d-ref" d="{hline(c, 0.0)}"/>')
        main = pts(c, c['fn'])
        out.append(f'<path class="f2d-l f2d-l-main" d="{d(main)}"/>')
        for kk in range(2, 9):
            html.append(f'<i class="f2d-pt" style="left:{100 * X(c, kk):.2f}%;top:{100 * (1 - Y(c, kk * (kk - 4))):.2f}%"></i>')
        html += [lab(c, 7.96, -4.0, 'BF Bound · <i>m</i>²<i>R</i>² = −4', 'f2d-lab-ref f2d-lab-l f2d-lab-dn'), lab(c, 7.96, 0.0, 'Massless', 'f2d-lab-ref f2d-lab-l f2d-lab-up'),
                 lab(c, 1.05, 28.0, 'Alternative<br>Quantization', 'f2d-lab-zone f2d-lab-r0'),
                 lab(c, 2.0, -4.0, 'Tr&#8201;<i>X</i>²', 'f2d-lab-pt f2d-lab-dn'), lab(c, 4.0, 0.0, 'Tr&#8201;<i>F</i>² · Dilaton', 'f2d-lab-pt f2d-lab-up'),
                 lab(c, 6.0, 12.0, 'Tr&#8201;<i>X</i><sup><i>k</i></sup> · <i>Δ</i> = <i>k</i>', 'f2d-lab-pt f2d-lab-nw')]
    elif k == 'c4':
        main = pts(c, c['fn'])
        weak = pts(c, lambda l: l / 8, 0, X(c, 60.0))
        strong = pts(c, lambda l: math.sqrt(l) - 0.75 * math.log(l) + 0.5 * math.log(2 / math.pi), X(c, 3.0), 1.0)
        out.append(f'<path class="f2d-area" d="{d(main, 100)}" fill="url(#f2d-{k}-a)"/>')
        out.append(f'<path class="f2d-l f2d-l-weak" d="{d(weak)}"/><path class="f2d-l f2d-l-strong" d="{d(strong)}"/><path class="f2d-l f2d-l-main" d="{d(main)}"/>')
        html += [lab(c, 44.0, 5.6, 'Weak · <i>λ</i>/8', 'f2d-lab-c f2d-lab-weak f2d-lab-l'), lab(c, 380.0, 6.2, 'Strong · √<i>λ</i> − ¾ ln <i>λ</i> + …', 'f2d-lab-c f2d-lab-strong f2d-lab-l')]
    elif k == 'c5':
        free = pts(c, lambda t: 2 * math.pi ** 2 / 3 * t ** 3)
        main = pts(c, c['fn'])
        out.append(f'<path class="f2d-area" d="{d(main, 100)}" fill="url(#f2d-{k}-a)"/>')
        out.append(f'<path class="f2d-l f2d-l-free" d="{d(free)}"/><path class="f2d-l f2d-l-main" d="{d(main)}"/>')
        html += [lab(c, 2.74, 2 * math.pi ** 2 / 3 * 2.74 ** 3, 'Free Gas · <i>λ</i> = 0', 'f2d-lab-c f2d-lab-free f2d-lab-l f2d-lab-up2'),
                 lab(c, 2.97, 82.0, 'Horizon · <i>λ</i> → ∞', 'f2d-lab-c f2d-lab-l'),
                 lab(c, 1.9, 70.0, '× ¾', 'f2d-lab-big')]
    elif k == 'c6':
        out.append(f'<path class="f2d-ref f2d-ref-th" d="{hline(c, 1.0)}"/>')
        main = pts(c, c['fn'])
        out.append(f'<path class="f2d-area" d="{d(main, 100)}" fill="url(#f2d-{k}-a)"/><path class="f2d-l f2d-l-main" d="{d(main)}"/>')
        html += [lab(c, 1.48, 1.0, 'Thermal Entropy · <i>s</i>&#8201;Vol(<i>A</i>)', 'f2d-lab-ref f2d-lab-l f2d-lab-dn'),
                 lab(c, 0.07, 0.62, 'Entanglement<br>Δ<i>S</i> ∝ <i>ℓ</i>²', 'f2d-lab-zone f2d-lab-r0'), lab(c, 1.48, 0.55, 'Volume Law', 'f2d-lab-zone f2d-lab-l')]
    grid = ''.join(f'<i class="f2d-grid" style="top:{100 * (1 - Y(c, gv)):.2f}%"></i>' for gv in GRID[k])
    svg = (f'<svg class="f2d-plot" viewBox="0 0 1000 100" preserveAspectRatio="none" aria-hidden="true"><defs>{defs}</defs>{"".join(out)}</svg>')
    return f'<div class="f2d-pl" data-ch="{i}">{grid}{svg}{"".join(html)}</div>'


GRID = dict(c1=[0.25, 0.5, 2.0], c2=[2, 3, 4, 5], c3=[8, 16, 24, 32], c4=[5, 10, 15], c5=[50, 100, 150], c6=[0.25, 0.5, 0.75])


def ticks(i):
    c = CH[i]
    return (f'<div class="f2d-tks" data-ch="{i}">' + ''.join(f'<span class="f2d-tk" style="left:{100 * X(c, p):.2f}%">{t}</span>' for p, t in c['xt']) + '</div>')


def ylabel(i):
    c = CH[i]; sym, name = c['ylab']
    return (f'<div class="f2d-g" data-ch="{i}"><span class="f2d-g-t">{sym}</span><span class="f2d-g-u">{name}</span>'
            f'<span class="f2d-g-hi">{c["yhi"]}</span><span class="f2d-g-lo">{c["ylo"]}</span></div>')


# browser side: scales only (the functions are re-implemented in ui3.js; the same formulas)
def js_spec():
    return [dict(x=c['x'], y=c['y']) for c in CH]


def js_rt6():
    return dict(S=RT6['S'], lt=[r['lt'] for r in RT6['rows']], q=[round(r['q'], 7) for r in RT6['rows']],
                r=[round(r['r'], 5) for r in RT6['rows']], xs=[r['xs'] for r in RT6['rows']])


if __name__ == '__main__':
    print('ln W at lambda = 4, 100, 400:', [round(lnW(l), 4) for l in (4, 100, 400)])
    print('dominant ladder order at lambda = 1, 16, 100, 400:', [ladder_n(l) for l in (1, 16, 100, 400)])
    print('f weak 0.5, 1:', round(f_weak(0.5), 4), round(f_weak(1), 4), '; f strong 10, 100:', round(f_strong(10), 4), round(f_strong(100), 4))
    print('rt6 at 0.03, 0.5, 1.5:', [round(rt6(x), 4) for x in (0.03, 0.5, 1.5)])
    for i in range(6): print(i, len(plot(i)))
