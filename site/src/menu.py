# Menu à 5 entrées et accueil, en ligne depuis le 25 décembre 2026.
_RUB=(('Ton village','/communes/',(('360 communes','/communes/'),('Population','/population/'),('Argent des mairies','/argent-des-mairies/'))),
 ('Météo','/meteo/',(('Prévisions','/meteo/'),('Vigilance','/meteo/#vi'),('Routes','/routes/'),('Eau','/eau/'))),
 ('Décryptages','/decryptages/',(('Tous les décryptages','/decryptages/'),('Où en est-on ?','/ou-en-est-on/'))),
 ('Sport','/sport/',(('Sport','/sport/'),)),
 ('Fêtes catholiques','/fetes-catholiques/',(('Fêtes catholiques','/fetes-catholiques/'),)))
_PIED=(('Les villages',)+_RUB[0][1:],)+_RUB[1:3]+(('Sport et fêtes','',_RUB[3][2]+_RUB[4][2]),)
_AUS={'/baleines/':2,'/traditions-chretiennes/':2,'/esperance-de-vie/':2,'/peuple-corse/':2}
def _rub(ch):
    if ch in _AUS: return _AUS[ch]
    for i,(_,u,S) in enumerate(_RUB):
        if ch.startswith(u) or any(ch.startswith(b.split('#')[0]) for _,b in S): return i
    return -1
_tete=head[:head.index('<nav')]
def head_menu(ch):
    k=_rub(ch) if ch!='/' else -1
    return _tete+'<nav class="n4" aria-label="Rubriques">'+''.join(f'<a href="{u}"{" aria-current=true" if i==k else ""}>{n}</a>' for i,(n,u,_) in enumerate(_RUB))+'</nav></div></header>'
def sous_menu(ch):
    k=_rub(ch) if ch!='/' else -1
    if k<0 or len(_RUB[k][2])<2 or not any(b==ch for _,b in _RUB[k][2]): return ''
    return '<div class="sn"><div class="w"><nav aria-label="Dans cette rubrique">'+''.join(f'<a href="{b}"{" aria-current=page" if b==ch else ""}>{a}</a>' for a,b in _RUB[k][2])+'</nav></div></div>'
