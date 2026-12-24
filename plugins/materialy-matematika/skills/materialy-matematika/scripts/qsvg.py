# -*- coding: utf-8 -*-
"""SVG diagramy pro téma Medián, kvartily, decily a percentily.
Barvy přes CSS proměnné šablony."""
from fractions import Fraction as F
from stats_svg import czint, FONT
from fmt import cz

def num(v, d=1):
    v = F(v)
    if v.denominator == 1: return czint(int(v))
    return cz(float(v), d)

def _svg(w, h, body):
    return (f'<svg viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="{FONT}">{body}</svg>')

COL = {"q": "var(--accent)", "m": "var(--bad)", "d": "var(--hi)", "ok": "var(--ok)"}

def sorted_row(values, marks, cell=46, show_rank=True, halves=None):
    """Řada seřazených hodnot v buňkách. marks: (pozice 1-based, popisek, barva)
    pozice celé číslo -> zvýrazní buňku, x.5 -> svislá čára mezi buňkami.
    halves: ((od,do,popisek), ...) složené závorky pod řadou (1-based, včetně)."""
    s = sorted(values); n = len(s)
    pad = 12; w = pad * 2 + cell * n; top = 26 if show_rank else 8
    h = top + cell + (98 if halves else 40)
    el = []
    hl = {int(p): c for p, _, c in marks if F(p).denominator == 1}
    for i, v in enumerate(s):
        x = pad + i * cell
        c = hl.get(i + 1)
        fill = "var(--bg-soft)" if c is None else c
        op = "1" if c is None else "0.16"
        el.append(f'<rect x="{x+1}" y="{top}" width="{cell-2}" height="{cell}" rx="5" '
                  f'fill="{fill}" fill-opacity="{op}" stroke="{c or "var(--line-strong)"}" '
                  f'stroke-width="{2 if c else 1}"/>')
        fs = 15 if len(num(v)) <= 3 else 12
        el.append(f'<text x="{x+cell/2}" y="{top+cell/2+5}" text-anchor="middle" font-size="{fs}" '
                  f'font-weight="600" fill="var(--ink)">{num(v)}</text>')
        if show_rank:
            el.append(f'<text x="{x+cell/2}" y="{top-8}" text-anchor="middle" font-size="11" '
                      f'fill="var(--ink-faint)">{i+1}.</text>')
    for p, lab, c in marks:
        p = F(p)
        cx = pad + (float(p) - 0.5) * cell
        if p.denominator != 1:
            el.append(f'<line x1="{cx}" y1="{top-4}" x2="{cx}" y2="{top+cell+10}" stroke="{c}" stroke-width="3"/>')
        el.append(f'<text x="{cx}" y="{top+cell+28}" text-anchor="middle" font-size="13.5" '
                  f'font-weight="700" fill="{c}">{lab}</text>')
    if halves:
        y0 = top + cell + 44
        for a, b, lab in halves:
            x1 = pad + (a - 1) * cell + 4; x2 = pad + b * cell - 4; xm = (x1 + x2) / 2
            el.append(f'<path d="M{x1},{y0} q0,8 8,8 H{xm-6} l6,7 l6,-7 H{x2-8} q8,0 8,-8" '
                      f'fill="none" stroke="var(--ink-soft)" stroke-width="1.4"/>')
            el.append(f'<text x="{xm}" y="{y0+32}" text-anchor="middle" font-size="12.5" '
                      f'fill="var(--ink-soft)">{lab}</text>')
    return _svg(w, h, "".join(el))


