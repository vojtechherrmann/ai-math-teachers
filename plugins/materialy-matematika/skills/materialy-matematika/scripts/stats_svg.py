# -*- coding: utf-8 -*-
"""Generátor jednoduchých inline SVG diagramů pro téma Úvod do statistiky:
sloupcový graf (s volitelně posunutou osou y — pro demonstraci klamavého
grafu), koláčový graf a čárkovací značky (paličkování po pěti).
Barvy jdou přes CSS proměnné šablony (var(--accent) apod.), takže se diagram
drží stejné palety jako zbytek materiálů.
"""
import math

FONT = "Inter,Segoe UI,sans-serif"


def czint(x):
    """Celé číslo s mezerou jako oddělovačem tisíců, česká konvence (31 885)."""
    s = str(int(round(x)))
    neg = s.startswith("-")
    if neg:
        s = s[1:]
    parts = []
    while len(s) > 3:
        parts.insert(0, s[-3:])
        s = s[:-3]
    parts.insert(0, s)
    return ("-" if neg else "") + " ".join(parts)


def fig(svg, caption=None, maxw=560):
    """Zabalí SVG do rámečku ve stylu šablony (stejný vzhled jako .tw)."""
    cap = ('<div style="text-align:center;font-size:13px;color:var(--ink-soft);'
           'margin-top:10px">%s</div>' % caption) if caption else ""
    return ('<div class="tw" style="padding:16px 14px;text-align:center;'
            'background:var(--bg-card)">%s%s</div>' % (svg, cap))


def bar_chart(labels, values, ymin=0, ymax=None, w=560, h=300, unit="",
              color="var(--accent)", title=None, break_axis=False,
              y_ticks=5, value_texts=None, y_tick_fmt=None):
    """Svislý sloupcový graf. ymin != 0 simuluje "oříznutou" osu y —
    schválně, pro demonstraci, jak to zkreslí dojem ze stejných dat."""
    pad_l, pad_r = 60, 18
    pad_t = 34 if title else 18
    pad_b = 42
    n = len(values)
    if ymax is None:
        ymax = max(values) * 1.12
    plot_w = w - pad_l - pad_r
    plot_h = h - pad_t - pad_b
    gap = plot_w / n
    bw = gap * 0.56

    def X(i):
        return pad_l + gap * i + (gap - bw) / 2

    def Y(v):
        return pad_t + plot_h - (v - ymin) / (ymax - ymin) * plot_h

    els = []
    for t in range(y_ticks + 1):
        v = ymin + (ymax - ymin) * t / y_ticks
        y = Y(v)
        els.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--line)" stroke-width="1"/>'
                    % (pad_l, y, w - pad_r, y))
        vt = y_tick_fmt(v) if y_tick_fmt else czint(v)
        els.append('<text x="%.1f" y="%.1f" font-size="12" fill="var(--ink-soft)" text-anchor="end" '
                    'font-family="%s">%s</text>' % (pad_l - 8, y + 4, FONT, vt))
    els.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--line-strong)" stroke-width="1.4"/>'
                % (pad_l, pad_t, pad_l, h - pad_b))
    els.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--line-strong)" stroke-width="1.4"/>'
                % (pad_l, h - pad_b, w - pad_r, h - pad_b))

    for i, (lab, v) in enumerate(zip(labels, values)):
        x, y = X(i), Y(v)
        bh = (h - pad_b) - y
        els.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="3" fill="%s"/>'
                    % (x, y, bw, bh, color))
        vt = value_texts[i] if value_texts else (czint(v) + (" " + unit if unit else ""))
        els.append('<text x="%.1f" y="%.1f" font-size="13" font-weight="700" fill="var(--ink)" '
                    'text-anchor="middle" font-family="%s">%s</text>' % (x + bw / 2, y - 8, FONT, vt))
        els.append('<text x="%.1f" y="%.1f" font-size="12.5" fill="var(--ink-soft)" text-anchor="middle" '
                    'font-family="%s">%s</text>' % (x + bw / 2, h - pad_b + 20, FONT, lab))

    if break_axis:
        bx, by = pad_l, h - pad_b
        els.append('<path d="M %.1f %.1f l 6 -9 l 6 9 l 6 -9 l 6 9" stroke="var(--ink-soft)" '
                    'stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                    % (bx - 8, by - 4))

    ttl = ('<text x="%.1f" y="18" font-size="14" font-weight="700" fill="var(--ink)" '
           'text-anchor="middle" font-family="%s">%s</text>' % (w / 2, FONT, title)) if title else ""
    body = "\n".join(els)
    return ('<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" role="img" '
            'style="width:100%%;max-width:%dpx;height:auto;display:block;margin:0 auto">%s%s</svg>'
            % (w, h, w, ttl, body))


def pie_chart(labels, values, colors=None, w=280, r=108, legend=True):
    total = sum(values)
    cx = cy = w / 2
    if colors is None:
        colors = ["var(--accent)", "var(--hi)", "var(--ok)", "var(--warn)", "var(--bad)", "#8a8f99"]
    els = []
    start = -90.0
    legend_rows = []
    for i, (lab, v) in enumerate(zip(labels, values)):
        frac = v / total
        angle = frac * 360
        end = start + angle
        x1, y1 = cx + r * math.cos(math.radians(start)), cy + r * math.sin(math.radians(start))
        x2, y2 = cx + r * math.cos(math.radians(end)), cy + r * math.sin(math.radians(end))
        large = 1 if angle > 180 else 0
        color = colors[i % len(colors)]
        els.append('<path d="M %.1f %.1f L %.2f %.2f A %.1f %.1f 0 %d 1 %.2f %.2f Z" '
                    'fill="%s" stroke="white" stroke-width="2"/>' % (cx, cy, x1, y1, r, r, large, x2, y2, color))
        mid = math.radians((start + end) / 2)
        lx, ly = cx + r * 0.66 * math.cos(mid), cy + r * 0.66 * math.sin(mid)
        pct = frac * 100
        pct_txt = ("%.0f" % pct) if abs(pct - round(pct)) < 0.05 else ("%.1f" % pct).replace(".", ",")
        if angle > 14:
            els.append('<text x="%.1f" y="%.1f" font-size="13" font-weight="700" fill="white" '
                        'text-anchor="middle" font-family="%s">%s%%</text>' % (lx, ly, FONT, pct_txt))
        legend_rows.append((color, lab, pct_txt))
        start = end
    svg = ('<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" role="img" '
           'style="width:100%%;max-width:%dpx;height:auto;display:block;margin:0 auto">%s</svg>'
           % (w, w, w, "".join(els)))
    if not legend:
        return svg
    leg = "".join(
        '<div style="display:flex;align-items:center;gap:7px;font-size:13.5px;margin:3px 0">'
        '<span style="width:11px;height:11px;border-radius:3px;background:%s;flex:0 0 auto"></span>'
        '<span>%s <span style="color:var(--ink-soft)">(%s %%)</span></span></div>'
        % (c, lab, pct) for c, lab, pct in legend_rows)
    return ('<div style="display:flex;gap:24px;align-items:center;flex-wrap:wrap;justify-content:center">'
            '<div style="flex:0 0 auto;width:%dpx;max-width:44%%">%s</div>'
            '<div>%s</div></div>' % (w, svg, leg))


def _tally_group(k, vh=26, slot=8, stroke=2.4, color="var(--ink)"):
    """Jedna skupina paličkování: k čárek (k = 1..5); u k=5 přibude šikmá
    přeškrtávací čára přes všechny čtyři svislé."""
    n_vert = min(k, 4)
    x0 = 4
    lines = []
    for i in range(n_vert):
        x = x0 + i * slot
        lines.append('<line x1="%.1f" y1="4" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" '
                      'stroke-linecap="round"/>' % (x, x, vh, color, stroke))
    if k >= 5:
        x1, y1 = x0 - 2, vh - 1
        x2, y2 = x0 + slot * 3 + 2, 3
        lines.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" '
                      'stroke-linecap="round"/>' % (x1, y1, x2, y2, color, stroke))
    total_w = slot * 4 + 8
    return ('<svg width="%d" height="%d" viewBox="0 0 %d %d" style="display:inline-block;'
            'vertical-align:middle;margin:0 4px 5px 0">%s</svg>'
            % (total_w, vh + 8, total_w, vh + 8, "".join(lines)))


