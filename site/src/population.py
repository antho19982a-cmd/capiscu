# Page /population/ : compteur, carte zoomable, courbe et classements
import statistics as st_
_L=json.loads('['+open(R+'communes.js',encoding='utf-8').read().split('COMMUNES=[')[1].rsplit('];',1)[0].strip()+']'); _P=sorted((c[1][-1] for c in _L),reverse=True); _T=sum(_P)
def _moitie():
    s=0
    for i,p in enumerate(_P,1):
        s+=p
        if s>=_T/2: return i
NM,MED,PET=_moitie(),st_.median(_P),min(_L,key=lambda c:c[1][-1]); B62=sum(c[1][-1]<c[1][2] for c in _L); PERTE=(1-sum(c[1][1] for c in _L)/sum(c[1][0] for c in _L))
assert (NM,MED,PET[0],PET[1][-1],B62)==(9,152.5,'Érone',6,214) and .2<PERTE<.215 and .21<_P[0]/_T<.215,(NM,MED,PET[0],B62,PERTE)
POPULATION=f'''<section id="pop" class="pg"><div class="w pt"><div><h1>La population de la Corse</h1>
<div class="c" id="c">369 000</div><p class="pc">habitants en ce moment, selon notre estimation. Le prochain dans <b id="nx" style="white-space:nowrap">…</b></p></div>
<div><h2 class="ph2">Depuis le 1er janvier</h2><ul class="tr3"><li><b id="t1">…</b><span>naissances</span></li><li><b id="t2">…</b><span>décès</span></li><li class="k"><b id="t3">…</b><span>arrivées, départs déduits</span></li></ul>
<p class="s">Estimation. L’Insee compte 365 636 habitants au 1er janvier 2026. Le compteur continue ensuite au rythme de 2025.</p></div></div></section>
<section id="carte"><div class="w cg"><div class="ct1"><h2>Commune par commune</h2><div class="ch">{CHAMP%' aria-label="Cherche ta commune"'}</div></div>
<div class="cv2"><div class="ch2" role="group" aria-label="Ce que montre la carte"><button type="button" data-m="h" aria-pressed="true">Habitants</button><button type="button" data-m="e" aria-pressed="false">Évolution</button></div>
<div class="cb" id="cb"><canvas id="ca" role="img" aria-label="Carte des 360 communes de Corse. On peut zoomer et toucher une commune."></canvas>
<div class="zb"><button type="button" id="zp" aria-label="Zoomer">+</button><button type="button" id="zm" aria-label="Dézoomer">−</button></div><button type="button" id="zr" hidden>Toute l’île</button><div class="bi2" id="bi" hidden></div></div>
<div class="cu">{PLAY}<div class="cz"><output id="hl" for="sl"></output><input id="sl" type="range" min="0" max="12" step="1" value="12" aria-label="Choisir l’année"><div class="lg2"><i id="lg"></i><div id="ll"></div></div></div></div>
<p class="s aide"><span class="tac">Pince la carte pour zoomer et touche une commune pour voir ses chiffres.</span><span class="sou">Clique sur une commune pour voir ses chiffres, puis zoome avec la molette ou les boutons.</span></p></div>
<div class="cp" id="cp"><div aria-live="polite"><h3 id="n"></h3><div id="h"></div><p id="r"></p></div>
<svg id="cou" viewBox="0 0 360 190" role="img" aria-label="Courbe de la population de 1936 à 2025"></svg><ul class="st" id="st"></ul>
<div class="bt" id="bo" hidden><a class="go" id="fi" href="/communes/">Sa page</a><a class="go b" id="cl" href="@met">Météo</a><button class="go b" id="cq" type="button">Copier le lien</button><button class="lk" id="tt" type="button">Revenir à toute la Corse</button></div></div></div></section>
<section id="rang"><div class="w"><div class="rh"><h2>Le classement</h2><div class="ch2" role="group" aria-label="Classement"><button type="button" data-r="p" aria-pressed="true">Les plus peuplées</button><button type="button" data-r="g" aria-pressed="false">En hausse</button><button type="button" data-r="l" aria-pressed="false">En baisse</button></div></div>
<p id="rs"></p><ol id="ro2"></ol></div></section>
<section id="villes"><div class="w cw"><div class="cmp" id="cmp"><img src="@img/ajaccio-1951.jpg" alt="Ajaccio vue du ciel en 1951"><img src="@img/ajaccio-2024.jpg" alt="Ajaccio vue du ciel en 2024"><b style="left:18px">1951</b><b style="right:18px">2024</b><u aria-hidden="true"><svg width="26" height="16" viewBox="0 0 26 16" fill="none" stroke="#0A3439" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M8 2 2 8l6 6M18 2l6 6-6 6"/></svg></u><input id="cx" type="range" min="0" max="100" value="50" aria-label="Comparer Ajaccio en 1951 et en 2024"></div>
<div class="ct"><h2>Depuis 1962, Ajaccio a plus que doublé</h2>
<p>Fais glisser la photo pour voir la ville en 1951 et en 2024. Ajaccio comptait 33 642 habitants en 1962, contre 76 706 en 2025.</p>
<p class="s">Photos aériennes IGN, population Insee.</p></div></div></section>
<section id="bref"><div class="w"><h2>Ce que montrent les chiffres</h2><ul class="fa3"><li><b>{NM} communes</b><p>regroupent la moitié des habitants de l’île. À elle seule, Ajaccio en compte 1 sur 5.</p></li>
<li><b>153 habitants</b><p>La moitié des communes est en dessous. La plus petite, {PET[0]}, compte {PET[1][-1]} habitants.</p></li>
<li><b>{B62} communes</b><p>sur 360 sont moins peuplées qu’en 1962, alors que la population de l’île a doublé.</p></li>
<li><b>−21 %</b><p>C’est ce que l’île a perdu entre 1936 et 1954. Elle n’a retrouvé son niveau de 1936 que vers 1975.</p></li></ul>
<p class="s">Insee, recensements de 1936 à 2015 et populations de référence 2019 et 2025. En 1936 et 1954, l’Insee compte la population totale, puis la population municipale. Contours des communes, IGN.</p></div></section>'''
CSS_POP='''
#villes{background:var(--b);color:var(--p)}#villes .s{color:#2c5a60}#villes .cmp{margin:0 0 22px}#bref{padding-top:64px!important}
@media(min-width:960px){#villes{padding:88px 0}#villes .cw{margin:0 auto}#villes .cmp{margin:0}#bref{padding-top:96px!important}.ct p:not(.s){font-size:20px;margin:18px 0 12px!important}}
/* ---- page population */
.pt .c{font-size:clamp(62px,19vw,150px);line-height:.95;font-weight:800;letter-spacing:-.06em;color:var(--k);font-variant-numeric:tabular-nums;margin:14px 0 12px;white-space:nowrap}.pc{font-size:20px;line-height:1.4;font-weight:600;max-width:26em}
.ph2{font-size:26px!important;margin:44px 0 4px}.tr3 li{display:grid;grid-template-columns:minmax(118px,auto) 1fr;gap:16px;align-items:center;padding:13px 0;border-top:1px solid rgba(163,211,218,.28)}.tr3 li:last-child{border-bottom:1px solid rgba(163,211,218,.28)}.tr3 b{font-size:36px;line-height:1;font-weight:800;letter-spacing:-.045em;font-variant-numeric:tabular-nums}.tr3 span{font-size:18px;font-weight:600;color:var(--b)}.tr3 .k b{color:var(--k)}.tr3+.s{margin-top:14px}
#pop{padding-bottom:56px}#carte{background:var(--p2);padding-bottom:56px}#carte .ch{margin:18px 0 22px}
.cb{position:relative;margin:16px -20px 0;height:min(68svh,600px);background:var(--p2);overflow:hidden}#ca{display:block;width:100%;height:100%;cursor:pointer;touch-action:pan-y;-webkit-user-select:none;user-select:none;-webkit-tap-highlight-color:transparent}#ca.zz{touch-action:none;cursor:grab}
.zb{position:absolute;right:16px;top:12px;display:grid;gap:8px}.zb button{width:48px;height:48px;border:0;border-radius:50%;background:#fff;color:var(--p);font-size:28px;line-height:1;font-weight:700;cursor:pointer;box-shadow:0 3px 12px rgba(2,24,27,.4)}
#zr{position:absolute;left:16px;top:12px;min-height:44px;padding:0 18px;border:0;border-radius:99px;background:#fff;color:var(--p);font-size:16px;font-weight:700;cursor:pointer;box-shadow:0 3px 12px rgba(2,24,27,.4)}
.bi2{position:absolute;left:0;right:0;bottom:0;padding:34px 20px 12px;display:flex;justify-content:space-between;align-items:baseline;gap:14px;background:linear-gradient(rgba(15,70,77,0),#0F464D 46%);pointer-events:none;font-size:20px;font-weight:700}.bi2 b{font-size:27px;font-weight:800;letter-spacing:-.04em;white-space:nowrap}
#carte .cu{margin:14px 0 8px}.lg2 i{display:block;height:10px;border-radius:9px}#ll{position:relative;height:22px;margin-top:5px;font-size:14px;font-weight:600;color:var(--b)}#ll span{position:absolute;white-space:nowrap;transform:translateX(-50%)}#ll span:first-child{transform:none}#ll span:last-child{transform:translateX(-100%)}
.aide{margin-top:10px}.sou{display:none}@media(hover:hover) and (pointer:fine){.tac{display:none}.sou{display:inline}}.cp{margin-top:40px}.cp h3{font-size:clamp(30px,8vw,44px);line-height:1.05;font-weight:800;letter-spacing:-.03em}.cp #h{font-size:clamp(58px,17vw,96px)}.cp #r{font-size:19px;margin-top:6px}
#cou{display:block;width:100%;height:auto;overflow:visible;margin:22px 0 14px;cursor:pointer;touch-action:pan-y}#cou text{font-family:inherit}
.st li{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:12px 0;border-top:1px solid rgba(163,211,218,.28);font-size:18px;font-weight:600}.st li:last-child{border-bottom:1px solid rgba(163,211,218,.28)}.st span{color:var(--b)}.st b{font-size:20px;font-weight:800;letter-spacing:-.02em;text-align:right}
#carte .bt{margin-top:24px;align-items:center}.lk{border:0;background:none;padding:10px 4px;font-size:17px;font-weight:600;text-decoration:underline var(--k) 2px;text-underline-offset:5px;cursor:pointer}
#rang{padding:64px 0 40px}.rh{display:grid;gap:18px}#rs{font-size:18px;font-weight:600;color:var(--b);margin:18px 0 8px}#ro2{margin:0;padding:0;list-style:none}#ro2 li{border-top:1px solid rgba(163,211,218,.28)}#ro2 button{display:grid;grid-template-columns:32px minmax(0,1fr) auto;gap:4px 10px;align-items:baseline;width:100%;padding:13px 0;border:0;background:none;text-align:left;cursor:pointer;font-weight:700;font-size:19px}#ro2 small{font-size:16px;color:var(--e);font-weight:700}#ro2 b{font-size:20px;font-weight:800;letter-spacing:-.02em;white-space:nowrap}#ro2 i{grid-column:2/-1;height:8px;border-radius:9px;background:var(--e);width:var(--l);min-width:4px}#ro2.bz i{background:var(--k)}
#bref{padding-top:40px}.fa3{margin:22px 0 20px}.fa3 li{padding:20px 0;border-top:1px solid rgba(163,211,218,.28)}.fa3 li:last-child{border-bottom:1px solid rgba(163,211,218,.28)}.fa3 b{display:block;font-size:clamp(32px,9vw,46px);line-height:1.05;font-weight:800;letter-spacing:-.04em;color:var(--k)}.fa3 p{margin-top:6px;max-width:34em}
.vc{margin-top:22px}
@media(min-width:960px){
.pt{display:grid;grid-template-columns:minmax(0,1fr) 440px;gap:0 96px;align-items:center}.ph2{margin:0 0 8px}.tr3 b{font-size:44px}.pc{font-size:23px}#pop{padding-bottom:72px}
#carte{padding:80px 0 88px}.cg{display:grid;grid-template-columns:minmax(0,1fr) 680px;grid-template-rows:auto 1fr;gap:0 88px}.ct1{grid-area:1/1}.cp{grid-area:2/1;margin-top:34px}.cv2{grid-area:1/2/3/3}.cb{margin:18px 0 0;height:clamp(430px,calc(100vh - 300px),780px);border-radius:22px}.bi2{padding:34px 22px 12px}.cp #r{font-size:21px}.st li{font-size:19px}.st b{font-size:22px}
#rang{padding:96px 0 48px}.rh{grid-template-columns:1fr auto;align-items:center}#ro2{columns:2;column-gap:96px}#ro2 li{break-inside:avoid}#ro2 button{padding:15px 0;font-size:21px}
#bref{padding-top:56px}.fa3{display:grid;grid-template-columns:repeat(4,1fr);gap:44px;margin:34px 0 34px}.fa3 b{font-size:40px;white-space:nowrap}.fa3 li,.fa3 li:last-child{border:0;border-top:2px solid rgba(163,211,218,.35);padding:24px 0 0}
}
@media(hover:hover){#ro2 button:hover span{text-decoration:underline var(--k) 3px;text-underline-offset:6px}.zb button:hover,#zr:hover{background:var(--b)}}
@media(min-width:960px) and (max-width:1180px){.cg{grid-template-columns:minmax(0,1fr) 520px;gap:0 48px}.pt{grid-template-columns:minmax(0,1fr) 380px;gap:0 48px}.fa3{gap:28px}#ro2{column-gap:48px}}
'''