def strip_plot(values, marks, lo, hi, step, w=600, unit="", right_note=None):
    """Body na číselné ose + svislé značky (hodnota, popisek, barva)."""
    pl, pr = 80, 80; h = 130 + 16 * (len(marks) - 1); y = 70
    X = lambda v: pl + (float(v) - lo) / (hi - lo) * (w - pl - pr)
    el = [f'<line x1="{pl}" y1="{y}" x2="{w-pr}" y2="{y}" stroke="var(--ink-soft)" stroke-width="1.5"/>']
    t = lo
    while t <= hi + 1e-9:
        el.append(f'<line x1="{X(t)}" y1="{y-4}" x2="{X(t)}" y2="{y+4}" stroke="var(--ink-soft)"/>'
                  f'<text x="{X(t)}" y="{y+20}" text-anchor="middle" font-size="11.5" fill="var(--ink-faint)">{num(t)}</text>')
        t += step
    cnt = {}
    for v in sorted(values):
        k = cnt.get(v, 0); cnt[v] = k + 1
        el.append(f'<circle cx="{X(v)}" cy="{y-10-k*11}" r="4.6" fill="var(--ink-soft)" fill-opacity=".75"/>')
    for i, (v, lab, c) in enumerate(marks):
        el.append(f'<line x1="{X(v)}" y1="{y-52}" x2="{X(v)}" y2="{y+28}" stroke="{c}" stroke-width="2.4" stroke-dasharray="5 3"/>'
                  f'<line x1="{X(v)}" y1="{y+28}" x2="{X(v)}" y2="{y+32+16*i}" stroke="{c}" stroke-width="1"/>'
                  f'<text x="{X(v)}" y="{y+44+16*i}" text-anchor="{"start" if i % 2 else "end"}" font-size="12.5" font-weight="700" fill="{c}">{lab}</text>')
    if right_note:
        el.append(f'<circle cx="{w-pr+26}" cy="{y-10}" r="4.6" fill="var(--ink-soft)" fill-opacity=".75"/>'
                  f'<text x="{w-pr+26}" y="{y-22}" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink-soft)">{right_note}</text>'
                  f'<text x="{w-pr+12}" y="{y+5}" text-anchor="middle" font-size="16" fill="var(--ink-soft)">⋯</text>')
    if unit:
        el.append(f'<text x="{w-pr}" y="{y+60}" text-anchor="end" font-size="11.5" fill="var(--ink-faint)">{unit}</text>')
    return _svg(w, h, "".join(el))


def cumul_chart(vals, frq, levels, w=560, h=300, xlabel=""):
    """Schodový graf kumulativní relativní četnosti s vodorovnými čarami na úrovních
    levels = [(podíl, popisek, barva)]."""
    N = sum(frq); pl, pr, pt, pb = 52, 18, 16, 44
    n = len(vals); gap = (w - pl - pr) / n
    X = lambda i: pl + gap * i
    Y = lambda p: pt + (h - pt - pb) * (1 - p)
    el = []
    for k in range(0, 11, 2):
        p = k / 10
        el.append(f'<line x1="{pl}" y1="{Y(p)}" x2="{w-pr}" y2="{Y(p)}" stroke="var(--line)"/>'
                  f'<text x="{pl-6}" y="{Y(p)+4}" text-anchor="end" font-size="11" fill="var(--ink-faint)">{k*10} %</text>')
    c = 0
    for i, (v, f) in enumerate(zip(vals, frq)):
        c0 = c; c += f
        bw = gap * 0.62; x = X(i) + (gap - bw) / 2
        el.append(f'<rect x="{x}" y="{Y(c/N)}" width="{bw}" height="{Y(0)-Y(c/N)}" fill="var(--accent)" fill-opacity=".18" stroke="var(--accent)"/>')
        el.append(f'<text x="{X(i)+gap/2}" y="{Y(c/N)-5}" text-anchor="middle" font-size="10.5" fill="var(--ink-soft)">{czint(c)}</text>')
        el.append(f'<text x="{X(i)+gap/2}" y="{Y(0)+16}" text-anchor="middle" font-size="12" fill="var(--ink)">{num(v)}</text>')
    for p, lab, col in levels:
        el.append(f'<line x1="{pl}" y1="{Y(p)}" x2="{w-pr}" y2="{Y(p)}" stroke="{col}" stroke-width="2" stroke-dasharray="6 3"/>'
                  f'<text x="{pl+6}" y="{Y(p)-5}" text-anchor="start" font-size="12" font-weight="700" fill="{col}" '
                  f'paint-order="stroke" stroke="var(--bg-card)" stroke-width="4">{lab}</text>')
    el.append(f'<line x1="{pl}" y1="{Y(0)}" x2="{w-pr}" y2="{Y(0)}" stroke="var(--ink-soft)" stroke-width="1.4"/>')
    if xlabel:
        el.append(f'<text x="{(pl+w-pr)/2}" y="{h-6}" text-anchor="middle" font-size="12" fill="var(--ink-soft)">{xlabel}</text>')
    return _svg(w, h, "".join(el))


