# -*- coding: utf-8 -*-
"""Sdílená šablona pro HTML materiály — projekt Materiály Matematika."""

CSS = r"""
:root{
  --bg:#ffffff; --bg-soft:#f6f7f9; --bg-card:#ffffff;
  --ink:#15181d; --ink-soft:#5a6270; --ink-faint:#8b93a1;
  --line:#e3e6ec; --line-strong:#c7ccd6;
  --accent:#1f5fbf; --accent-soft:#e8f0fc;
  --ok:#1a7f4b; --ok-soft:#e6f4ec;
  --warn:#b56100; --warn-soft:#fdf0e0;
  --bad:#b3261e; --bad-soft:#fceceb;
  --hi:#6b3fa0; --hi-soft:#f1ebf9;
  --radius:10px;
  --mono:"SFMono-Regular",Consolas,"Liberation Mono",Menlo,monospace;
}
html{color-scheme:light}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{
  margin:0; background:var(--bg); color:var(--ink);
  font-family:"Inter",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  font-size:16.5px; line-height:1.62;
}
.wrap{max-width:860px; margin:0 auto; padding:44px 24px 100px}
.wide{max-width:1040px}

/* ---------- hlavička ---------- */
header.doc{border-bottom:2px solid var(--line-strong); padding-bottom:20px; margin-bottom:34px}
.kicker{font-size:12.5px; letter-spacing:.09em; text-transform:uppercase; color:var(--ink-faint); font-weight:600; margin:0 0 8px}
h1{font-size:30px; line-height:1.2; margin:0 0 10px; letter-spacing:-.015em}
.sub{color:var(--ink-soft); margin:0; font-size:16px}
.meta{display:flex; flex-wrap:wrap; gap:8px; margin-top:16px}
.chip{font-size:12.5px; padding:3px 10px; border-radius:999px; background:var(--bg-soft); border:1px solid var(--line); color:var(--ink-soft); white-space:nowrap}
.chip.a{background:var(--accent-soft); border-color:transparent; color:var(--accent); font-weight:600}

h2{font-size:21px; margin:44px 0 12px; letter-spacing:-.01em; padding-bottom:6px; border-bottom:1px solid var(--line)}
h3{font-size:17px; margin:28px 0 8px}
h4{font-size:15px; margin:20px 0 6px; color:var(--ink-soft); text-transform:uppercase; letter-spacing:.05em; font-weight:700}
p{margin:0 0 14px}
ul,ol{margin:0 0 14px; padding-left:22px}
li{margin:5px 0}
a{color:var(--accent)}
strong{font-weight:650}
hr{border:0; border-top:1px solid var(--line); margin:34px 0}

/* ---------- matematika (LaTeX -> inline SVG nebo MathML) ---------- */
.mm{display:inline-block; line-height:0; vertical-align:baseline; white-space:nowrap}
.mm svg{max-width:100%}
.eq{display:block; text-align:center; margin:20px 0; overflow-x:auto; overflow-y:hidden; line-height:0}
.eq svg{max-width:100%}
.eq.big svg{transform:scale(1.12); transform-origin:center}
math{font-family:"STIX Two Math","Cambria Math","Latin Modern Math",serif; font-size:1.06em}
.mm math{line-height:normal}
.eq math{margin:0 auto; font-size:1.12em; line-height:normal}
.eq.big math{font-size:1.26em}
code{font-family:var(--mono); font-size:.88em; background:var(--bg-soft); padding:1px 5px; border-radius:4px; border:1px solid var(--line)}

/* ---------- boxy ---------- */
.box{border:1px solid var(--line); border-left:4px solid var(--line-strong); background:var(--bg-card); border-radius:0 var(--radius) var(--radius) 0; padding:16px 18px; margin:20px 0}
.box>:first-child{margin-top:0} .box>:last-child{margin-bottom:0}
.box .lbl{font-size:12px; letter-spacing:.08em; text-transform:uppercase; font-weight:700; margin:0 0 8px; display:block}
.box.key{border-left-color:var(--accent); background:var(--accent-soft)} .box.key .lbl{color:var(--accent)}
.box.warnb{border-left-color:var(--warn); background:var(--warn-soft)} .box.warnb .lbl{color:var(--warn)}
.box.trap{border-left-color:var(--bad); background:var(--bad-soft)} .box.trap .lbl{color:var(--bad)}
.box.okb{border-left-color:var(--ok); background:var(--ok-soft)} .box.okb .lbl{color:var(--ok)}
.box.tip{border-left-color:var(--hi); background:var(--hi-soft)} .box.tip .lbl{color:var(--hi)}

/* ---------- tabulky ---------- */
.tw{overflow-x:auto; margin:20px 0; border:1px solid var(--line); border-radius:var(--radius)}
table{border-collapse:collapse; width:100%; font-size:15px; background:var(--bg-card)}
th,td{padding:9px 13px; text-align:left; border-bottom:1px solid var(--line); vertical-align:top}
thead th{background:var(--bg-soft); font-size:12.5px; text-transform:uppercase; letter-spacing:.05em; color:var(--ink-soft); font-weight:700; white-space:nowrap}
tbody tr:last-child td{border-bottom:0}
td.c,th.c{text-align:center}
.tag{display:inline-block; font-size:12px; font-weight:700; padding:2px 8px; border-radius:5px; white-space:nowrap}
.tag.two{background:var(--ok-soft); color:var(--ok)}
.tag.one{background:var(--warn-soft); color:var(--warn)}
.tag.none{background:var(--bad-soft); color:var(--bad)}
.tag.lin{background:var(--hi-soft); color:var(--hi)}

/* ---------- úlohy ---------- */
.task{border:1px solid var(--line); border-radius:var(--radius); padding:16px 18px; margin:16px 0; background:var(--bg-card)}
.task>:first-child{margin-top:0} .task>:last-child{margin-bottom:0}
.tno{display:inline-block; min-width:30px; height:24px; line-height:23px; text-align:center; border-radius:6px;
     background:var(--accent); color:#fff; font-weight:700; font-size:13.5px; padding:0 8px; margin-right:9px}
.tno.b{background:var(--hi)}
.zadani{font-size:16.5px; margin:0 0 4px}
.steps{counter-reset:s; list-style:none; padding-left:0; margin:14px 0}
.steps>li{counter-increment:s; position:relative; padding-left:36px; margin:12px 0}
.steps>li::before{content:counter(s); position:absolute; left:0; top:1px; width:24px; height:24px; line-height:24px;
  text-align:center; border-radius:50%; background:var(--bg-soft); border:1px solid var(--line-strong);
  font-size:12.5px; font-weight:700; color:var(--ink-soft); font-family:var(--mono)}
.vysl{border-top:1px dashed var(--line-strong); margin-top:14px; padding-top:10px; font-size:15.5px}
.vysl b{color:var(--ok)}
details.sol{margin-top:12px; border-top:1px dashed var(--line-strong); padding-top:10px}
details.sol summary{cursor:pointer; font-weight:650; color:var(--accent); font-size:14.5px; list-style:none}
details.sol summary::-webkit-details-marker{display:none}
details.sol summary::before{content:"▸ "; }
details.sol[open] summary::before{content:"▾ "; }

/* ---------- mřížka karet ---------- */
.grid{display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:14px; margin:20px 0}
.card{border:1px solid var(--line); border-radius:var(--radius); padding:15px 16px; background:var(--bg-card)}
.card h3{margin:0 0 4px; font-size:16px}
.card p{margin:0; font-size:14.5px; color:var(--ink-soft)}
.card .fn{font-family:var(--mono); font-size:12px; color:var(--ink-faint); margin-top:8px; display:block}

/* ---------- interaktivní graf ---------- */
.viz{border:1px solid var(--line); border-radius:var(--radius); background:var(--bg-card); padding:16px; margin:24px 0}
.viz h4{margin:0 0 10px; text-transform:none; letter-spacing:0; font-size:16px; color:var(--ink); font-weight:650}
.viz canvas{width:100%; height:auto; display:block; border-radius:6px; touch-action:none}
.ctrl{display:flex; align-items:center; gap:12px; margin-top:12px; flex-wrap:wrap}
.ctrl label{font-size:14px; color:var(--ink-soft); white-space:nowrap}
.ctrl input[type=range]{flex:1; min-width:160px; accent-color:var(--accent)}
.readout{font-family:var(--mono); font-size:13.5px; background:var(--bg-soft); border:1px solid var(--line);
  border-radius:6px; padding:8px 11px; margin-top:11px; line-height:1.85; overflow-x:auto}
.readout b{font-weight:700}
.pills{display:flex; gap:6px; flex-wrap:wrap; margin-top:10px}
.pill{font-size:12.5px; padding:3px 10px; border-radius:6px; border:1px solid var(--line-strong);
  background:var(--bg-soft); color:var(--ink-soft); cursor:pointer; font-family:var(--mono)}
.pill:hover{border-color:var(--accent); color:var(--accent)}

footer.doc{margin-top:64px; padding-top:16px; border-top:1px solid var(--line); font-size:13px; color:var(--ink-faint)}

/* ---------- tisk ---------- */
@media print{
  :root{--bg:#fff;--bg-soft:#f4f4f4;--bg-card:#fff;--ink:#000;--ink-soft:#333;--ink-faint:#555;
        --line:#bbb;--line-strong:#888;--accent:#003d8f;--accent-soft:#eef3fb}
  body{font-size:11pt; line-height:1.45}
  .wrap{padding:0; max-width:100%}
  .noprint{display:none !important}
  h2{margin-top:22px; page-break-after:avoid}
  .task,.box,.viz,.card{page-break-inside:avoid}
  /* rozbalené řešení se tiskne, sbalené ne */
  details.sol:not([open]){display:none}
  .pagebreak{page-break-before:always}
  a{color:#000; text-decoration:none}
  /* patička nesmí přetéct na vlastní prázdnou stránku */
  footer.doc{margin-top:18px; padding-top:8px; page-break-before:avoid}
}
"""

