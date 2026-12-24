# -*- coding: utf-8 -*-
"""Styl a funkce task() pro písemky (převzato z Opakování — procenta a promile, f06_pisemka.py)."""
STYLE = r"""<style>
.hl{border:2px solid var(--ink); border-radius:8px; margin:0 0 18px; overflow:hidden}
.hl table{font-size:15px}
.hl td{border-bottom:1px solid var(--line-strong); border-right:1px solid var(--line-strong); padding:6px 10px; height:44px; vertical-align:top}
.hl td:last-child{border-right:0}
.hl tr:last-child td{border-bottom:0}
.hl .k{font-size:11px; letter-spacing:.07em; text-transform:uppercase; color:var(--ink-soft); font-weight:700; display:block}
.hl .tema{font-size:21px; font-weight:750; line-height:1.15}
.hl .vaha{display:inline-block; font-size:15px; font-weight:800; border:2px solid var(--ink); border-radius:5px; padding:0 6px; margin-left:10px; vertical-align:3px; line-height:1.35}
.hl .sk{font-size:21px; font-weight:800; text-align:center; width:110px; background:var(--accent-soft); color:var(--accent)}
.pok{font-size:13.5px; color:var(--ink-soft); margin:0 0 14px}
.task .body{margin:4px 0 0}
.task ol.ot{margin:6px 0 0; padding-left:22px} .task ol.ot li{margin:2px 0}
.pts{float:right; font-size:12.5px; color:var(--ink-soft); font-weight:600; border:1px solid var(--line-strong); border-radius:5px; padding:0 7px; margin-left:8px}
.misto{border:1px dashed var(--line-strong); border-radius:6px; margin-top:10px;
  background-image:linear-gradient(var(--line) 1px, transparent 1px); background-size:100% 9mm}
.u1{display:grid; grid-template-columns:1fr 1fr; gap:10px 14px; margin-top:8px}
.u1 .c{border:1px dashed var(--line-strong); border-radius:6px; padding:6px 10px; min-height:34mm}
.u1 .c b{color:var(--ink-soft)}
.vtitle{font-size:13px; letter-spacing:.08em; text-transform:uppercase; color:var(--ink-faint); font-weight:700; margin:0 0 6px}
@media print{
  body{font-size:11pt}
  .hl td{height:12mm}
  .task{padding:8px 12px; margin:8px 0}
  .u1 .c{min-height:38mm}
  footer.doc{display:none}
}
</style>"""


def task(no, title, pts, body, space_mm):
    sp = '<div class="misto" style="height:%dmm"></div>' % space_mm if space_mm else ""
    return (r'<div class="task"><p class="zadani"><span class="pts">%d b.</span><span class="tno">%d</span> <strong>%s</strong></p>'
            r'<div class="body">%s</div>%s</div>' % (pts, no, title, body, sp))
