# -*- coding: utf-8 -*-
"""Ukázka pracovního listu: jedna strana A4 s místem na řešení."""
from common import page
from axis_svg import blank
from qhelp import room
from ulohy import LIST, OBRACENE, TEPLOTA, abs_rovnice

FILE = "10-pracovni-list.html"


def leva(s):
    return "|x|" if s == 0 else "|x %s %d|" % ("-" if s > 0 else "+", abs(s))


ROVNICE = "".join(r'<div class="pl"><p><strong>%s)</strong> \(%s = %d\)</p>%s<p>\(K =\) ______________</p></div>'
                  % ("abcd"[i], leva(s), d, blank()) for i, (s, d) in enumerate(LIST))
STYL = """<style>@page{size:A4;margin:12mm} .dvoj{display:grid;grid-template-columns:1fr 1fr;gap:10px 28px}
.pl p{margin:0 0 4px} .pl svg{max-width:100%;height:auto} .jm{margin:0 0 6px}
@media print{header.doc{padding-bottom:8px;margin-bottom:12px} .task{margin:8px 0;padding:10px 14px} .meta{display:none}}</style>"""
BODY = STYL + r"""
<p class="jm">Jméno: ______________________________ &nbsp; Třída: __________</p>
<div class="task"><p class="zadani"><span class="tno">1</span> Doplň větu.</p>
<p>\(|x - 4| = 3\) znamená: vzdálenost čísla \(x\) od čísla _____ je _____ .</p></div>
<div class="task"><p class="zadani"><span class="tno">2</span> Vyřeš rovnice na číselné ose.</p><div class="dvoj">%s</div></div>
<div class="task"><p class="zadani"><span class="tno">3</span> V poledne byly %d °C. Večer se teplota lišila o %d °C.
Zapiš to rovnicí a najdi obě možnosti.</p>%s</div>
<div class="task"><p class="zadani"><span class="tno b">4</span> Najdi rovnici \(|x - a| = d\), která má řešení \(%d\) a \(%d\).</p>%s</div>
""" % ((ROVNICE,) + TEPLOTA + (room(2),) + tuple(abs_rovnice(*OBRACENE)) + (room(2),))
HTML = page("Pracovní list: absolutní hodnota", "Ukázka · pracovní list", "Absolutní hodnota na číselné ose",
            "Každou rovnici čti jako otázku na vzdálenost.", ["Pro studenty", "10 minut"], BODY)
