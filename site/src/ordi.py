# Mise en page pour ordinateur (960 px et plus). Le téléphone n'est pas touché.
def ordi(b):
    def r(a,c):
        nonlocal b; assert b.count(a)==1,(a[:60],b.count(a)); b=b.replace(a,c)
    r('<img src="img/boules.jpg" alt','<img src="@img/boules.jpg" srcset="@img/boules.jpg 1700w, @img/boules-grand.webp 2600w" sizes="100vw" alt')
    r('<section id="commune"><div class="w"><h2>','<section id="commune"><div class="w"><div class="cc"><h2>')
    r('des 10 dernières années (Insee).</p>','des 10 dernières années (Insee).</p></div>')
    r('<div class="cmp" id="cmp">','<div class="cw"><div class="cmp" id="cmp">')
    r('aria-label="Comparer Ajaccio en 1951 et en 2024"></div>','aria-label="Comparer Ajaccio en 1951 et en 2024"></div>\n<div class="ct">')
    r('Photos aériennes : IGN. Population : Insee.</p>','Photos aériennes : IGN. Population : Insee.</p></div></div>')
    b=b.replace('src="img/','src="@img/')
    return b
ORDI_CSS='''
.mn .s+.s{margin-top:8px}.mn{margin-top:20px}.mi{position:absolute;inset:0}
@media(hover:hover){.go{transition:background .15s}.go:hover{background:#FF8576}.ch2 button{transition:background .15s}.ch2 button:not([aria-pressed=true]):not(:disabled):hover{background:rgba(163,211,218,.3)}
nav a{text-decoration:underline transparent 2px;text-underline-offset:7px;transition:text-decoration-color .15s}nav a:hover{text-decoration-color:var(--k)}}
@media(min-width:960px){
html{scroll-padding-top:78px}
body{font-size:18px}
.w{max-width:1320px;padding:0 48px}
section{padding:96px 0}
h2{font-size:60px}
.s,.ex,figcaption{font-size:15px}
header .w{height:76px}.logo{font-size:36px}header nav{gap:36px}header nav a{font-size:18px}
#une{min-height:min(86svh,860px)}
#une img{height:100%;object-position:50% 100%}
#une::after{background:linear-gradient(0deg,#0A3439,rgba(10,52,57,.34) 26%,rgba(10,52,57,0) 56%),linear-gradient(90deg,rgba(10,52,57,.92),rgba(10,52,57,.72) 34%,rgba(10,52,57,0) 72%)}
#une .w{padding-bottom:64px}
#une h1{font-size:clamp(68px,5.9vw,96px);max-width:9em}
#une p{font-size:24px;margin:20px 0 28px;max-width:26em}
.go{min-height:56px;padding:0 30px;font-size:18px}
#ph,#cs{font-size:30px;line-height:1.25;margin:16px 0 34px;min-height:0;max-width:20em}

/* route : carte rapprochée sur la montagne */
#routes{padding-bottom:72px}
#routes .w.mt,.mt{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0 80px;align-items:start}
#routes .w.mt{grid-template-rows:auto auto 1fr}
#routes .mh{grid-area:1/1;padding-top:26px}#routes .mb{grid-area:2/1;margin-top:0}#routes .mn{grid-area:3/1;margin-top:32px;max-width:34em}
#routes .mm{grid-area:1/2/4/3;width:100%;height:540px;aspect-ratio:auto;overflow:hidden;-webkit-mask-image:linear-gradient(transparent,#000 16%,#000 84%,transparent);mask-image:linear-gradient(transparent,#000 16%,#000 84%,transparent)}
#routes .mi{inset:auto;left:0;width:100%;aspect-ratio:350/545;top:50%;transform:translateY(-58%)}
#routes .tr{grid-area:4/1/5/3;margin-top:48px}.tr iframe{height:min(74vh,680px)}
#routes .mv b{font-size:40px}#routes .mv span{font-size:18px}#routes .mv svg{width:54px;height:54px}

/* meteo : la vigilance prend toute la largeur sous la carte */
#meteo .mt{grid-template-columns:minmax(0,1fr) 520px;grid-template-rows:auto 1fr}
#meteo .vw{display:block;margin-top:40px;padding-top:36px}#meteo .vg{margin:18px 0 26px}
#meteo .mm{width:520px;grid-row:1/3}.mb{margin-top:40px}
.ms>div{padding:22px 0;grid-template-columns:64px 1fr;gap:20px}.ms svg{width:56px;height:56px}.ms h3{font-size:26px}.ms p{font-size:19px}
.vw{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px 80px;align-items:center;margin-top:56px;padding-top:44px;border-top:1px solid rgba(163,211,218,.28)}
.vw .vh{grid-column:1/-1;font-size:38px;margin:0}
.vg{grid-template-columns:104px 1fr;gap:32px;margin:10px 0 0}.vg svg{width:104px}.vg b{font-size:30px}.vg p{font-size:20px}.vg .s{font-size:15px}
#vo{align-self:center}

/* communes : chiffres à gauche, recherche et carte à droite */
#commune .w{display:grid;grid-template-columns:minmax(0,1fr) 440px;gap:64px 80px;align-items:start}
#commune .c{font-size:clamp(120px,11.4vw,168px)}
#commune .cc>p:not(.s){font-size:20px}
.ch{margin:0;align-self:end;max-width:none}
.f{display:contents}#k{max-width:none;width:380px;margin:0 auto}
#n{font-size:52px}#h{font-size:128px}#r{font-size:22px}.h{height:320px;--hb:256px;font-size:16px}.h div{font-size:16px}
#cp{margin-top:26px}#k path{transition:fill .12s}

/* décryptages : la photo et son texte côte à côte */
.cw{display:grid;grid-template-columns:minmax(0,1.75fr) minmax(0,1fr);gap:0 56px;align-items:center;margin:34px 0 56px}
.cmp{margin:0;aspect-ratio:3/2;max-height:none}
.ct h3{font-size:42px!important}.ct p:not(.s){font-size:20px;margin:16px 0 14px!important}.ct .s{margin:0!important}
.d{gap:56px}.d h3{font-size:28px}

/* brèves sur 2 colonnes */
.br{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 80px;margin-top:26px!important}
.br li{grid-template-columns:104px 1fr;padding:28px 0}.br h3{font-size:24px}.br time{font-size:21px}
footer{padding:64px 0 72px}

/* article */
.art .ph img{height:min(58svh,600px)}
.art{--h:76px}.art .tx{max-width:1320px;padding:0 48px;font-size:20px;line-height:1.6}.art .tx.te{padding-top:60px}.art h1{margin-bottom:34px}.te{display:grid;grid-template-columns:minmax(0,1fr) 640px;grid-template-rows:auto auto 1fr;gap:0 96px}.te h1{grid-column:1/-1}.art .chapo{font-size:24px;line-height:1.45;margin:0 0 22px;padding-top:12px}.te .es{grid-area:2/2/4/3;margin:0}.te .dt{grid-area:3/1}.art .te{padding-top:56px}.art>.tx:last-child{padding-bottom:96px}
.art h1{font-size:80px}.es li{font-size:24px;padding:16px 0}.art h2{font-size:46px;margin-top:88px}
.art .hs h2{margin-bottom:36px}.sc{max-width:1320px;padding:0 48px;display:grid;grid-template-columns:minmax(0,1fr) 640px;gap:0 96px}
.bl{display:grid;grid-template-columns:minmax(0,1fr) 640px;grid-template-rows:auto 1fr;gap:0 96px}.bl>.ba{grid-area:1/1}.bl>.bb{grid-area:2/1}.bl>figure,.bl>.q{grid-area:1/2/3/3;align-self:center;margin:0}.art .bl:has(>.ba>h2){margin-top:104px}.art .bl h2{margin-top:0}.art .b3{margin-top:56px}.art .b3 .ba h3{margin-top:0}.du{display:grid;grid-template-columns:minmax(0,1fr) 640px;gap:0 96px}.art .bl .q li:last-child{margin-bottom:0}.art .bl+.tx:last-child .fin{margin-top:72px}.gr{grid-column:2;grid-row:1;align-self:start;top:calc((100svh - 470px)/2 + 20px);padding:0}.gr::after{display:none}.ets{grid-column:1;grid-row:1}.et{min-height:72svh}.et p{font-size:30px}.et:last-child{min-height:72svh}.gl span{font-size:22px}
.bar div{grid-template-columns:210px minmax(0,1fr);font-size:18px}
.cm{display:grid;grid-template-columns:minmax(0,1fr) 640px;gap:0 96px;align-items:center}.art .cm{margin-top:104px}.cm h2{margin-top:0}.map{margin:0}.art .map svg{width:450px}.map ul{justify-content:center}.map figcaption{text-align:center}
.ml{padding:72px 20px 96px}
}
@media(min-width:960px) and (max-width:1180px){.w{padding:0 32px}.art .tx,.sc{padding:0 32px}.sc,.bl,.cm,.du,.te{grid-template-columns:minmax(0,1fr) 460px;gap:0 48px}.art .map svg{width:360px}#meteo .mt{grid-template-columns:minmax(0,1fr) 420px;gap:0 40px}#meteo .mm{width:420px}#commune .w{grid-template-columns:minmax(0,1fr) 340px;gap:56px 48px}#k{width:320px}.cw,.d{gap:0 36px}.ct h3{font-size:32px!important}.vw{gap:8px 40px}#routes .w.mt{gap:0 40px}.br{gap:0 48px}.br li{grid-template-columns:84px 1fr}}
'''
