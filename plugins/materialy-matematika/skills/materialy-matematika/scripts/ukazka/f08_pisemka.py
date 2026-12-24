# -*- coding: utf-8 -*-
"""Ukázka písemky: dvě varianty, každá na jedné straně A4."""
from common import page
from pis_style import STYLE, task
from axis_svg import blank
from ulohy import VARIANTY

FILE = "08-pisemka.html"

HLAVA = """<div class="hl"><table>
<tr><td colspan="3"><span class="tema">Rovnice a procenta</span><span class="vaha">V1</span></td><td class="sk">%s</td></tr>
<tr><td><span class="k">Jméno</span></td><td><span class="k">Třída</span></td><td><span class="k">Datum</span></td><td><span class="k">Hodnocení</span></td></tr>
</table></div>
<p class="pok">Čas: 15 minut · bez kalkulačky · celkem 12 bodů. Postup je povinný, samotný výsledek se nehodnotí.</p>"""


def varianta(k, v):
    u1 = task(1, "Řeš rovnici v ℝ a proveď zkoušku.", 4,
              r"\[ %dx - %d = %dx + %d \]" % (v["a"], -v["b"], v["c"], v["d"]), 48)
    u2 = task(2, "Řeš rovnici v ℝ. Řešení vyznač na číselné ose.", 4,
              r"\[ |x - %d| = %d \]" % (v["s"], v["r"]) + blank(), 30)
    u3 = task(3, "Vypočítej cenu po slevě.", 4,
              r"<p>Krém stál %d Kč a obchod ho zlevnil o \(%d\;\%%\). Kolik korun stojí po slevě?</p>"
              % (v["cena"], v["p"]), 36)
    return HLAVA % k + u1 + u2 + u3


TISK = "<style>@page{size:A4;margin:12mm} @media print{header.doc{display:none}}</style>"
BODY = STYLE + TISK + '<div class="pagebreak"></div>'.join(varianta(k, v) for k, v in VARIANTY.items())
HTML = page("Písemka: rovnice a procenta", "Ukázka · písemka", "Rovnice a procenta",
            "Varianty A a B, každá na jedné straně A4.", ["15 minut", "12 bodů"], BODY)
