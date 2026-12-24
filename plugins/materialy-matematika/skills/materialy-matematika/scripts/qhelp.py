# -*- coding: utf-8 -*-
from ws_svg import blank_lines


def pts(n):
    word = "bod" if n == 1 else ("body" if 2 <= n <= 4 else "bodů")
    return ('<span class="pts">%d %s</span>' % (n, word))


def sp(n):
    return '<span class="sp">(%d b)</span>' % n


def ans(label, w=170, unit=""):
    return ('<div class="ans">%s <span class="blank" style="min-width:%dpx"></span>%s</div>'
            % (label, w, (" " + unit) if unit else ""))


def room(n=3):
    return blank_lines(n, height=28)


def htab(head, rows, maxw=None, cls=""):
    mw = f' style="max-width:{maxw}px"' if maxw else ""
    h = "".join('<th%s>%s</th>' % (' class="c"' if i else '', x) for i, x in enumerate(head))
    b = "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="c"' if i else '', c) for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<div class="tw {cls}"{mw}><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


STYLE = r"""
<style>
.hlav{display:grid;grid-template-columns:2.2fr 1fr 1fr 1fr;gap:10px;margin:0 0 12px}
.hlav div{border-bottom:1px solid var(--line-strong);font-size:13.5px;color:var(--ink-soft);padding:14px 2px 2px}
.pts{float:right;font-size:13px;font-weight:700;color:var(--accent);border:1px solid var(--accent);border-radius:6px;padding:0 8px;margin-left:8px}
.sp{color:var(--accent);font-weight:700;font-size:13px;white-space:nowrap}
.ans{font-size:15px;margin:10px 0 4px;line-height:1.9}
.ans .blank{display:inline-block;border-bottom:1.5px solid var(--ink);height:1.1em;vertical-align:bottom}
.q{margin:12px 0 2px}
.tw.kt td,.tw.kt th{padding:5px 8px;font-size:14px}
.tw.kt td.kb{height:38px;border-left:1px solid var(--line);border-bottom:1px dashed var(--line-strong)}
.stup td,.stup th{padding:4px 10px}
@page{size:A4;margin:10mm 12mm}
@media print{
  header.doc{display:none}
  h2{margin-top:0 !important}
  .hlav div{padding-top:8px}
  .tw.kt td:first-child{white-space:nowrap}
  .tw.kt td.kb{height:28px !important}
  .task{padding:10px 12px;margin:8px 0}
  .tw{margin:6px 0}
  .wrap{font-size:13.5px}
  .task p{margin:3px 0}
  .tw td,.tw th{padding:2px 8px !important;font-size:13px !important}
  .task div[style*="border-bottom:1px dashed"]{height:20px !important}
  .ans{margin:3px 0 1px;line-height:1.5;font-size:13.5px}
  .task div[style*="margin:10px 0"]{margin:4px 0 !important}
  .tw.kt th{padding:3px 6px !important;font-size:11.5px !important}
  .q{margin:6px 0 1px !important}
  .zadani{font-size:15px}
}
</style>
"""
