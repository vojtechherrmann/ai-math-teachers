# -*- coding: utf-8 -*-
"""Doplňkové SVG a HTML pomůcky pro téma Zpracování statistického souboru —
navazuje na stats_svg.py (odtud tally/bar_chart/pie_chart/fig/czint), přidává:
  - koláčový graf s vypsaným středovým úhlem v legendě (pie_chart_deg)
  - prázdný obrys kruhu se středem, pro ruční rýsování (blank_circle)
  - prázdné osy pro sloupcový diagram, pro ruční vynesení měřítka (blank_axes)
  - generickou tabulku četností s prázdnými buňkami k ručnímu vyplnění
    (blank_freq_table) a se stejnou tabulkou už vyplněnou (filled_freq_table)
  - pomocnou (přípravnou) čárkovací tabulku, prázdnou i vyplněnou
"""
import math
from fmt import cz

FONT = "Inter,Segoe UI,sans-serif"
PALETTE = ["var(--accent)", "var(--hi)", "var(--ok)", "var(--warn)", "var(--bad)", "#8a8f99", "#2a9d8f"]


def _fmt_deg(d):
    """Stupně s českou čárkou, bez zbytečných nul (126 ° / 32,5 °)."""
    if abs(d - round(d)) < 1e-9:
        return "%d" % round(d)
    return cz(d, 1)


# ---------------------------------------------------------------------- pie s uhlem
def pie_chart_deg(labels, values, colors=None, w=300, r=112, legend=True):
    """Jako stats_svg.pie_chart, ale legenda navíc uvádí středový úhel."""
    total = sum(values)
    cx = cy = w / 2
    if colors is None:
        colors = PALETTE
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
        pct_txt = cz(pct, 1) if abs(pct - round(pct)) > 0.05 else "%d" % round(pct)
        if angle > 14:
            els.append('<text x="%.1f" y="%.1f" font-size="13" font-weight="700" fill="white" '
                        'text-anchor="middle" font-family="%s">%s %%</text>' % (lx, ly, FONT, pct_txt))
        legend_rows.append((color, lab, pct_txt, _fmt_deg(angle)))
        start = end
    svg = ('<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" role="img" '
           'style="width:100%%;max-width:%dpx;height:auto;display:block;margin:0 auto">%s</svg>'
           % (w, w, w, "".join(els)))
    if not legend:
        return svg
    leg = "".join(
        '<div style="display:flex;align-items:center;gap:7px;font-size:13.5px;margin:3px 0">'
        '<span style="width:11px;height:11px;border-radius:3px;background:%s;flex:0 0 auto"></span>'
        '<span>%s <span style="color:var(--ink-soft)">(%s %% &nbsp;→&nbsp; %s°)</span></span></div>'
        % (c, lab, pct, deg) for c, lab, pct, deg in legend_rows)
    return ('<div style="display:flex;gap:24px;align-items:center;flex-wrap:wrap;justify-content:center">'
            '<div style="flex:0 0 auto;width:%dpx;max-width:44%%">%s</div>'
            '<div>%s</div></div>' % (w, svg, leg))


# ---------------------------------------------------------------------- prazdny kruh
def blank_circle(w=300, r=112, label=None):
    """Obrys kruhu s vyznačeným středem a ryskou nahoře (odkud se měří úhly
    úhloměrem) — k ručnímu narýsování výsečí kruhového diagramu."""
    cx = cy = w / 2
    els = []
    els.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="var(--line-strong)" '
                'stroke-width="1.6"/>' % (cx, cy, r))
    # stred: kricek
    cs = 7
    els.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--ink-soft)" stroke-width="1.4"/>'
                % (cx - cs, cy, cx + cs, cy))
    els.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--ink-soft)" stroke-width="1.4"/>'
                % (cx, cy - cs, cx, cy + cs))
    # ryska nahore = 0 stupnu, odkud se zacina merit (ve smeru hodinovych rucicek)
    els.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--accent)" stroke-width="2"/>'
                % (cx, cy - r, cx, cy - r - 12))
    els.append('<text x="%.1f" y="%.1f" font-size="12" fill="var(--accent)" text-anchor="middle" '
                'font-family="%s">0°</text>' % (cx, cy - r - 16, FONT))
    if label:
        els.append('<text x="%.1f" y="%.1f" font-size="13" font-weight="700" fill="var(--ink)" '
                    'text-anchor="middle" font-family="%s">%s</text>' % (cx, w - 4, FONT, label))
    body = "\n".join(els)
    hh = w if not label else w + 6
    return ('<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" role="img" '
            'style="width:100%%;max-width:%dpx;height:auto;display:block;margin:0 auto">%s</svg>'
            % (w, hh, w, body))


