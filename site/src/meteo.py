import json
DEP=json.load(open('/home/claude/site/src/dep.json'))
VJ=json.dumps(json.load(open('/home/claude/site/src/villes.json')),ensure_ascii=False,separators=(',',':'))
METEO_HTML='''<section id="meteo"><div class="w mt"><div class="mh"><h2>La météo</h2><p id="ph" aria-live="polite">La météo se charge.</p><a class="go" href="@met">Voir toute la météo</a></div>
<div class="mm" id="mm"><picture><source media="(min-width:960px)" srcset="@img/meteo-grand.webp"><img src="@img/meteo.webp" width="591" height="1307" alt="Carte en relief de la Corse"></picture><div id="mv"></div></div>
<div class="mb"><p class="s" id="vd">Prévision du modèle de Météo-France, fournie par Open-Meteo.</p>
<div class="vw"><h3 class="vh">Vigilance</h3><div class="vg" id="vg" hidden></div>
<div id="vo"></div></div></div></div></section>'''
METEO_CSS='''
#meteo{overflow:hidden}
#ph,#cs{font-size:clamp(20px,5.4vw,25px);line-height:1.3;font-weight:600;color:var(--b);margin:12px 0 22px;min-height:2.6em;max-width:26em}
.ch2{display:flex;gap:8px;flex-wrap:wrap}.ch2.p{margin-top:8px}
.ch2 button{min-height:46px;padding:0 17px;border:0;border-radius:99px;background:rgba(163,211,218,.16);color:#fff;font-size:16px;font-weight:700;cursor:pointer}
.ch2 button[aria-pressed=true]{background:#fff;color:var(--p)}.ch2.p button[aria-pressed=true]{background:var(--k)}
.ch2 button:disabled{opacity:.35;cursor:default}
.mm{position:relative;width:min(100%,400px);margin:34px auto 30px;aspect-ratio:350/545}
.mm img{position:absolute;left:11%;top:0;width:auto;height:100%;filter:drop-shadow(0 10px 22px rgba(2,24,27,.55))}
.mm img{width:70.4%;height:auto}
.mv{position:absolute;display:flex;align-items:center;gap:5px;transform:translate(-18px,-50%);white-space:nowrap;text-shadow:0 1px 3px #06262B,0 0 9px #06262B}
.mv.g{flex-direction:row-reverse;transform:translate(calc(-100% + 18px),-50%);text-align:right}
.mv svg{width:36px;height:36px;flex:none;overflow:visible;filter:drop-shadow(0 2px 5px rgba(2,24,27,.6))}
.mv b{display:block;font-size:25px;line-height:1;font-weight:800;letter-spacing:-.045em}.mv span{display:block;font-size:13.5px;line-height:1.15;font-weight:700}
.ms{display:grid;gap:0;margin-bottom:18px}.ms>div{display:grid;grid-template-columns:52px 1fr;gap:14px;align-items:center;padding:16px 0;border-top:1px solid rgba(163,211,218,.28)}
.ms>div:last-child{border-bottom:1px solid rgba(163,211,218,.28)}.ms svg{width:46px;height:46px}.ms h3{font-size:22px}.ms p{color:var(--b)}
.vh{font-size:28px;letter-spacing:-.03em;margin:40px 0 4px}
.vg{display:grid;grid-template-columns:84px 1fr;gap:22px;align-items:center;margin:14px 0 22px}.vg svg{width:84px;height:auto;display:block}.vg b{display:block;font-size:23px;line-height:1.15;letter-spacing:-.02em}.vg p{color:var(--b);margin-top:6px}.vg .s{margin-top:8px}
#vo iframe{display:block;width:302px;height:122px;border:0;border-radius:12px;background:#fff;pointer-events:none;margin-top:14px}
#routes .w.mt{gap:0}#routes .mv.g{display:flex;gap:5px}#routes .mb .l{margin:0 0 26px}#routes .mb h3.vh{margin-top:0;margin-bottom:12px}
@media(min-width:860px){#routes .w.mt{gap:0 60px;align-items:start;grid-template-rows:auto 1fr}#routes .mv.g{gap:7px}.mt{display:grid;grid-template-columns:minmax(0,1fr) 470px;gap:0 60px;align-items:start}.mm{grid-column:2;grid-row:1/3;width:470px;margin:0}.mb{margin-top:34px}.mv svg{width:46px;height:46px}.mv{gap:7px;transform:translate(-23px,-50%)}.mv.g{transform:translate(calc(-100% + 23px),-50%)}.mv b{font-size:33px}.mv span{font-size:16px}}
'''
