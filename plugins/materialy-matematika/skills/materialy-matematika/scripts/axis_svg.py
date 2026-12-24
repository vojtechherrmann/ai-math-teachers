# -*- coding: utf-8 -*-
"""Číselná osa jako inline SVG: prázdná (do zadání) a s vyznačeným řešením (do řešení)."""

W, H = 300, 58
Y = 34


def blank():
    return ('<svg class="ax" viewBox="0 0 %d %d" width="100%%" height="%d" role="img" aria-label="číselná osa">'
            '<line x1="8" y1="%d" x2="%d" y2="%d" stroke="#555" stroke-width="1.4"/>'
            '<path d="M%d %d l-9 -4 v8 z" fill="#555"/>'
            '<text x="%d" y="%d" font-size="13" font-style="italic" fill="#555">x</text></svg>'
            % (W, H, H, Y, W - 10, Y, W - 4, Y, W - 14, Y - 9))


def solved(c, cl, d, dl, roots):
    """c = střed, d = vzdálenost, roots = [(hodnota, latex, popisek)]."""
    return _solved(c, cl, d, dl, roots).replace('width="100%"', 'width="258"', 1)


def _solved(c, cl, d, dl, roots):
    pts = [c] + [r[0] for r in roots]
    lo, hi = min(pts), max(pts)
    span = max(hi - lo, 4.0)
    pad = span * 0.18
    lo, hi = lo - pad, hi + pad
    X = lambda v: 16 + (v - lo) / (hi - lo) * (W - 40)
    s = ['<svg class="ax" viewBox="0 0 %d %d" width="100%%" height="%d" role="img" aria-label="řešení na číselné ose">' % (W, H, H),
         '<line x1="8" y1="%d" x2="%d" y2="%d" stroke="#555" stroke-width="1.4"/>' % (Y, W - 10, Y),
         '<path d="M%d %d l-9 -4 v8 z" fill="#555"/>' % (W - 4, Y),
         '<text x="%d" y="%d" font-size="13" font-style="italic" fill="#555">x</text>' % (W - 14, Y - 9)]
    xc = X(c)
    # oblouky se vzdáleností
    for v, _, _ in roots:
        if abs(v - c) < 1e-12:
            continue
        xr = X(v)
        mid = (xc + xr) / 2
        s.append('<path d="M%.1f %d Q%.1f %d %.1f %d" fill="none" stroke="#1f5fbf" stroke-width="1.3" stroke-dasharray="4 3"/>'
                 % (xc, Y - 3, mid, Y - 30, xr, Y - 3))
        s.append('<text x="%.1f" y="%d" font-size="12" fill="#1f5fbf" text-anchor="middle">%s</text>' % (mid, Y - 17, dl))
    # střed (pokud není zároveň kořen)
    if all(abs(v - c) > 1e-12 for v, _, _ in roots):
        s.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#555" stroke-width="1.6"/>' % (xc, Y - 6, xc, Y + 6))
        s.append('<text x="%.1f" y="%d" font-size="12.5" fill="#555" text-anchor="middle">%s</text>' % (xc, Y + 19, cl))
    for v, _, lab in roots:
        xr = X(v)
        s.append('<circle cx="%.1f" cy="%d" r="4.6" fill="#c0392b"/>' % (xr, Y))
        s.append('<text x="%.1f" y="%d" font-size="12.5" font-weight="700" fill="#c0392b" text-anchor="middle">%s</text>' % (xr, Y + 19, lab))
    s.append("</svg>")
    return "".join(s)
