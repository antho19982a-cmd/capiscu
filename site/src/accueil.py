# Page d'accueil allégée, page /routes/ et page /communes/
CARTE_IMG='<picture><source media="(min-width:960px)" srcset="@img/meteo-grand.webp"><img src="@img/meteo.webp" width="591" height="1307" alt="Carte en relief de la Corse"></picture>'
GOUTTE='<svg viewBox="0 0 36 36" aria-hidden="true"><path d="M18 4c5.500 7 9.500 11.800 9.500 17.200a9.500 9.500 0 0 1-19 0C8.500 15.800 12.500 11 18 4Z" fill="#7FD0F0"/><path d="M13 21.500a5.200 5.200 0 0 0 4.500 5.200" fill="none" stroke="#0F464D" stroke-width="2.200" stroke-linecap="round"/></svg>'
CHEV='<svg class="cv" viewBox="0 0 12 20" aria-hidden="true"><path d="M2 2l8 8-8 8" fill="none" stroke="#FF6B5A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHAMP='<input id="q" type="text" autocomplete="off" spellcheck="false" placeholder="Par exemple Sartène" role="combobox" aria-expanded="false" aria-controls="o"%s><div id="o" hidden></div>'
ACCUEIL=f'''<div id="al"></div>
<section id="une" class="uv"><picture><source media="(min-width:960px)" srcset="@img/catenacciu-grand.webp" width="2200" height="1650"><img src="@img/catenacciu-procession.webp" width="790" height="750" alt="Des confrères entourent le pénitent qui porte la croix, la nuit, à Sartène"></picture>
<div class="w"><h1>Pourquoi la Corse reste si attachée aux traditions chrétiennes</h1>
<p>Les églises se vident le dimanche, mais les confréries se multiplient. On a cherché d’où vient cet attachement.</p>
<a class="go" href="@tra">Lire le décryptage</a>
<span class="s">U Catenacciu, à Sartène, en 2009. Photo Tiresa, Wikimedia Commons, domaine public, passée en noir et blanc.</span></div></section>
<section id="jour"><div class="w"><h2>Aujourd’hui en Corse</h2>
<ul class="ra jo">
<li><a href="@met"><i id="i1"></i><div><h3 id="pm">La météo de ta commune</h3><p id="tm">Heure par heure, sur 4 jours.</p></div>{CHEV}</a></li>
<li><a href="@met#vi"><i id="i2"></i><div><h3 id="vt_">Vigilance</h3><p id="vx">Elle se charge.</p></div>{CHEV}</a></li>
<li><a href="@rou"><i id="i3"></i><div><h3>Sur la route</h3><p id="rt">Les prévisions se chargent.</p></div>{CHEV}</a></li></ul>
<p class="s" id="vd">Prévisions de Météo-France, par Open-Meteo. Vigilance transmise par MeteoAlarm.</p></div></section>
<section id="breves" hidden><div class="w"><h2>Les brèves</h2><ul class="br" id="br"></ul></div></section>
{BLOC_SUIVI.replace('</ul>',f'</ul><ul class="ra eo"><li><a href="@eau"><i>{GOUTTE}</i><div><h3>L’eau en Corse</h3><p>Les fleuves en direct, les nappes et les barrages.</p></div>{CHEV}</a></li></ul>',1)}<section id="decryptages"><div class="w"><h2>Les décryptages</h2>
<ul class="dq t3"><li><a href="@tra"><img src="@img/cerca-calvi.webp" alt="" width="950" height="633" loading="lazy"><h3>Pourquoi la Corse reste si attachée aux traditions chrétiennes</h3><p>Les processions, les confréries, les crèches. On a cherché d’où vient cet attachement.</p></a></li>
<li><a href="@vie"><img src="@img/banc.jpg" alt="" width="1200" height="1136" loading="lazy"><h3>En Corse, on vit plus vieux malgré la pauvreté</h3><p>Le soleil, la famille, l’alimentation, on a vérifié chaque piste.</p></a></li>
<li><a href="@art"><img src="@img/boules.jpg" alt="" width="1700" height="1133" loading="lazy"><h3>Le peuple corse <span style="white-space:nowrap">peut-il</span> disparaître ?</h3><p>Les naissances sont au plus bas depuis 50 ans, et pourtant la population augmente.</p></a></li></ul>
<p class="s">Photos, la Cerca à Calvi en 2011, Pierre Bona, Wikimedia Commons, CC BY-SA 3.0, recadrée. Aysegul Aytören, Unsplash. Bonifacio en août 1975, Buonasera / Hic et nunc, Wikimedia Commons, CC BY-SA 3.0, recadrée.</p></div></section>
{BLOC_COU}<section id="commune"><div class="w"><div class="cc"><h2>La Corse compte environ</h2>
<div class="c" id="c">369 000</div>
<p>habitants. L’île en gagne 1 de plus toutes les 2&nbsp;h&nbsp;35, le prochain dans <b id="nx" style="white-space:nowrap">…</b></p>
<p class="s">Estimation à partir des chiffres de l’Insee.</p></div>
<div class="ch"><label for="q">Et dans ta commune ?</label>{CHAMP%''}<a class="go vc" href="/communes/">Voir les 360 communes</a></div></div></section>
'''
ROUTES=f'''<div id="al"></div>
<section id="routes" class="pg"><div class="w mt"><div class="mh"><h1>Sur la route</h1><p id="cs" aria-live="polite">Les prévisions se chargent.</p></div>
<div class="mm" id="cm"><div class="mi">{CARTE_IMG}<div id="cv"></div></div></div>
<div class="mb"><div id="rg" hidden><h2 class="vh" id="rl"></h2><ul class="l" id="lr"></ul></div>
<button class="go" id="wz" type="button">Voir les bouchons et accidents</button></div>
<div class="tr" id="wf" hidden></div>
<div class="mn"><p class="s" id="cd">Sur la carte, la température la plus basse des prochaines 24 heures à l’altitude du col. C’est une prévision, pas l’état de la route. Le verglas peut se former dès que l’air descend sous 3°.</p>
<p class="s">Prévisions de Météo-France, fournies par Open-Meteo. Trafic en direct par Waze, qui peut déposer des cookies quand tu affiches sa carte.</p></div></div></section>
'''
CSS_ACC='''
#jour{background:var(--p2);padding:34px 0 30px}#jour h2{font-size:25px}#jour .jo{margin:10px 0 14px}#jour .jo li:first-child{border-top:0}#jour .jo li:last-child{border-bottom:0!important}#jour .jo a{grid-template-columns:42px 1fr 12px;gap:14px;padding:13px 0}#jour .jo i{height:42px}#jour .jo i svg{width:40px;height:40px}#jour .jo i svg.ve{height:44px}#jour .jo h3{font-size:19px;line-height:1.2}#jour .jo p{font-size:16px;margin-top:2px}
.eo{margin:40px 0 26px}#une.uv h1{text-wrap:balance}body #une.uv img{object-position:42% 12%}
/* ---- accueil allégé */
.ra{margin:6px 0 18px}.ra li{border-top:1px solid rgba(163,211,218,.28)}.ra li:last-child{border-bottom:1px solid rgba(163,211,218,.28)}
.ra a{display:grid;grid-template-columns:48px 1fr 12px;gap:16px;align-items:center;padding:18px 0;text-decoration:none}.ra i{display:grid;place-items:center;height:48px}.ra i svg{display:block;width:46px;height:46px;overflow:visible}.ra i svg.ve{width:auto;height:54px}
.ra h3{font-size:22px}.ra p{color:var(--b);line-height:1.4;margin-top:3px}.cv{width:11px;height:19px}
#meteo #ph{min-height:0;margin-bottom:0}#meteo .mm{margin:22px auto 26px}
.br{margin-top:14px}.br li{display:block;padding:0}.br li:last-child{border-bottom:0}.br summary{display:grid;grid-template-columns:1fr 14px;gap:4px 18px;align-items:center;padding:19px 0;cursor:pointer;list-style:none}.br summary::-webkit-details-marker{display:none}
.br time{grid-column:1/-1;font-size:15px;font-weight:600;letter-spacing:0;color:#4b6d72}.br h3{font-size:21px}.br summary svg{width:16px;height:16px;transition:transform .2s}.br [open] summary svg{transform:rotate(45deg)}.br details p{margin:-6px 0 20px;max-width:40em}
.cmp{margin-top:0}.ct h2{font-size:clamp(29px,7.4vw,44px)}.ct p:not(.s){margin:12px 0 8px;max-width:36em;text-wrap:balance}
#commune .cc .s{margin-top:8px}#commune .cc p{max-width:36em}#commune .ch{margin-top:44px}
/* ---- pages routes et communes */
.pg{padding-top:34px}.pg h1{font-size:clamp(38px,10vw,64px)}
#fiche .ch{margin:22px 0 38px}#fiche .bt{margin-top:22px}#fiche #cp{margin:0}#fiche #k{margin-top:44px}
@media(min-width:960px){
body #une.uv img{object-position:50% 10%}body #une.uv::after{background:linear-gradient(0deg,rgba(10,52,57,0.620) 0.0%,rgba(10,52,57,0.608) 2.8%,rgba(10,52,57,0.574) 5.7%,rgba(10,52,57,0.523) 8.5%,rgba(10,52,57,0.459) 11.3%,rgba(10,52,57,0.387) 14.2%,rgba(10,52,57,0.310) 17.0%,rgba(10,52,57,0.233) 19.8%,rgba(10,52,57,0.161) 22.7%,rgba(10,52,57,0.097) 25.5%,rgba(10,52,57,0.046) 28.3%,rgba(10,52,57,0.012) 31.2%,rgba(10,52,57,0.000) 34.0%),linear-gradient(90deg,rgba(10,52,57,0.760) 6.0%,rgba(10,52,57,0.745) 12.2%,rgba(10,52,57,0.704) 18.3%,rgba(10,52,57,0.641) 24.5%,rgba(10,52,57,0.563) 30.7%,rgba(10,52,57,0.474) 36.8%,rgba(10,52,57,0.380) 43.0%,rgba(10,52,57,0.286) 49.2%,rgba(10,52,57,0.197) 55.3%,rgba(10,52,57,0.119) 61.5%,rgba(10,52,57,0.056) 67.7%,rgba(10,52,57,0.015) 73.8%,rgba(10,52,57,0.000) 80.0%)}body #une.uv .w>.s{display:block;max-width:30em}body #une.uv h1{max-width:11em;font-size:clamp(50px,4.3vw,76px)}body #une.uv p{max-width:24em}
#jour{padding:44px 0 36px}#jour h2{font-size:30px}#jour .jo{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 56px;margin:14px 0 16px}#jour .jo li{border:0!important}#jour .jo a{align-items:start;grid-template-columns:52px 1fr 12px;gap:18px;padding:14px 0}#jour .jo i{height:52px}#jour .jo i svg{width:50px;height:50px}#jour .jo i svg.ve{height:54px}#jour .cv{margin-top:16px}#jour .jo h3{font-size:21px}#jour .jo p{font-size:17px}.eo{margin:52px 0 30px}
.ra{margin:0 0 22px}.ra a{grid-template-columns:64px 1fr 12px;gap:22px;padding:24px 0}.ra i{height:60px}.ra i svg{width:58px;height:58px}.ra i svg.ve{height:66px}.ra h3{font-size:27px}.ra p{font-size:19px}
#meteo .mm{margin:0}#meteo .mb{margin-top:44px}#meteo .mt{align-items:center}#meteo .mh{align-self:end}#meteo .mb{align-self:start}
.br{gap:0 80px;align-items:start}.br li:nth-last-child(2):nth-child(odd){border-bottom:0}.br summary{padding:26px 0}.br time{font-size:16px}.br details p{font-size:18px}
#decryptages .cw{margin:0 auto}.ct p:not(.s){font-size:20px;margin:18px 0 12px!important}
#commune .w{align-items:center}#commune .ch{align-self:center;margin:0}
.pg{padding:56px 0 88px}.pg h1{font-size:76px}#routes.pg .mh{padding-top:10px}
.fg{display:grid;grid-template-columns:minmax(0,1fr) 460px;gap:0 96px;align-items:start}#fiche .ch{margin:34px 0 56px}#fiche #k{position:sticky;top:110px;width:100%;max-width:none;margin:0}
}
@media(hover:hover){.ra a:hover h3,.br summary:hover h3{text-decoration:underline var(--k) 3px;text-underline-offset:6px}}
@media(min-width:960px) and (max-width:1180px){.fg{grid-template-columns:minmax(0,1fr) 340px;gap:0 48px}}
'''