# ---------------------------------------------------------------------- prazdne osy
def blank_axes(n, w=560, h=300, title=None):
    """Prázdné osy pro sloupcový diagram — n prázdných pozic na ose x (jen
    rysky, bez popisků), osa y bez měřítka. Měřítko a popisky si žák doplní
    sám podle postupu v návodu."""
    pad_l, pad_r = 46, 18
    pad_t = 30 if title else 14
    pad_b = 40
    plot_w = w - pad_l - pad_r
    plot_h = h - pad_t - pad_b
    gap = plot_w / n
    els = []
    # osa y
    els.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--line-strong)" stroke-width="1.4"/>'
                % (pad_l, pad_t, pad_l, h - pad_b))
    # sipka nahoru na ose y
    els.append('<path d="M %.1f %.1f l -4 9 l 8 0 Z" fill="var(--line-strong)"/>' % (pad_l, pad_t))
    # osa x
    els.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--line-strong)" stroke-width="1.4"/>'
                % (pad_l, h - pad_b, w - pad_r, h - pad_b))
    els.append('<path d="M %.1f %.1f l -9 -4 l 0 8 Z" fill="var(--line-strong)"/>' % (w - pad_r, h - pad_b))
    # par vodorovnych pomocnych car pro mreku mertika (bez popisku hodnot)
    for t in range(1, 5):
        y = pad_t + plot_h * t / 5
        els.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--line)" stroke-width="1" '
                    'stroke-dasharray="3,4"/>' % (pad_l, y, w - pad_r, y))
    # rysky a prazdne popisky na ose x
    for i in range(n):
        x = pad_l + gap * (i + 0.5)
        els.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--line-strong)" stroke-width="1.4"/>'
                    % (x, h - pad_b, x, h - pad_b + 6))
    ttl = ('<text x="%.1f" y="16" font-size="13" font-weight="700" fill="var(--ink-soft)" '
           'text-anchor="middle" font-family="%s">%s</text>' % (w / 2, FONT, title)) if title else ""
    body = "\n".join(els)
    return ('<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" role="img" '
            'style="width:100%%;max-width:%dpx;height:auto;display:block;margin:0 auto">%s%s</svg>'
            % (w, h, w, ttl, body))


# ---------------------------------------------------------------------- tabulky
def _blank_td(w=64):
    return ('<td style="min-width:%dpx;height:34px;background:'
            'repeating-linear-gradient(var(--bg-card),var(--bg-card));'
            'border-bottom:1px dashed var(--line-strong)"></td>' % w)


def blank_freq_table(col1, row_labels, extra_headers, wide_first=None):
    """Prázdná tabulka četností: první sloupec vyplněný (hodnoty/kategorie),
    zbytek prázdné buňky k ručnímu vyplnění."""
    head = ('<th style="padding:6px 8px">%s</th>' % col1
            + "".join('<th class="c" style="padding:6px 8px">%s</th>' % h for h in extra_headers))
    rows = []
    for lab in row_labels:
        tds = "".join(_blank_td(wide_first if (wide_first and i == 0) else 64)
                      for i in range(len(extra_headers)))
        rows.append('<tr><td style="padding:4px 8px"><strong>%s</strong></td>%s</tr>' % (lab, tds))
    return ('<div class="tw"><table style="font-size:14px"><thead><tr>%s</tr></thead>'
            '<tbody>%s</tbody></table></div>' % (head, "".join(rows)))


def blank_tally_table(col1, row_labels):
    """Pomocná (přípravná) tabulka jen pro čárkování — jeden široký prázdný
    sloupec na kategorii/hodnotu."""
    rows = []
    for lab in row_labels:
        rows.append('<tr><td style="width:110px"><strong>%s</strong></td>'
                    '<td style="height:46px;border-bottom:1px dashed var(--line-strong)"></td></tr>' % lab)
    return ('<div class="tw"><table><thead><tr><th>Hodnota / kategorie</th>'
            '<th>Čárkovací záznam (pracovní)</th></tr></thead><tbody>%s</tbody></table></div>'
            % "".join(rows))


def filled_tally_table(col1, row_labels, freqs):
    from stats_svg import tally
    rows = []
    for lab, f in zip(row_labels, freqs):
        rows.append('<tr><td style="width:110px"><strong>%s</strong></td><td>%s</td></tr>'
                    % (lab, tally(f)))
    return ('<div class="tw"><table><thead><tr><th>Hodnota / kategorie</th>'
            '<th>Čárkovací záznam (pracovní)</th></tr></thead><tbody>%s</tbody></table></div>'
            % "".join(rows))


