# -*- coding: utf-8 -*-
"""Ukázka k promítnutí: interaktivní graf s posuvníkem. Funkci parabola() má každá stránka z common.page()."""
from common import page

GRAF = r"""
<div class="viz noprint" id="g1"><h4>Pohni parametrem p</h4><canvas></canvas>
<div class="ctrl"><label>p = <b class="pval"></b></label><input type="range" min="-5" max="9" step="0.5" value="0" aria-label="parametr p"></div>
<div class="pills"><button class="pill" type="button" data-v="0">p = 0</button><button class="pill" type="button" data-v="4">p = 4</button>
<button class="pill" type="button" data-v="7">p = 7</button></div><div class="readout"></div></div>
<script>window.addEventListener("load",function(){ parabola("g1",{xmin:-4.6,xmax:8.6,ymin:-9.5,ymax:9.5,
  coef:function(p){return [1,-4,p];},
  readout:function(p,A,B,C,D,r,f){return "D = 16 − 4p = "+f(D,2)+"<br><b>"+(r.length?"K = {"+r.map(function(x){return f(x,2).replace(".",",");}).join("; ")+"}":"K = ∅")+"</b>";}
}); });</script>"""
BODY = r"""<p class="zadani">Kolik řešení má rovnice \(x^2 - 4x + p = 0\)? Nejdřív tipni, pak posuň graf.</p>""" + GRAF + r"""
<div class="box key"><span class="lbl">Otázky do třídy</span><ol><li>Pro které \(p\) se parabola osy jen dotkne?</li>
<li>Co se stane s kořeny, když \(p\) dál roste?</li><li>Jak to poznáš z diskriminantu, bez grafu?</li></ol></div>"""
HTML = page("Motivace: rovnice s parametrem", "Ukázka · k promítnutí", "Kdy rovnice ztratí řešení?",
            "Kvadratická rovnice s parametrem.", ["Pro třídu"], BODY)