_sec=lambda i:ACCUEIL[ACCUEIL.index(i):ACCUEIL.index('</section>',ACCUEIL.index(i))+10]
_li=re.findall(r'<li><a href="@(?:tra|vie|art)">.*?</li>',_sec('<section id="decryptages"'),re.S); assert len(_li)==3
_li=[x.replace('loading="lazy"',f'style="object-position:{o}" loading="lazy"',1) for x,o in zip(_li,('46% 24%','50% 34%','60% 82%'))]
_li=['<li><a href="@bal"><img src="@img/rorqual-grand.webp" alt="" width="2400" height="1600" style="object-position:62% 50%" loading="lazy"><h3>Le bateau rapide qui inquiète pour les baleines</h3><p>Il doit relier Bastia à l’Italie au printemps 2027. On a vérifié les arguments des 2 côtés.</p></a></li>']+_li
_une=_sec('<section id="une"'); _jour=_sec('<section id="jour"'); _brev=_sec('<section id="breves"')
_jour=_jour.replace('</ul>',f'<li><a href="@eau"><i>{GOUTTE}</i><div><h3>L’eau</h3><p>Les fleuves en direct, les nappes et les barrages.</p></div>{CHEV}</a></li></ul>',1).replace('class="ra jo"','class="ra jo j4"')
_FL='<svg width="26" height="16" viewBox="0 0 26 16" fill="none" stroke="#0A3439" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M8 2 2 8l6 6M18 2l6 6-6 6"/></svg>'
VILLAGE=f'''<section id="village"><div class="w"><div class="vt"><h2>L’histoire de ton village</h2>
<p>Les 360 communes de Corse ont leur page. On y trouve leur histoire, leurs photos d’hier et d’aujourd’hui, leur population et les comptes de la mairie.</p>
<div class="ch"><label for="q">Ton village</label>{CHAMP%''}</div><p class="vbt"><a class="go" href="/communes/">Voir les 360 communes</a></p></div>
<figure><div class="cmp" id="cmp"><img src="@img/taverna-avant.webp" width="1200" height="1200" alt="La plage de Taverna vue du ciel en 1948"><img src="@img/taverna-2024.webp" width="1200" height="1200" alt="Le port de Taverna vu du ciel en 2024"><b style="left:18px">1948</b><b style="right:18px">2024</b><u aria-hidden="true">{_FL}</u><input id="cx" type="range" min="0" max="100" value="50" aria-label="Comparer Taverna en 1948 et en 2024"></div>
<figcaption class="s">La plage de Taverna est devenue un port, à Santa-Maria-Poggio. Photos IGN.</figcaption></figure></div></section>
'''
_ag=[(x['d'],x['f'] or x['d'],x['gr'],x['n'],x['l'],f'@crs#co{COU.index(x)}') for x in _pr]+[(x['d'],x['f'] or x['d'],x['gr'],x['n'],x['l'],f'@fet#co{i}') for i,x in enumerate(FT_) if x['ok']]
_ag.sort(key=lambda x:(x[0],x[3]))
AGENDA='<section id="courses"><div class="w"><h2>Le sport et les fêtes</h2><ul class="cp3" id="cp3">'+''.join(f'<li data-d="{f.isoformat()}"{" hidden" if i>2 else ""}><a href="{u}"><span class="dj"><b>{g}</b><i>{_MO[d.month-1]}</i></span><span class="cn"><b>{n}</b><span>{l}</span></span></a></li>' for i,(d,f,g,n,l,u) in enumerate(_ag))+f'</ul>\n<p class="bt"><a class="go" href="@crs">Le sport en 2027</a><a class="go" href="@fet">Les fêtes catholiques</a></p></div></section>\n'
COMPTE='''<section id="commune" class="ct1"><div class="w"><div class="cc"><h2>La Corse compte environ</h2>
<div class="c" id="c">369 000</div>
<p>habitants. L’île en gagne 1 de plus toutes les 2&nbsp;h&nbsp;35, le prochain dans <b id="nx" style="white-space:nowrap">…</b></p>
<p class="s">Estimation à partir des chiffres de l’Insee.</p><p class="vbt"><a class="go" href="@pop">La population commune par commune</a></p></div></div></section>
'''
_DEC=f'''<section id="decryptages"><div class="w"><h2>Les décryptages</h2>
<ul class="dq d2">{_li[0]}
{_li[2]}</ul>
<p class="vbt"><a class="go" href="/decryptages/">Voir tous les décryptages</a></p>
<p class="s">Photos, un rorqual commun au Groenland, Aqqa Rosing-Asvid, Wikimedia Commons, CC BY 2.0. Aysegul Aytören, Unsplash.</p></div></section>
'''
ACCUEIL='<div id="al"></div>\n'+_une+'\n'+_jour+'\n'+_brev+'\n'+VILLAGE+_DEC+BLOC_SUIVI.replace('id="suivi"','id="suivi" class="co"')+AGENDA+COMPTE
DECRYPT=fr(f'''<section class="pg dcp"><div class="w"><h1>Les décryptages</h1>
<ul class="dq t4">{"".join(re.sub("h3>","h2>",x) for x in _li)}</ul>
<p class="s">Photos, un rorqual commun au Groenland, Aqqa Rosing-Asvid, Wikimedia Commons, CC BY 2.0, recadrée. La Cerca à Calvi en 2011, Pierre Bona, Wikimedia Commons, CC BY-SA 3.0, recadrée. Aysegul Aytören, Unsplash. Bonifacio en août 1975, Buonasera / Hic et nunc, Wikimedia Commons, CC BY-SA 3.0, recadrée.</p></div></section>
''')+BLOC_SUIVI
def _r1(s,a,b):
    assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b)