# ---------------- ilustrační percentilový graf (výška chlapců) ---------------
PCTS = [(3, -1.881), (10, -1.2816), (25, -0.6745), (50, 0.0), (75, 0.6745), (90, 1.2816), (97, 1.881)]
_AGE = [6, 8, 10, 12, 14, 16, 18]
_P50 = [121, 131, 142, 152, 165, 175, 179]
_SD = [5.0, 5.4, 5.0, 6.6, 7.6, 7.0, 6.8]

def _interp(xs, ys, x):
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            t = (x - xs[i]) / (xs[i + 1] - xs[i]); return ys[i] + t * (ys[i + 1] - ys[i])
    raise ValueError

def height_pct(age, p):
    z = dict(PCTS)[p]; return _interp(_AGE, _P50, age) + z * _interp(_AGE, _SD, age)

def band(age, h):
    """Mezi kterými percentilovými křivkami výška leží."""
    vals = [(p, height_pct(age, p)) for p, _ in PCTS]
    if h < vals[0][1]: return (None, 3)
    for (p1, v1), (p2, v2) in zip(vals, vals[1:]):
        if v1 <= h < v2: return (p1, p2)
    return (97, None)

def growth_chart(points=(), w=620, h=520):
    pl, pr, pt, pb = 50, 46, 14, 40
    a0, a1, h0, h1 = 6, 18, 110, 195
    X = lambda a: pl + (a - a0) / (a1 - a0) * (w - pl - pr)
    Y = lambda v: pt + (h1 - v) / (h1 - h0) * (h - pt - pb)
    el = []
    for v in range(h0, h1 + 1, 5):
        el.append(f'<line x1="{pl}" y1="{Y(v)}" x2="{w-pr}" y2="{Y(v)}" stroke="var(--line)" stroke-opacity="{1 if v % 10 == 0 else .5}"/>')
        if v % 10 == 0: el.append(f'<text x="{pl-6}" y="{Y(v)+4}" text-anchor="end" font-size="11" fill="var(--ink-faint)">{v}</text>')
    for a in range(a0, a1 + 1):
        el.append(f'<line x1="{X(a)}" y1="{pt}" x2="{X(a)}" y2="{Y(h0)}" stroke="var(--line)" stroke-opacity=".6"/>'
                  f'<text x="{X(a)}" y="{Y(h0)+16}" text-anchor="middle" font-size="11" fill="var(--ink-faint)">{a}</text>')
    for p, _ in PCTS:
        pts = " ".join(f"{X(a/4):.1f},{Y(height_pct(a/4, p)):.1f}" for a in range(a0 * 4, a1 * 4 + 1))
        col = "var(--bad)" if p in (3, 97) else ("var(--accent)" if p == 50 else "var(--ink-soft)")
        sw = 2.4 if p == 50 else 1.5
        el.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{sw}"/>'
                  f'<text x="{X(a1)+5}" y="{Y(height_pct(a1, p))+4}" font-size="11" font-weight="600" fill="{col}">{p}.</text>')
    for a, v, lab in points:
        el.append(f'<circle cx="{X(a)}" cy="{Y(v)}" r="5.5" fill="var(--hi)" stroke="#fff" stroke-width="1.5"/>'
                  f'<text x="{X(a)+8}" y="{Y(v)-8}" font-size="12.5" font-weight="700" fill="var(--hi)">{lab}</text>')
    el.append(f'<text x="{(pl+w-pr)/2}" y="{h-6}" text-anchor="middle" font-size="12" fill="var(--ink-soft)">věk (roky)</text>'
              f'<text x="14" y="{(pt+h-pb)/2}" text-anchor="middle" font-size="12" fill="var(--ink-soft)" '
              f'transform="rotate(-90 14 {(pt+h-pb)/2})">výška (cm)</text>')
    return _svg(w, h, "".join(el))

if __name__ == "__main__":
    for a, v in [(10, 150), (12, 140), (14, 180), (16, 175), (8, 120)]:
        print(a, v, band(a, v), [round(height_pct(a, p), 1) for p, _ in PCTS])
