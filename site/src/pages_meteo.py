# lieux-dits qui ont une météo mais pas de page de commune : lien vers leur commune
_LDIT={'macinaggio':('rogliano','Rogliano'),'moriani-plage':('san-nicolao','San-Nicolao'),'haut-asco':('asco','Asco'),'solenzara':('sari-solenzara','Sari-Solenzara'),'porto':('ota','Ota'),'porticcio':('grosseto-prugna','Grosseto-Prugna'),'vizzavona':('vivario','Vivario'),'bavella':('zonza','Zonza')}
# Page /meteo/ et une page par commune (360) + 8 lieux connus
import json,math
MA=json.load(open(R+'src/mairies.json')); VI=json.load(open(R+'src/villes.json'))
PLUS=[('Porticcio','porticcio',41.885,8.786),('Porto','porto',42.265,8.694),('Solenzara','solenzara',41.857,9.398),('Moriani-Plage','moriani-plage',42.375,9.527),('Vizzavona','vizzavona',42.128,9.133),('Haut-Asco','haut-asco',42.403,8.922),('Macinaggio','macinaggio',42.959,9.452),('Bavella','bavella',41.796,9.225)]
PAGES=sorted([(a,s,la,lo) for _,_,a,s,la,lo in MA]+PLUS,key=lambda p:p[1]); assert len({p[1] for p in PAGES})==368
COTE={'Macinaghju','Bastia','Calvi','Portu','Aleria','Aiacciu','Prupià','Portivechju','Bunifaziu'}
LIEUX=[[*v[:7],int(v[0] in COTE)] for v in VI]+[[n,n,la,lo,None,None,0,c] for n,la,lo,c in (('à Saint-Florent',42.681,9.303,1),('à L’Île-Rousse',42.637,8.938,1),('à Cargèse',42.135,8.595,1),('à Porticcio',41.885,8.786,1),('à Solenzara',41.857,9.398,1),('à Moriani-Plage',42.375,9.527,1),('à Vizzavona',42.128,9.133,0),('à Calacuccia',42.336,9.016,0),('à Sartène',41.621,8.972,0),('à Évisa',42.254,8.804,0))]
js_=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
def rempl(s,**k):
    for a,b in k.items(): assert '__'+a+'__' in s,a; s=s.replace('__'+a+'__',b)
    return s
OUTILS=open(R+'src/js/outils.js').read(); TEMPS=rempl(open(R+'src/js/temps.js').read(),DEP=js_(json.load(open(R+'src/dep.json'))))
import numpy as np
A_=np.polyfit([v[5] for v in VI],[v[2] for v in VI],1); B_=np.polyfit([v[4] for v in VI],[v[3] for v in VI],1)
METEO_PAGE_JS=rempl(open(R+'src/js/meteo.js').read(),LIEUX=js_(LIEUX),LA0=f'{A_[1]:.5f}',LA1=f'({A_[0]:.7f})',LO0=f'{B_[1]:.5f}',LO1=f'{B_[0]:.7f}')
CHERCHE='''<div class="ch"><label for="q">Ta commune</label><div class="cq"><input id="q" type="text" autocomplete="off" spellcheck="false" placeholder="Par exemple Sartène" role="combobox" aria-expanded="false" aria-controls="o"><div id="o" hidden></div></div><button class="go b" id="gp" type="button">Autour de moi</button></div>'''
PLAY='<button id="pl" type="button" aria-label="Lancer l’animation"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="a" d="M8 5.500v13l11-6.500Z"/><path class="b" d="M7.500 5.500h3.500v13H7.500zM13.500 5.500H17v13h-3.500z"/></svg></button>'
CARTE=f'''<section id="mt1"><div class="w mt"><div class="mh"><h1>La météo en Corse</h1><p id="ph" aria-live="polite">La météo se charge.</p><p class="mes" id="me" aria-live="polite" hidden></p></div>
<div class="mz" id="mz"><div class="mm" id="mm"><picture><source media="(min-width:960px)" srcset="@img/meteo-grand.webp"><img src="@img/meteo.webp" width="591" height="1307" alt="Carte en relief de la Corse"></picture><canvas id="vt" aria-hidden="true"></canvas><div id="mv"></div></div>
<div class="cu">{PLAY}<div class="cz"><output id="hl" for="sl"></output><input id="sl" type="range" min="0" max="95" step="1" aria-label="Choisir l’heure"><div id="jj" role="group" aria-label="Choisir le jour"></div></div></div></div>
<div class="mb">{CHERCHE}<div class="ms" id="ms"></div></div></div></section>
<section id="ou"><div class="w"><h2 id="ot">Où aller aujourd’hui</h2><ul class="ol" id="ol"></ul></div></section>
<section id="vi"><div class="w"><div class="vw"><h2 class="vh">Vigilance</h2><div class="vg" id="vg" hidden></div><div id="vo"></div></div></div></section>
'''
SRC='<p class="s">Prévisions des modèles de Météo-France, fournies par Open-Meteo et mises à jour plusieurs fois par jour. Mesures des aéroports, toutes les 30 minutes. La fiabilité baisse avec les jours. La nuit et au petit matin, il peut faire jusqu’à 5 ou 6° de moins que prévu dans les vallées et les plaines, comme à Corte.</p>'
def par_lettre():
    L={}
    for p in PAGES: L.setdefault(p[1][0].upper(),[]).append(p)
    return ''.join(f'<div><b>{k}</b><p>'+' '.join(f'<a href="/meteo/{s}/">{n}</a>' for n,s,_,_ in v)+'</p></div>' for k,v in L.items())
