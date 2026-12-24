# -*- coding: utf-8 -*-
"""Ukázka řešení písemky s bodováním po krocích a stupnicí."""
from common import page
from axis_svg import solved
from ulohy import VARIANTY, reseni

FILE = "09-reseni-pisemky.html"


def varianta(k, v):
    r = reseni(v)
    lo, hi = r["koreny"]
    return r"""<h2>Varianta %s</h2>
<div class="task"><p class="zadani"><span class="tno">1</span> \(%dx - %d = %dx + %d\)</p>
<ol class="steps"><li>Neznámou převedeme doleva, čísla doprava: \(%dx = %d\). <strong>2 b</strong></li>
<li>Vydělíme číslem %d: \(x = %s\). <strong>1 b</strong></li>
<li>Zkouška: \(L = P = %s\). <strong>1 b</strong></li></ol><p class="vysl"><b>\(K = \{%s\}\)</b></p></div>
<div class="task"><p class="zadani"><span class="tno">2</span> \(|x - %d| = %d\)</p>
<ol class="steps"><li>Hledáme čísla, která mají od čísla %d vzdálenost %d. <strong>1 b</strong></li>
<li>\(x_1 = %d,\; x_2 = %d\). <strong>2 b</strong></li><li>Vyznačení na ose. <strong>1 b</strong></li></ol>
%s<p class="vysl"><b>\(K = \{%d;\, %d\}\)</b></p></div>
<div class="task"><p class="zadani"><span class="tno">3</span> Cena %d Kč, sleva %d %%</p>
<ol class="steps"><li>Sleva: \(%d \cdot \frac{%d}{100} = %s\) Kč. <strong>2 b</strong></li>
<li>Cena po slevě: \(%d - %s = %s\) Kč. <strong>2 b</strong></li></ol><p class="vysl"><b>Krém stojí %s Kč.</b></p></div>""" % (
        k, v["a"], -v["b"], v["c"], v["d"], v["a"] - v["c"], v["d"] - v["b"], v["a"] - v["c"], r["x"],
        v["a"] * r["x"] + v["b"], r["x"], v["s"], v["r"], v["s"], v["r"], lo, hi,
        solved(v["s"], str(v["s"]), v["r"], str(v["r"]), [(lo, "", str(lo).replace("-", "−")), (hi, "", str(hi))]),
        lo, hi, v["cena"], v["p"], v["cena"], v["p"], r["sleva"], v["cena"], r["sleva"], r["po"], r["po"])


STUPNICE = """<h2>Stupnice</h2><div class="tw"><table><thead><tr><th>Známka</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr></thead>
<tbody><tr><td>Body z 12</td><td>11–12</td><td>9–10</td><td>6–8</td><td>4–5</td><td>0–3</td></tr></tbody></table></div>"""
BODY = "<style>@page{size:A4;margin:12mm}</style>" + "".join(varianta(k, v) for k, v in VARIANTY.items()) + STUPNICE
HTML = page("Řešení písemky: rovnice a procenta", "Ukázka · řešení pro učitele", "Řešení písemky",
            "Postup, bodování po krocích a stupnice.", ["Pro učitele", "12 bodů"], BODY)
