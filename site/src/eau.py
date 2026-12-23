# Page /eau/ : fleuves, nappes, barrages. Les debits et les nappes viennent de la branche donnees (outils/eau.mjs)
FLEUVES=json.load(open(R+'src/fleuves.json'))
# BARRAGES : bulletin mensuel « Situation hydroclimatique » de la DREAL Corse. nom, secteur, capacite (millions de m3), % au dernier bulletin, % fin juin 2026
BARR_DATE='31 août 2026'; BARR_SUITE='À Calacuccia, le lac est encore descendu à 39&nbsp;% fin septembre. Il a beaucoup plu depuis, les vrais niveaux sont donc sans doute plus hauts.'
BARRAGES=[('Tolla','Prunelli',34.5,54,93),('Calacuccia','Golu',25,54,92),('Alisgiani','Plaine orientale',10.55,40,78),('Codole','Balagne',6.6,55,82),('Figari','Extrême Sud',5.714,47,81),('Alzitone','Plaine orientale',5.622,24,84),('Teppe Rosse','Plaine orientale',4.35,9,58),('Ospedale','Extrême Sud',3.251,55,89),('Ortolu','Sartenais',2.92,49,81),('Bacciana','Plaine orientale',2.35,51,88),('Padula','Nebbiu',1.9,63,85),('Peri','Plaine orientale',1.83,45,38),('Sampolo','Fium’Orbu',1.6,14,98),('Rizzanese','Alta Rocca',1.271,53,72),('Rogliano','Cap Corse',.0476,47,82)]
_t=lambda i:round(sum(b[2]*b[i] for b in BARRAGES)/sum(b[2] for b in BARRAGES)); BARR_T,BARR_J=_t(3),_t(4)
NAPPES=[['Cap Corse et Nebbiu',[['11028X0124/SEVERA','Luri'],['11038X0105/STRU','Patrimonio'],['11064X0013/ALISO','Oletta']]],['Bastia et Casinca',[['11071X0062/CASATO','Biguglia'],['11112X0081/FIUM-A','Penta-di-Casinca']]],['Balagne',[['11056X0120/FIGA','Calvi'],['11061X0017/REGINO','Belgodère'],['11061X0032/BELLE','Palasca']]],['Plaine orientale',[['11156X0009/BRAVON','Linguizzetta'],['11195X0114/SP1','Ghisonaccia'],['11221X0152/PZ1','Ventiseri'],['11221X0135/PIEZO1','Solenzara']]],['Côte ouest',[['BSS003JOVM/X','Galéria'],['11128X0125/CHIUNI','Cargèse'],['11172X0119/COSCIA','Coggia'],['11177X0173/P2','Sarrola-Carcopino']]],['Valincu et Taravu',[['11233X0117/TARAVO','Sollacaro'],['11234X0104/BARACI','Olmeto'],['11237X0109/RIZZA','Propriano']]],['Extrême Sud',[['11251X0112/TARCO','Conca'],['11283X0028/FUNTA','Bonifacio']]]]
_b=lambda b:f'<li><b>{b[0]}</b><i style="--v:{b[3]}%;--j:{b[4]}%"></i><strong>{b[3]}&nbsp;%</strong></li>'
EAU=f'''<section id="e1"><div class="w mt"><div class="mh"><h1>L’eau en Corse</h1><p id="ph" aria-live="polite">Les mesures se chargent.</p><p id="ea" hidden></p></div>
<div class="mz" id="ez"><div class="mm em">{CARTE_IMG}<svg id="es" viewBox="0 0 350 545" role="group" aria-label="Fleuves et rivières de Corse"></svg></div><p class="ei">Appuie sur un fleuve ou une rivière.</p><div class="cu">{PLAY.replace("Lancer l’animation","Revoir la semaine")}<div class="cz"><output id="hl" for="sl">En ce moment</output><input id="sl" type="range" min="0" max="168" value="168" step="any" aria-label="Revoir les 7 derniers jours"><div id="jj" role="group" aria-label="Choisir le jour"></div></div></div></div>
<div class="mb" id="eb"><div id="ef" aria-live="polite"></div><div id="eg"></div></div></div></section>
<section id="e6" hidden><div class="w"><h2>Se baigner en rivière</h2><p class="el" id="bt"></p><div id="bg"></div><p class="s" id="bs"></p></div></section>
<div class="dx"><section id="e5" hidden><div class="w"><h2>La pluie depuis septembre</h2><p class="el" id="pt"></p><ul class="jauges" id="pr"></ul><p class="s" id="ps"></p></div></section>
<section id="e2" hidden><div class="w"><h2>Les nappes phréatiques</h2><p class="el" id="np"></p><div id="nl"></div></div></section></div>
<section id="e3"><div class="w"><h2>Les barrages</h2><p class="el">Entre fin juin et fin août 2026, les réserves des 15 barrages sont passées de {BARR_J} à {BARR_T}&nbsp;%. {BARR_SUITE}</p>
<ul class="jauges">'''+''.join(map(_b,BARRAGES[:5]))+f'''</ul><details class="bd"><summary>Les {len(BARRAGES)-5} autres barrages</summary><ul class="jauges">'''+''.join(map(_b,BARRAGES[5:]))+f'''</ul></details>
<p class="s">Remplissage au {BARR_DATE}, dernier bulletin publié. Le trait blanc marque le niveau de fin juin. DREAL Corse, EDF, Office d’équipement hydraulique de Corse, préfecture de la Haute-Corse.</p></div></section>
<section id="e4"><div class="w"><p class="s">« Haut » ou « bas » compare la mesure à celles des autres années à la même période. Le niveau normal couvre la moitié des années. Un niveau haut n’est pas une alerte. En cas de crue, suis <a href="https://www.vigicrues.gouv.fr">Vigicrues</a> et les consignes de la préfecture.</p>
<p class="s">Mesures brutes, parfois corrigées ensuite. Débits, DREAL Corse et EDF. Nappes, BRGM. Données Hub’Eau, Eaufrance. Pluie, Météo-France. Restrictions, VigiEau. Tracé des fleuves, IGN.</p></div></section>
'''
EAU_JS=rempl(open(R+'src/js/eau.js',encoding='utf-8').read(),F=js_([[f['c'],f['n'],f['a'],f['v'],f['x'],f['y'],f['e'],f['l']] for f in FLEUVES]),N=js_(NAPPES))
CSS_EAU='''
/* ---- l'eau */
#e1{background:var(--p2);padding-top:34px;overflow:clip}#e1 h1{font-size:clamp(38px,10vw,64px)}#e1 #ph{margin-bottom:0;min-height:0}
#ea{margin-top:14px;font-size:17px;line-height:1.45;font-weight:600;color:var(--b)}#ea b{color:#fff}
.em{margin:20px auto 0!important}.em picture{display:block;position:absolute;inset:0;filter:brightness(.58) saturate(.85)}.em svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.em g{cursor:pointer;outline:0}.em .fv{fill:none;stroke-linecap:round;stroke-linejoin:round}.em .cx{stroke:#fff;stroke-dasharray:1.500 15;stroke-width:1.500;opacity:.85;animation:coule 2.400s linear infinite}
@keyframes coule{to{stroke-dashoffset:-33}}@media(prefers-reduced-motion:reduce){.em .cx{animation:none;opacity:0}}
.em text{font-size:12.500px;font-weight:700;fill:#fff;paint-order:stroke;stroke:#0A3439;stroke-width:3.500px;stroke-linejoin:round}.em .on text{font-size:16px;font-weight:800}.em .on .z{stroke:#fff}
.em g:focus-visible .z{stroke:#FFD447}
#e1 #jj button{padding:0 0 0 6px;font-size:14px;border-left-width:1px}#e1 .cu{margin-bottom:0}.ei{margin-top:2px;text-align:center;font-size:16px;color:var(--b)}
#ef{margin-top:22px;border-top:1px solid rgba(163,211,218,.28);padding-top:20px}#ef h2{font-size:clamp(34px,9vw,48px);line-height:1}#ef .eo{margin-top:6px;color:var(--b)}
#ef .eq{margin-top:14px;font-size:clamp(20px,5.500vw,26px);font-weight:700;letter-spacing:-.02em}#ef .eq b{font-size:clamp(58px,17vw,84px);line-height:.95;font-weight:800;letter-spacing:-.05em;margin-right:6px}
#ef .et_{display:inline-block;margin-top:12px;font-size:22px;font-weight:800;letter-spacing:-.02em}#ef p.ep{margin-top:6px;color:var(--b);max-width:34em}
#ef svg{display:block;width:100%;height:auto;margin-top:18px;overflow:visible}#ef .s{margin-top:10px}#ef svg text{font-size:13.500px;font-weight:700;fill:#CDE7EA}
#eg{margin:26px 0 34px}#eg>div{display:grid;grid-template-columns:6px 1fr;gap:0 14px;padding:14px 0;border-top:1px solid rgba(163,211,218,.28)}#eg>div:last-child{border-bottom:1px solid rgba(163,211,218,.28)}
#eg i{grid-row:1/3;border-radius:6px;background:var(--c)}#eg h3{font-size:20px}#eg p{display:flex;flex-wrap:wrap;gap:0 16px}
#eg button{border:0;background:none;padding:7px 0;color:#fff;font-size:17px;font-weight:600;text-decoration:underline;text-decoration-color:rgba(163,211,218,.45);text-underline-offset:4px;cursor:pointer}#eg button[aria-pressed=true]{text-decoration:underline var(--k) 3px}
.el{margin-top:12px;font-size:19px;line-height:1.45;color:var(--b);max-width:36em}
#nl{margin-top:20px}#nl details,.bd,#bg details{border-top:1px solid rgba(163,211,218,.28)}#nl details:last-child,#bg details:last-child{border-bottom:1px solid rgba(163,211,218,.28)}
#nl summary,#nl li{display:grid;grid-template-columns:minmax(0,1fr) 70px 86px 13px;gap:11px;align-items:center;font-size:17px}#nl summary{padding:15px 0;cursor:pointer;list-style:none}#nl summary::-webkit-details-marker,#bg summary::-webkit-details-marker{display:none}#nl summary b{font-size:18px;font-weight:800;letter-spacing:-.02em}
#nl li{padding:5px 0;color:var(--b)}#nl ul{padding:0 0 14px}#nl .jg{display:grid;grid-template-columns:repeat(5,1fr);gap:3px;height:15px}#nl .jg i{border-radius:3px;background:rgba(163,211,218,.2)}#nl .jg i.o{background:var(--c)}
#bg{margin-top:20px}#nl u,#bg u{width:13px;height:13px;background:linear-gradient(var(--k),var(--k)) center/13px 2.500px no-repeat,linear-gradient(var(--k),var(--k)) center/2.500px 13px no-repeat;transition:transform .2s}#nl [open] u,#bg [open] u{transform:rotate(45deg)}
#bg summary{display:grid;grid-template-columns:6px 1fr auto 13px;gap:14px;align-items:center;padding:14px 0;font-size:19px;cursor:pointer;list-style:none}#bg summary i{align-self:stretch;border-radius:6px;background:var(--c)}#bg p{display:grid;gap:5px;padding:0 0 16px 20px;font-size:16px;color:var(--b)}#bg p b{color:#fff}#bg+.s{margin-top:16px}
#e3{background:var(--p2)}.jauges{margin:20px 0 14px}.jauges li{display:grid;grid-template-columns:104px minmax(0,1fr) 62px;gap:14px;align-items:center;padding:8px 0}.jauges b{font-size:17px;font-weight:700;letter-spacing:-.01em;white-space:nowrap}.jauges strong{font-size:19px;line-height:1;font-weight:800;letter-spacing:-.03em;text-align:right;white-space:nowrap}
.jauges i{position:relative;height:14px;border-radius:7px;background:linear-gradient(90deg,var(--c,#7FD0F0) var(--v),rgba(163,211,218,.16) 0)}.jauges i:after{content:"";position:absolute;left:calc(var(--j) - 1px);top:-3px;width:2px;height:20px;background:#fff}
.bd summary{padding:14px 0;font-size:18px;font-weight:700;cursor:pointer}.bd .jauges{margin-top:0}#e5{background:var(--p)}#e2{padding-top:0!important}
#e4{padding:34px 0 60px}#e4 .s+.s{margin-top:12px}#e4 a{color:inherit;text-underline-offset:3px}
@media(min-width:960px){
#e1{padding:56px 0 72px}#e1 h1{font-size:76px}#e1 .mt{grid-template-columns:minmax(0,1fr) 520px;grid-template-rows:auto 1fr}#e1 .mz{grid-column:2;grid-row:1/3}.em{width:100%!important;margin:0!important}#e1 .mb{margin-top:0}#ea{font-size:19px}
#ef{margin-top:40px;padding-top:30px}#ef svg{max-width:640px}.el{font-size:21px;margin-top:18px}
#nl{max-width:760px;margin-top:30px}#nl summary,#nl li{font-size:19px;grid-template-columns:1fr 170px 116px 13px}#nl summary b{font-size:22px}#bg{max-width:760px}
.jauges{max-width:760px}.jauges li{grid-template-columns:150px minmax(0,1fr) 76px;gap:22px}.jauges b{font-size:20px}.jauges strong{font-size:23px}.jauges{display:block}#e1 #jj button{font-size:16px}
}
@media(min-width:960px){
#e1{padding:36px 0 56px}#e1 h1{font-size:56px}#e1 #ph{font-size:22px;margin-top:12px}#ea{font-size:16px;margin-top:10px}
#e1 .mt{grid-template-columns:minmax(0,1fr) 440px;gap:0 88px}#e1 .mz{position:sticky;top:92px;align-self:start}#e1 .mm.em{width:min(100%,calc((100vh - 300px)*.642))!important;min-width:300px;margin:0 auto!important}
.em text{font-size:13px}.em .on text{font-size:15.500px}.ei{font-size:15px}#e1 .cu{margin:12px 0 0;grid-template-columns:52px 1fr;gap:14px}#e1 #pl{width:52px;height:52px}#e1 #pl svg{width:27px;height:27px}#e1 #hl{font-size:22px}#e1 #sl{height:34px}#e1 #jj{height:30px}#e1 #jj button{height:30px;font-size:14px}
#ef{margin-top:26px;padding-top:22px}#ef h2{font-size:36px}#ef .eq{margin-top:10px;font-size:20px}#ef .eq b{font-size:58px}#ef .et_{margin-top:8px;font-size:19px}#ef p.ep{font-size:17px;line-height:1.45}#ef svg{max-width:500px;margin-top:14px}#ef svg text{font-size:10.500px}
#eg{margin:22px 0 0}#eg>div{padding:9px 0}#eg h3{font-size:17px}#eg button{font-size:16px;padding:4px 0}
#e2,#e3,#e5,#e6{padding:56px 0}#e2 h2,#e3 h2,#e5 h2,#e6 h2{font-size:40px}.el{font-size:18px;margin-top:12px}
.jauges,#nl,#bg{max-width:680px}.jauges li{padding:6px 0;grid-template-columns:120px minmax(0,1fr) 66px}.jauges b{font-size:17px}.jauges strong{font-size:19px}.jauges i{height:12px}.jauges i:after{height:18px}
#nl{margin-top:20px}#nl summary{padding:11px 0}#nl summary,#nl li{font-size:17px;grid-template-columns:1fr 140px 100px 13px}#nl summary b{font-size:18px}
}
@media(min-width:960px) and (max-width:1180px){#e1 .mt{grid-template-columns:minmax(0,1fr) 400px;gap:0 48px}}
@media(min-width:1100px){.dx{display:grid;grid-template-columns:1fr 1fr;gap:0 88px;width:min(1224px,100% - 96px);margin:0 auto}.dx .w{padding:0;max-width:none;width:auto;margin:0}.dx #e2{padding-top:56px!important}.dx .el{min-height:2.9em}}
'''