LISTE=f'<section id="tc"><div class="w"><details><summary>Toutes les communes</summary><div class="lc">{par_lettre()}</div></details>{SRC}</div></section>'
def voisins(p,k=6): return sorted((x for x in PAGES if x[1]!=p[1]),key=lambda x:math.hypot(x[2]-p[2],(x[3]-p[3])*.74))[:k]
def commune(p):
    n,s,la,lo=p; v=voisins(p)
    return f'''<section id="c1"><div class="w"><a class="ret" href="/meteo/">Toute la Corse</a><h1>Météo à {n}</h1><div class="nw"><span id="ni"></span><b id="nt"></b><p id="np" aria-live="polite">La météo se charge.</p></div></div>
<div id="fr" tabindex="0" role="group" aria-label="Heure par heure, à faire défiler"></div>
<div class="w"><p class="s" id="fl"></p></div></section>
<section id="c2"><div class="w c2"><div><h2>Jour par jour</h2><ul id="jh"></ul></div><div class="cd"><div class="ms" id="ms"></div>
<p class="bt" style="margin-bottom:26px"><a class="go b" href="/communes/{_LDIT.get(s,(s,n))[0]}/">La page {"d’" if _LDIT.get(s,(s,n))[1][0] in "AEIOUYÉÈÎ" else "de "}{_LDIT.get(s,(s,n))[1]}</a></p><h2 class="vh">Juste à côté</h2><p class="lv">{' '.join(f'<a href="/meteo/{b}/">{a}</a>' for a,b,_,_ in v)}</p>{CHERCHE.replace('Ta commune','Une autre commune')}
<p class="s"><span id="al2"></span>Modèles de Météo-France, fournis par Open-Meteo et mis à jour plusieurs fois par jour.</p></div></div></section>'''
CSS_M='''
.mes{display:flex;flex-wrap:wrap;gap:2px 20px;margin-top:14px;font-size:18px;font-weight:600;color:#fff}.mes[hidden]{display:none}.mes span:first-child{flex-basis:100%;font-size:16px;font-weight:600;color:var(--b)}.mes b{font-size:25px;font-weight:800;letter-spacing:-.03em}.nw small{display:block;margin-top:4px;font-size:16px;font-weight:500;color:var(--b)}
/* ---- page meteo */
.ol svg,.ms svg,#jh svg,.nw svg,#fr svg svg{overflow:visible}#fr{user-select:none;-webkit-user-select:none}
#mt1,#vi{background:var(--p2)}#mt1{padding-top:34px;overflow:clip}#mt1 h1,#c1 h1{font-size:clamp(38px,10vw,64px)}
#mt1 #ph{margin-bottom:0}#mt1 .mm{margin:20px auto 0}.mm picture{display:block;position:absolute;inset:0;transition:filter .35s}
#vt{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;-webkit-mask-image:radial-gradient(closest-side,#000 72%,transparent);mask-image:radial-gradient(closest-side,#000 72%,transparent);-webkit-mask-size:108% 110%;mask-size:108% 110%;-webkit-mask-position:center;mask-position:center;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat}
.mv i{display:block;flex:none;font-style:normal}.mv i svg{display:block}
.cu{display:grid;grid-template-columns:60px 1fr;gap:16px;align-items:start;margin:26px 0 8px}
#pl{width:60px;height:60px;border:0;border-radius:50%;background:var(--k);display:grid;place-items:center;cursor:pointer}#pl svg{width:32px;height:32px;fill:var(--p)}#pl .b,#pl.on .a{display:none}#pl.on .b{display:block}
#hl{display:block;font-size:25px;line-height:1.1;font-weight:800;letter-spacing:-.03em}
#sl{-webkit-appearance:none;appearance:none;display:block;width:100%;height:44px;margin:0;background:none;cursor:pointer;touch-action:pan-y}
#sl::-webkit-slider-runnable-track{height:8px;border-radius:9px;background:linear-gradient(90deg,var(--k) var(--p,0%),rgba(163,211,218,.3) 0)}#sl::-moz-range-track{height:8px;border-radius:9px;background:rgba(163,211,218,.3)}#sl::-moz-range-progress{height:8px;border-radius:9px;background:var(--k)}
#sl::-webkit-slider-thumb{-webkit-appearance:none;width:30px;height:30px;margin-top:-11px;border-radius:50%;background:#fff;box-shadow:0 3px 10px rgba(2,24,27,.5)}#sl::-moz-range-thumb{width:30px;height:30px;border:0;border-radius:50%;background:#fff}
#jj{position:relative;height:40px}#jj button{position:absolute;top:0;height:40px;padding:0 4px;border:0;border-left:2px solid rgba(163,211,218,.4);background:none;color:var(--b);font-size:16px;font-weight:700;text-align:left;padding-left:8px;white-space:nowrap;overflow:hidden;cursor:pointer}#jj button[aria-pressed=true]{color:#fff;text-decoration:underline var(--k) 3px;text-underline-offset:6px}
#mt1 .ch,.cd .ch{margin:22px 0 30px}.cq{position:relative}#gp{margin-top:12px}
.ol{display:grid;gap:0;margin-top:20px}.ol li{display:grid;grid-template-columns:64px 1fr;gap:18px;align-items:center;padding:22px 0;border-top:1px solid rgba(163,211,218,.28)}.ol li:last-child{border-bottom:1px solid rgba(163,211,218,.28)}
.ol svg{width:60px;height:60px}.ol span{font-weight:700;color:var(--e)}.ol h3{font-size:clamp(29px,8vw,40px);line-height:1.05;font-weight:800;letter-spacing:-.035em;margin:2px 0 5px}.ol p{color:var(--b)}
#vi .vh{margin-top:0;font-size:clamp(28px,7vw,40px)}
#tc summary{font-size:clamp(24px,6vw,32px);font-weight:800;letter-spacing:-.03em;cursor:pointer;padding:6px 0}#tc .s{margin-top:18px}
.lc{margin-top:18px}.lc div{display:grid;grid-template-columns:34px 1fr;padding:12px 0;border-top:1px solid rgba(163,211,218,.2)}.lc b{font-size:22px;font-weight:800;color:var(--k)}.lc p,.lv{display:flex;flex-wrap:wrap;gap:2px 18px}.lc a,.lv a{padding:7px 0;text-decoration-color:rgba(163,211,218,.5);text-underline-offset:4px}
/* ---- une commune */
#c1{background:var(--p2);padding:26px 0 40px}.ret{display:inline-block;padding:8px 0;font-weight:600;color:var(--b);text-underline-offset:4px;text-decoration-color:var(--k)}
.nw{display:grid;justify-content:start;grid-template-columns:auto auto 1fr;gap:4px 16px;align-items:center;margin:16px 0 14px}.nw svg{display:block;width:74px;height:74px}.nw b{font-size:clamp(78px,23vw,112px);line-height:.95;font-weight:800;letter-spacing:-.06em}.nw p{font-size:20px;line-height:1.35;font-weight:600;color:var(--b);grid-column:1/-1}
#fr{overflow-x:auto;overscroll-behavior-x:contain;scrollbar-width:thin;scrollbar-color:rgba(163,211,218,.4) transparent;padding-bottom:8px;cursor:grab}#fr>div{position:relative}#fr>div>svg{display:block;font-family:inherit}
.fj{position:absolute;top:0;height:44px;border-left:2px solid rgba(163,211,218,.45)}.fj:first-of-type{border:0}.fj span{position:sticky;left:0;display:inline-block;padding:10px 14px 0 20px;font-size:21px;line-height:1.2;font-weight:800;letter-spacing:-.02em}
.ft{font-size:20px;font-weight:800;letter-spacing:-.03em;fill:#fff;text-anchor:middle}.fh{font-size:14px;font-weight:700;fill:#A3D3DA;text-anchor:middle}.fw{font-size:14px;font-weight:700;fill:#CDE7EA;text-anchor:middle}
#fl{margin-top:10px}#c2 h2{font-size:clamp(28px,7vw,40px)}#jh{margin-top:14px}
#jh li{border-top:1px solid rgba(163,211,218,.28)}#jh li:last-child{border-bottom:1px solid rgba(163,211,218,.28)}#jh button{display:grid;grid-template-columns:50px 1fr auto;gap:14px;align-items:center;width:100%;padding:18px 0;border:0;background:none;text-align:left;cursor:pointer}#jh svg{width:48px;height:48px}#jh p{color:var(--b);line-height:1.4;margin-top:2px}#jh b{font-size:30px;line-height:1;font-weight:800;letter-spacing:-.045em}#jh small{display:block;margin-top:5px;font-size:18px;font-weight:700;letter-spacing:-.02em;color:var(--e);text-align:right}
.cd{margin-top:40px}.cd .ms>div:first-child{border-top:0;padding-top:0}
@media(max-width:959px){#vi .vw .vh{margin-top:0}}
@media(min-width:960px){
#mt1{padding:56px 0 72px}#mt1 h1,#c1 h1{font-size:76px}#mt1 .mt{grid-template-columns:minmax(0,1fr) 520px;grid-template-rows:auto 1fr}#mt1 .mz{grid-column:2;grid-row:1/3}#mt1 .mm{width:100%;margin:0}#mt1 .mb{margin-top:0}#mt1 #ph{margin:18px 0 0}
#mt1 .ch{margin:52px 0 56px;display:grid;grid-template-columns:1fr auto;gap:0 12px;align-items:end}#mt1 .ch label{grid-column:1/-1}#gp{margin:0;min-height:62px}.cd .ch{margin:40px 0 28px}.cd #gp{margin-top:12px;min-height:56px}
#hl{font-size:30px}.cu{margin-top:18px}
.ol{grid-template-columns:repeat(3,1fr);gap:56px;margin-top:40px}.ol li,.ol li:last-child{display:block;border:0;border-top:2px solid rgba(163,211,218,.35);padding:30px 0 0}.ol svg{width:72px;height:72px;display:block;margin:0 0 22px -6px}.ol h3{font-size:44px}.ol p{font-size:19px}
#vi .vw{margin:0;padding:0;border:0}#tc{padding:64px 0}
#c1{padding:44px 0 56px}.nw{grid-template-columns:auto auto minmax(0,24em);gap:26px;margin:20px 0 26px}.nw svg{width:104px;height:104px}.nw b{font-size:136px}.nw p{grid-column:auto;font-size:26px}
#fr{padding-left:max(48px,calc((100vw - 1224px)/2))}.fj span{padding-left:14px}.fj:first-of-type span{padding-left:0}
.c2{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:88px}.cd{margin:0}#jh svg{width:60px;height:60px}#jh button{grid-template-columns:62px 1fr auto;gap:22px;padding:24px 4px}#jh h3{font-size:25px}#jh b{font-size:40px}#jh small{font-size:22px}
#meteo .w.mt{grid-template-rows:auto 1fr}
}
@media(hover:hover){#jh button:hover h3{text-decoration:underline var(--k) 3px;text-underline-offset:6px}.lc a:hover,.lv a:hover{text-decoration-color:var(--k)}}
@media(min-width:960px) and (max-width:1180px){#mt1 .mt{grid-template-columns:minmax(0,1fr) 440px}.ol{gap:32px}.ol h3{font-size:34px}.c2{gap:48px}#fr{padding-left:32px}}
'''
