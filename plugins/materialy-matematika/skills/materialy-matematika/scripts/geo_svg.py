# -*- coding: utf-8 -*-
"""Generátor jednoduchých inline SVG diagramů pro konstrukční úlohy.
Souřadnice se zadávají v "matematických" jednotkách (y nahoru); převod
na SVG (y dolů) obstará třída Canvas. Barvy jdou přes CSS proměnné
šablony (var(--accent) apod.), takže se diagram drží stejné palety.
"""
import math
from geo import Pt, dist

ACCENT = "var(--accent)"
INK = "var(--ink)"
INK_SOFT = "var(--ink-soft)"
LINE = "var(--line-strong)"
OK = "var(--ok)"
WARN = "var(--warn)"
BAD = "var(--bad)"
HI = "var(--hi)"


class Canvas:
    def __init__(self, xmin, xmax, ymin, ymax, w=520, pad=34):
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        sx = (w - 2 * pad) / (xmax - xmin)
        sy = sx  # zachovat poměr stran (žádné zkreslení úhlů)
        h = (ymax - ymin) * sy + 2 * pad
        self.w, self.h, self.pad = w, h, pad
        self.sx, self.sy = sx, sy
        self.els = []

    def X(self, x):
        return self.pad + (x - self.xmin) * self.sx

    def Y(self, y):
        return self.h - self.pad - (y - self.ymin) * self.sy

    # ---- primitivy ----
    def seg(self, A, B, color=INK, w=2, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ""
        self.els.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" '
                         'style="stroke:%s" stroke-width="%s" stroke-linecap="round"%s/>'
                         % (self.X(A.x), self.Y(A.y), self.X(B.x), self.Y(B.y), color, w, d))

    def ray(self, P, direction_deg, length, color=LINE, w=1.6, dash="5,4"):
        rad = math.radians(direction_deg)
        B = Pt(P.x + length * math.cos(rad), P.y + length * math.sin(rad))
        self.seg(P, B, color, w, dash)
        return B

    def line_full(self, P, direction_deg, color=LINE, w=1.6, dash="5,4", ext=20):
        rad = math.radians(direction_deg)
        A = Pt(P.x - ext * math.cos(rad), P.y - ext * math.sin(rad))
        B = Pt(P.x + ext * math.cos(rad), P.y + ext * math.sin(rad))
        self.seg(A, B, color, w, dash)

    def circle(self, S, r, color=HI, w=1.6, dash="5,4", fill="none"):
        self.els.append('<circle cx="%.2f" cy="%.2f" r="%.2f" style="stroke:%s;fill:%s" '
                         'stroke-width="%s"%s/>'
                         % (self.X(S.x), self.Y(S.y), r * self.sx, color, fill, w,
                            (' stroke-dasharray="%s"' % dash) if dash else ""))

    def arc(self, S, r, a0, a1, color=HI, w=1.8, dash=None):
        """Oblouk kružnice k(S;r) od úhlu a0 do a1 (stupně, matematicky proti
        směru hod. ručiček)."""
        p0 = Pt(S.x + r * math.cos(math.radians(a0)), S.y + r * math.sin(math.radians(a0)))
        p1 = Pt(S.x + r * math.cos(math.radians(a1)), S.y + r * math.sin(math.radians(a1)))
        large = 1 if (a1 - a0) % 360 > 180 else 0
        d = ' stroke-dasharray="%s"' % dash if dash else ""
        self.els.append('<path d="M %.2f %.2f A %.2f %.2f 0 %d 0 %.2f %.2f" '
                         'style="stroke:%s;fill:none" stroke-width="%s"%s/>'
                         % (self.X(p0.x), self.Y(p0.y), r * self.sx, r * self.sy,
                            large, self.X(p1.x), self.Y(p1.y), color, w, d))

    def poly(self, pts, color=INK, w=2.6, fill="none"):
        d = "M " + " L ".join("%.2f %.2f" % (self.X(p.x), self.Y(p.y)) for p in pts) + " Z"
        self.els.append('<path d="%s" style="stroke:%s;fill:%s" stroke-width="%s" '
                         'stroke-linejoin="round"/>' % (d, color, fill, w))

    def dot(self, P, color=INK, r=3.6):
        self.els.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s" stroke="white" '
                         'stroke-width="1.4"/>' % (self.X(P.x), self.Y(P.y), r, color))

    def label(self, P, text, dx=8, dy=-8, color=INK, size=15, weight=700, anchor="start"):
        self.els.append('<text x="%.2f" y="%.2f" font-size="%s" font-weight="%s" '
                         'fill="%s" text-anchor="%s" font-family="Inter,Segoe UI,sans-serif">'
                         '%s</text>' % (self.X(P.x) + dx, self.Y(P.y) + dy, size, weight,
                                        color, anchor, text))

    def small(self, x, y, text, color=INK_SOFT, size=12.5, anchor="start"):
        self.els.append('<text x="%.2f" y="%.2f" font-size="%s" fill="%s" '
                         'text-anchor="%s" font-family="Inter,Segoe UI,sans-serif">%s</text>'
                         % (x, y, size, color, anchor, text))

    def angle_mark(self, V, A, B, r=18, color=ACCENT, label=None, label_r=30):
        """Oblouček mezi rameny VA a VB v matematických jednotkách (poloměr
        r v pixelech, ať je značka na obrázku vždy stejně velká)."""
        a0 = math.degrees(math.atan2(A.y - V.y, A.x - V.x))
        a1 = math.degrees(math.atan2(B.y - V.y, B.x - V.x))
        d = (a1 - a0) % 360
        if d > 180:
            a0, a1 = a1, a0
            d = 360 - d
        large = 1 if d > 180 else 0
        cx, cy = self.X(V.x), self.Y(V.y)
        p0 = (cx + r * math.cos(math.radians(-a0)), cy + r * math.sin(math.radians(-a0)))
        p1 = (cx + r * math.cos(math.radians(-a1)), cy + r * math.sin(math.radians(-a1)))
        self.els.append('<path d="M %.2f %.2f A %.2f %.2f 0 %d 1 %.2f %.2f" '
                         'style="stroke:%s;fill:none" stroke-width="1.6"/>'
                         % (p0[0], p0[1], r, r, large, p1[0], p1[1], color))
        if label:
            am = math.radians((a0 + (d if d <= 180 else d) / 2))
            mid = -(a0 + d / 2)
            lx = cx + label_r * math.cos(math.radians(mid))
            ly = cy + label_r * math.sin(math.radians(mid))
            self.els.append('<text x="%.2f" y="%.2f" font-size="14" fill="%s" '
                             'text-anchor="middle" font-family="Inter,Segoe UI,sans-serif">'
                             '%s</text>' % (lx, ly, color, label))

    def right_angle_mark(self, V, A, B, size=12, color=ACCENT):
        """Čtvereček pravého úhlu ve vrcholu V (ramena k A a k B)."""
        ux, uy = A.x - V.x, A.y - V.y
        lu = math.hypot(ux, uy)
        ux, uy = ux / lu, uy / lu
        vx, vy = B.x - V.x, B.y - V.y
        lv = math.hypot(vx, vy)
        vx, vy = vx / lv, vy / lv
        s = size / self.sx
        P1 = Pt(V.x + ux * s, V.y + uy * s)
        P2 = Pt(V.x + ux * s + vx * s, V.y + uy * s + vy * s)
        P3 = Pt(V.x + vx * s, V.y + vy * s)
        d = ("M %.2f %.2f L %.2f %.2f L %.2f %.2f" %
             (self.X(P1.x), self.Y(P1.y), self.X(P2.x), self.Y(P2.y), self.X(P3.x), self.Y(P3.y)))
        self.els.append('<path d="%s" style="stroke:%s;fill:none" stroke-width="1.6"/>' % (d, color))

    def tick(self, A, B, n=1, color=INK, gap=5):
        """Rysky uprostřed úsečky AB (na značení shodných délek)."""
        M = Pt((A.x + B.x) / 2, (A.y + B.y) / 2)
        dx, dy = B.x - A.x, B.y - A.y
        L = math.hypot(dx, dy)
        nx, ny = -dy / L, dx / L  # kolmý směr
        px, py = dx / L, dy / L
        for i in range(n):
            off = (i - (n - 1) / 2) * (gap / self.sx)
            cx, cy = M.x + px * off, M.y + py * off
            x1, y1 = self.X(cx - nx * 0.16), self.Y(cy - ny * 0.16)
            x2, y2 = self.X(cx + nx * 0.16), self.Y(cy + ny * 0.16)
            self.els.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" '
                             'style="stroke:%s" stroke-width="2"/>' % (x1, y1, x2, y2, color))

    def svg(self, maxw=440):
        body = "\n".join(self.els)
        return ('<svg viewBox="0 0 %.2f %.2f" xmlns="http://www.w3.org/2000/svg" role="img" '
                'style="width:100%%;max-width:%dpx;height:auto;display:block;margin:0 auto">\n'
                '%s\n</svg>') % (self.w, self.h, maxw, body)


def fig(canvas, caption=None, maxw=440):
    """Zabalí SVG do rámečku ve stylu šablony (stejný vzhled jako .tw)."""
    cap = ('<div style="text-align:center;font-size:13px;color:var(--ink-soft);'
           'margin-top:10px">%s</div>' % caption) if caption else ""
    return ('<div class="tw" style="padding:16px 14px;text-align:center;'
            'background:var(--bg-card)">%s%s</div>' % (canvas.svg(maxw), cap))