HUB=_r1(HUB,'Choisis ton village. Sa population depuis 1936, ses maisons, leurs prix, ses revenus, ses commerces et les comptes de sa mairie.','Chaque village a sa page, avec son histoire, ses photos d’hier et d’aujourd’hui, sa population, le prix des maisons et les comptes de la mairie.')
HUB=_r1(HUB,'<p><a href="/argent-des-mairies/" style="color:inherit">Voir l’argent des 360 mairies</a></p>\n','')
foot=f'''<footer><div class="w fo"><div><a class="logo" href="@home" style="font-size:44px" aria-label="capiscu, retour à l’accueil">{logo}</a>
<nav class="rs" aria-label="Réseaux sociaux">{RS}</nav></div><nav class="fg4" aria-label="Pied de page">'''+''.join(f'<div><b>{n}</b>'+''.join(f'<a href="{b}">{a}</a>' for a,b in S)+'</div>' for n,_,S in _PIED)+'</nav><a class="mlg" href="@ml">Mentions légales</a></div></footer>'
css+='''
.dq.t4{gap:48px 56px}
/* ---- menu à 4 entrées et nouvel accueil */
header nav.n4 a[aria-current]{text-decoration:underline 3px var(--k);text-underline-offset:8px}
.sn{background:var(--p);border-top:1px solid rgba(163,211,218,.22)}.sn nav{gap:20px;justify-content:flex-start}.sn nav a{font-size:15px;color:var(--b);padding:13px 0}.sn nav a[aria-current]{color:#fff;font-weight:700;text-decoration:underline 2px var(--k);text-underline-offset:6px}
@media(max-width:560px){header{top:-48px}header nav.n4{flex-wrap:wrap;gap:0 22px;max-width:350px;margin-right:0;padding-right:0;padding-bottom:7px;-webkit-mask-image:none;mask-image:none}header nav.n4 a{font-size:17px;padding:6px 0 7px}header nav.n4 a:nth-child(3){margin-right:30px}.sn nav{gap:18px;margin:0}.sn nav a{font-size:15px}}
#village{background:var(--p2);color:#fff}#village .vt>p:not(.vbt){margin-top:12px;font-size:18px;line-height:1.45;max-width:32em}#village .ch{margin-top:24px}#village .ch label{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}#village .vbt{margin-top:18px}#village figure{margin:38px 0 0}#village figcaption{margin-top:12px}#village .cmp{margin:0;aspect-ratio:1/1;max-height:none}
.vbt{display:flex;margin-top:22px}.vbt+.s{margin-top:0!important}#decryptages .vbt{margin:6px 0 22px}#courses .bt{margin-top:8px}.go{text-align:center}
#suivi{background:var(--p)}#commune.ct1{background:var(--p2)}#commune .vbt .go{margin-top:4px}
.dcp h2{font-size:clamp(25px,6.6vw,34px);line-height:1.1;margin-top:16px;text-wrap:balance}.dcp .dq{margin-top:28px}
.fo{align-items:start!important}footer nav.fg4{display:grid;grid-template-columns:1fr 1fr;gap:26px 24px;overflow:visible}.fg4 div{display:grid;align-content:start}.fg4 b{font-size:17px;margin-bottom:4px}.fg4 a{color:var(--b);padding:8px 0;font-weight:500}.mlg{font-size:15px;color:var(--b);padding:6px 0}
@media(min-width:561px) and (max-width:759px){header nav.n4{gap:15px;margin-right:0;padding-right:0;-webkit-mask-image:none;mask-image:none}header nav.n4 a{font-size:15.5px}}
@media(max-width:380px){.sn nav{gap:13px}.sn nav a{font-size:14px}}
@media(max-width:700px){#suivi.co .dq{gap:26px;margin:22px 0 24px}#suivi.co .dq a{display:grid;grid-template-columns:118px 1fr;column-gap:16px;align-content:start}#suivi.co .dq img{grid-row:1/5;height:118px;aspect-ratio:1;border-radius:14px}#suivi.co .eta{margin-top:0!important;font-size:15px}#suivi.co h3{font-size:20px;line-height:1.15;margin-top:2px}#suivi.co .dq p:last-child{font-size:15.5px;line-height:1.35;margin-top:5px}}
@media(max-width:959px){#village .cmp{margin:0 calc(50% - 50vw);width:100vw;border-radius:0}}
#commune.ct1{padding-bottom:56px}
@media(min-width:760px){footer .fo{grid-template-columns:minmax(0,300px) minmax(0,1fr)!important}footer .mlg{grid-column:2}footer nav.fg4{grid-template-columns:repeat(4,auto);justify-content:space-between}}
@media(min-width:960px){.sn nav{gap:32px}.sn nav a{font-size:17px;padding:14px 0}#jour .jo.j4{grid-template-columns:repeat(4,minmax(0,1fr));gap:0 40px}
#village .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,520px);gap:0 88px;align-items:center}#village figure{margin:0}#village .vt>p:not(.vbt){font-size:20px}
#commune.ct1 .w{display:block}.dq.d2{grid-template-columns:1fr 1fr}.dcp h2{font-size:27px}}
'''
SITES['site.js']=SITES['site.js'][:-5]+"{const x=$('cx');x&&x.addEventListener('input',()=>$('cmp').style.setProperty('--x',x.value+'%'))}"+SITES['site.js'][-5:]
_page0=None