# ---- JS: interaktivní parabola s posuvníkem parametru --------------------
JS = r"""
(function(){
function css(v){return getComputedStyle(document.documentElement).getPropertyValue(v).trim();}
function fmt(v,d){ if(!isFinite(v)) return "—";
  var r=Math.round(v*Math.pow(10,d))/Math.pow(10,d);
  if(Math.abs(r)<1e-9) r=0; return r.toFixed(d).replace(/(\.\d*?)0+$/, "$1").replace(/\.$/, "").replace("-","−")||"0"; }

window.parabola = function(id, cfg){
  var root=document.getElementById(id); if(!root) return;
  var cv=root.querySelector("canvas"), sl=root.querySelector("input[type=range]"),
      out=root.querySelector(".readout"), lab=root.querySelector(".pval");
  var ctx=cv.getContext("2d");
  var xmin=cfg.xmin!==undefined?cfg.xmin:-12, xmax=cfg.xmax!==undefined?cfg.xmax:12,
      ymin=cfg.ymin!==undefined?cfg.ymin:-12, ymax=cfg.ymax!==undefined?cfg.ymax:12;

  function resize(){
    var w=cv.clientWidth||600, h=Math.round(w*(cfg.ratio||0.62)), dpr=window.devicePixelRatio||1;
    cv.width=w*dpr; cv.height=h*dpr; cv.style.height=h+"px"; ctx.setTransform(dpr,0,0,dpr,0,0); draw();
  }
  function X(x){return (x-xmin)/(xmax-xmin)*cv.clientWidth;}
  function Y(y){return cv.clientHeight-(y-ymin)/(ymax-ymin)*cv.clientHeight;}

  function draw(){
    var p=parseFloat(sl.value), C=cfg.coef(p), A=C[0], B=C[1], Cc=C[2];
    var w=cv.clientWidth, h=cv.clientHeight;
    var INK=css("--ink"), FAINT=css("--ink-faint"), LINE=css("--line"),
        ACC=css("--accent"), OK=css("--ok"), BAD=css("--bad"), WARN=css("--warn"), CARD=css("--bg-card");
    ctx.clearRect(0,0,w,h); ctx.fillStyle=CARD; ctx.fillRect(0,0,w,h);

    // mřížka
    ctx.strokeStyle=LINE; ctx.lineWidth=1;
    var stepx=cfg.stepx||2, stepy=cfg.stepy||2;
    for(var gx=Math.ceil(xmin/stepx)*stepx; gx<=xmax; gx+=stepx){ ctx.beginPath(); ctx.moveTo(X(gx),0); ctx.lineTo(X(gx),h); ctx.stroke(); }
    for(var gy=Math.ceil(ymin/stepy)*stepy; gy<=ymax; gy+=stepy){ ctx.beginPath(); ctx.moveTo(0,Y(gy)); ctx.lineTo(w,Y(gy)); ctx.stroke(); }
    // osy
    ctx.strokeStyle=FAINT; ctx.lineWidth=1.6;
    ctx.beginPath(); ctx.moveTo(0,Y(0)); ctx.lineTo(w,Y(0)); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(X(0),0); ctx.lineTo(X(0),h); ctx.stroke();
    ctx.fillStyle=FAINT; ctx.font="12px system-ui,sans-serif";
    ctx.textAlign="center"; ctx.textBaseline="top";
    for(var lx=Math.ceil(xmin/stepx)*stepx; lx<=xmax; lx+=stepx){ if(Math.abs(lx)<1e-9) continue;
      ctx.fillText(String(lx).replace("-","−"), X(lx), Y(0)+4); }
    ctx.textAlign="right"; ctx.textBaseline="middle";
    for(var ly=Math.ceil(ymin/stepy)*stepy; ly<=ymax; ly+=stepy){ if(Math.abs(ly)<1e-9) continue;
      ctx.fillText(String(ly).replace("-","−"), X(0)-5, Y(ly)); }
    ctx.fillText("y", X(0)-5, 9); ctx.textAlign="center"; ctx.fillText("x", w-7, Y(0)+4);

    // křivka
    var D=B*B-4*A*Cc, lin=Math.abs(A)<1e-12;
    ctx.strokeStyle = lin ? css("--hi") : ACC; ctx.lineWidth=2.6; ctx.beginPath();
    var first=true;
    for(var i=0;i<=w;i++){
      var xx=xmin+(xmax-xmin)*i/w, yy=A*xx*xx+B*xx+Cc, py=Y(yy);
      if(py< -3000) py=-3000; if(py>h+3000) py=h+3000;
      if(first){ctx.moveTo(i,py); first=false;} else ctx.lineTo(i,py);
    }
    ctx.stroke();

    // vrchol
    if(!lin){
      var vx=-B/(2*A), vy=A*vx*vx+B*vx+Cc;
      if(vx>xmin&&vx<xmax&&vy>ymin&&vy<ymax){
        ctx.fillStyle=FAINT; ctx.beginPath(); ctx.arc(X(vx),Y(vy),3.4,0,6.3); ctx.fill();
      }
      ctx.strokeStyle=FAINT; ctx.setLineDash([4,4]); ctx.lineWidth=1;
      ctx.beginPath(); ctx.moveTo(X(vx),0); ctx.lineTo(X(vx),h); ctx.stroke(); ctx.setLineDash([]);
    }

    // kořeny
    var roots=[];
    if(lin){ if(Math.abs(B)>1e-12) roots=[-Cc/B]; }
    else if(D>1e-10) roots=[(-B-Math.sqrt(D))/(2*A), (-B+Math.sqrt(D))/(2*A)];
    else if(Math.abs(D)<=1e-10) roots=[-B/(2*A)];
    var rc = lin?css("--hi") : (roots.length===2?OK:(roots.length===1?WARN:BAD));
    roots.forEach(function(r){
      if(r<xmin||r>xmax) return;
      ctx.fillStyle=rc; ctx.strokeStyle=CARD; ctx.lineWidth=2.4;
      ctx.beginPath(); ctx.arc(X(r),Y(0),6.2,0,6.3); ctx.fill(); ctx.stroke();
    });

    // popisek
    var st = lin ? (cfg.linText||"lineární rovnice → 1 kořen")
                 : (D>1e-10?"D > 0 → dva různé kořeny"
                 : (Math.abs(D)<=1e-10?"D = 0 → jeden dvojnásobný kořen":"D < 0 → žádný reálný kořen"));
    ctx.font="600 13.5px system-ui,sans-serif"; ctx.textAlign="left"; ctx.textBaseline="top";
    var tw=ctx.measureText(st).width;
    ctx.fillStyle=CARD; ctx.globalAlpha=.88; ctx.fillRect(8,8,tw+18,25); ctx.globalAlpha=1;
    ctx.fillStyle=rc; ctx.fillText(st,17,15);

    if(lab) lab.textContent=fmt(p,2);
    if(out) out.innerHTML=cfg.readout(p,A,B,Cc,D,roots,fmt);
  }

  sl.addEventListener("input",draw);
  root.querySelectorAll(".pill").forEach(function(b){
    b.addEventListener("click",function(){ sl.value=b.dataset.v; draw(); });
  });
  window.addEventListener("resize",resize);
  resize();
};
})();
"""

# Text patičky; téma ho může přepsat (common.FOOT = "…") nebo doplnit přes foot_extra.
FOOT = 'Materiály Matematika · vytvořeno s Claude'


def page(title, kicker, h1, sub, chips, body, wide=False, foot_extra=""):
    ch = "".join('<span class="chip%s">%s</span>' % (" a" if i == 0 else "", c)
                 for i, c in enumerate(chips))
    return f"""<!DOCTYPE html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>{CSS}</style>
</head>
<body>
<div class="wrap{' wide' if wide else ''}">
<header class="doc">
  <p class="kicker">{kicker}</p>
  <h1>{h1}</h1>
  <p class="sub">{sub}</p>
  <div class="meta">{ch}</div>
</header>
{body}
<footer class="doc">{FOOT}{foot_extra}</footer>
</div>
<script>{JS}</script>
</body>
</html>
"""