def tally(n):
    """Čárkovací zápis počtu n jako skupiny po pěti (4 svislé + 1 šikmá)."""
    if n == 0:
        return '<span style="color:var(--ink-faint)">—</span>'
    groups, rem = divmod(n, 5)
    out = [_tally_group(5) for _ in range(groups)]
    if rem:
        out.append(_tally_group(rem))
    return '<span class="tally">%s</span>' % "".join(out)


def money_trick_svg():
    """Ilustrace k 'algebraickému šoku': 30 Kč vs. 60 Kč nakreslené správně
    (jen výška ×2) a nakreslené 'jak to dělá ilustrátor' (šířka i výška ×2,
    tedy plocha ×4)."""
    w, h = 460, 272
    base_y = 190
    els = []

    def rect_block(x, rw, rh, label, sub, subcolor="var(--ink-soft)"):
        y = base_y - rh
        els.append('<rect x="%d" y="%d" width="%d" height="%d" rx="4" fill="var(--accent-soft)" '
                    'stroke="var(--accent)" stroke-width="2"/>' % (x, y, rw, rh))
        els.append('<text x="%d" y="%d" font-size="14" font-weight="700" fill="var(--ink)" '
                    'text-anchor="middle" font-family="%s">%s</text>' % (x + rw / 2, base_y + 20, FONT, label))
        for i, s in enumerate(sub):
            els.append('<text x="%d" y="%d" font-size="12" fill="%s" text-anchor="middle" '
                        'font-family="%s">%s</text>' % (x + rw / 2, base_y + 38 + i * 16, subcolor, FONT, s))

    els.append('<line x1="18" y1="%d" x2="%d" y2="%d" stroke="var(--line-strong)" stroke-width="1.4"/>'
                % (base_y, w - 18, base_y))
    els.append('<text x="352" y="22" font-size="13" font-weight="700" fill="var(--bad)" text-anchor="middle" '
                'font-family="%s">plocha ×4, ne ×2!</text>' % FONT)
    rect_block(30, 62, 60, "30 Kč", ["výchozí částka"])
    rect_block(150, 62, 120, "60 Kč", ["správně:", "jen 2× vyšší sloupec"], "var(--ok)")
    rect_block(290, 124, 120, "60 Kč", ["takhle to nakreslí ilustrátor:", "2× vyšší i 2× širší"], "var(--bad)")
    body = "\n".join(els)
    return ('<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" role="img" '
            'style="width:100%%;max-width:%dpx;height:auto;display:block;margin:0 auto">%s</svg>'
            % (w, h, w, body))