def raw_pairs_table(pairs, col_labels=("č.", "hodnota", "kategorie"), ncols=4):
    """n zaznamu (poradi, hodnota, kategorie) do ncols sloupcovych bloku vedle
    sebe, pro kompaktni tisk raw dat na jednu stranu. Bunky maji zuzeny padding
    a mensi pismo, aby se i delsi slova (napr. "detektivka") vesla na sirku
    A4 i pri vice sloupcovych blocich vedle sebe."""
    n = len(pairs)
    rows_per_col = -(-n // ncols)
    td_style = 'style="padding:3px 6px"'
    th_style = 'style="padding:5px 6px"'
    head = ('<th class="c" %s>%s</th><th class="c" %s>%s</th><th %s>%s</th>'
            % (th_style, col_labels[0], th_style, col_labels[1], th_style, col_labels[2])) * ncols
    body_rows = []
    for r in range(rows_per_col):
        tds = []
        for c in range(ncols):
            idx = c * rows_per_col + r
            if idx < n:
                v, g = pairs[idx]
                tds.append('<td class="c" %s>%d</td><td class="c" %s>%s</td><td %s>%s</td>'
                          % (td_style, idx + 1, td_style, v, td_style, g))
            else:
                tds.append('<td %s></td><td %s></td><td %s></td>' % (td_style, td_style, td_style))
        body_rows.append('<tr>%s</tr>' % "".join(tds))
    return ('<div class="tw"><table style="font-size:11.5px;table-layout:auto">'
            '<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
            % (head, "".join(body_rows)))


def composition_table(rows, headers=("Nákup č.", "Počet ks", "Složení")):
    """Tabulka zaznamu, kde jedna radka (napr. jeden nakup) muze obsahovat
    VIC ruznych hodnot znaku najednou (napr. smes druhu zakusku) -- na rozdil
    od raw_pairs_table, kde kazda radka nese presne jednu dvojici (hodnota,
    kategorie). rows = seznam (cislo, velikost, popis_slozeni). Jeden sloupec,
    bez deleni do bloku vedle sebe -- popis slozeni bývá delsi text."""
    head = ('<th class="c" style="padding:6px 8px">%s</th>'
            '<th class="c" style="padding:6px 8px">%s</th>'
            '<th style="padding:6px 8px">%s</th>' % headers)
    body = "".join(
        '<tr><td class="c" style="padding:5px 8px">%d</td>'
        '<td class="c" style="padding:5px 8px">%d</td>'
        '<td style="padding:5px 8px">%s</td></tr>' % (num, size, text)
        for num, size, text in rows)
    return ('<div class="tw"><table style="font-size:14px">'
            '<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (head, body))


def blank_lines(n=4, height=30, label=None):
    """n prázdných řádků (tečkovaná spodní linka) - místo na ruční výpočet."""
    rows = "".join('<div style="height:%dpx;border-bottom:1px dashed var(--line-strong)"></div>' % height
                   for _ in range(n))
    lbl = ('<div style="font-size:12px;color:var(--ink-faint);margin-bottom:4px">%s</div>' % label) if label else ""
    return '<div style="margin:10px 0">%s%s</div>' % (lbl, rows)


def filled_freq_table(col1, row_labels, freqs, N, extra_headers=("Čárkovací záznam", "Absolutní četnost",
                                                                   "Relativní četnost", "Středový úhel")):
    from fractions import Fraction as F
    from stats_svg import tally
    head = ('<th style="padding:6px 8px">%s</th>' % col1
            + "".join('<th class="c" style="padding:6px 8px">%s</th>' % h for h in extra_headers))
    rows = []
    for lab, f in zip(row_labels, freqs):
        rel = F(f, N) * 100
        deg = F(f, N) * 360
        rel_txt = cz(float(rel), 1) if rel != int(rel) else "%d" % int(rel)
        rows.append('<tr><td style="padding:4px 8px"><strong>%s</strong></td>'
                    '<td style="padding:4px 6px">%s</td><td class="c" style="padding:4px 6px">%d</td>'
                    '<td class="c" style="padding:4px 6px">%s %%</td>'
                    '<td class="c" style="padding:4px 6px">%s°</td></tr>'
                    % (lab, tally(f), f, rel_txt, _fmt_deg(float(deg))))
    return ('<div class="tw"><table style="font-size:14px"><thead><tr>%s</tr></thead>'
            '<tbody>%s</tbody></table></div>' % (head, "".join(rows)))
