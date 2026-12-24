# -*- coding: utf-8 -*-
"""Ukázka výkladu pro učitele: jedna hodina, časový plán, otázky do třídy a typické chyby."""
from common import page
from axis_svg import solved
from ulohy import HODINA, abs_rovnice

S, D = HODINA
LO, HI = abs_rovnice(S, D)
PLAN = [(5, "Motivace: teplota"), (10, "Absolutní hodnota jako vzdálenost"), (15, "Rovnice na číselné ose"),
        (10, "Pracovní list, samostatně"), (5, "Shrnutí a domácí úkol")]
assert sum(m for m, _ in PLAN) == 45
RADKY = "".join("<tr><td>%d min</td><td>%s</td></tr>" % r for r in PLAN)
OSA = solved(S, str(S), D, str(D), [(LO, "", str(LO).replace("-", "−")), (HI, "", str(HI))])

BODY = "<style>@page{size:A4;margin:12mm}</style>" + r"""
<div class="box key"><span class="lbl">Cíl hodiny</span><p>Student čte \(|x - a|\) jako vzdálenost čísla \(x\) od čísla \(a\)
a rovnici \(|x - a| = d\) vyřeší na číselné ose.</p></div>
<div class="tw"><table><thead><tr><th>Čas</th><th>Co se děje</th></tr></thead><tbody>%s</tbody></table></div>
<h2>1. Motivace</h2>
<p><strong>Zeptejte se:</strong> Ráno byly %d °C. Do večera se teplota změnila o %d °C. Kolik bylo večer?</p>
<p>Většina třídy řekne %d °C. Počkejte, až někdo najde i druhou možnost, \(%d\) °C.</p>
<h2>2. Vzdálenost na ose</h2>
<p>Stejnou otázku zapíšeme rovnicí \(|x - %d| = %d\): která čísla mají od čísla %d vzdálenost %d?</p>
%s
<p class="vysl"><b>\(K = \{%d;\, %d\}\)</b></p>
<h2>3. Kolik má rovnice řešení</h2>
<div class="tw"><table><thead><tr><th>Vzdálenost</th><th>Počet řešení</th><th>Proč</th></tr></thead><tbody>
<tr><td>\(d &gt; 0\)</td><td><span class="tag two">dvě</span></td><td>jedno vlevo, jedno vpravo od středu</td></tr>
<tr><td>\(d = 0\)</td><td><span class="tag one">jedno</span></td><td>jen samotný střed</td></tr>
<tr><td>\(d &lt; 0\)</td><td><span class="tag none">žádné</span></td><td>vzdálenost nemůže být záporná</td></tr></tbody></table></div>
<div class="box trap"><span class="lbl">Typická chyba</span><p>U \(|x + 2|\) studenti hledají střed v čísle 2.
Přepište to na \(|x - (-2)|\): střed je \(-2\).</p></div>
""" % (RADKY, S, D, HI, LO, S, D, S, D, OSA, LO, HI)
HTML = page("Výklad: absolutní hodnota", "Ukázka · výklad pro učitele", "Absolutní hodnota jako vzdálenost",
            "Jak látku vysvětlit, krok po kroku.", ["Pro učitele", "1. ročník", "45 minut"], BODY)
