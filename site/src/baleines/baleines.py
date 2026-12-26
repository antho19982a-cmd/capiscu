# ===== Décryptage « Le bateau rapide qui inquiète pour les baleines » (aperçu avec BALEINES=1 tant qu'Anthony n'a pas validé)
# Fabrique BALEI (texte) et CSS_BALEI. Réutilise A, barres et TAB. Dessins et carte dans formes.json, produits par flash/cetaces/export_site.py.
import math as _m
K,E_='#FF6B5A','#A3D3DA'
def t(x,y,s,k=13,w=600,c='#fff',a='start'): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{k}" font-weight="{w}" fill="{c}" text-anchor="{a}">{s}</text>'
pl=lambda p:'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in p)
A=lambda u,x:f'<a href="{u}">{x}</a>'
_F=json.load(open(R+'src/baleines/formes.json')); _CR='#FFF6EA'
_PL=lambda k:1/(1+_m.exp(-(-4.886+.414*k/1.852)))   # Vanderlaan et Taggart 2007, vitesse en km/h
assert [round(_PL(x)*10) for x in (16,22,28,44)]==[2,5,8,10] and round(100/(65/3.6),1)==5.5 and 1000/(65/3.6)<60 and 50/(65/3.6)<3
_bal=lambda x,y,w,c,o=1:f'<svg x="{x}" y="{y}" width="{w}" height="{w*_F["bh"]/_F["bw"]:.1f}" viewBox="0 0 {_F["bw"]:.0f} {_F["bh"]:.0f}" opacity="{o}"><path fill="{c}" d="{_F["DB"]}"/></svg>'
_hyd=lambda x,y,w,c=_CR:f'<g transform="translate({x} {y}) scale({w/200:.3f})"><path fill="{c}" d="M2 44H196C190 58 176 66 160 68H22C12 66 6 58 2 44ZM26 40L34 22H150L176 40ZM60 18L66 6H112L122 18ZM84 3V-12H88V3Z"/><path stroke="{c}" stroke-width="6" stroke-linecap="round" fill="none" d="M44 68L36 88M24 88H60M150 66L160 88M142 88H178"/></g>'
_fer=lambda x,y,w,c=_CR:f'<g transform="translate({x:.0f} {y:.0f}) scale({w/100:.3f})"><path fill="{c}" d="M2 30H98L88 48H12ZM16 14H78V27H12ZM28 2H60V11H26ZM66 0H74V12H66Z"/></g>'
_fle=lambda a,b,y:f'<path d="M{a} {y}H{b}M{a+12} {y-11}L{a} {y}L{a+12} {y+11}M{b-12} {y-11}L{b} {y}L{b-12} {y+11}" stroke="{_CR}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
def _mer(y,h,n):
    d=f'M4 {y}'+''.join(f'q19.8 {-6 if k%2==0 else 6} 39.5 0' for k in range(16))
    return f'<defs><linearGradient id="me{n}" x2="0" y2="1"><stop stop-color="#3FA7B0" stop-opacity=".5"/><stop offset="1" stop-color="#3FA7B0" stop-opacity="0"/></linearGradient></defs><path d="{d}V{y+h}H4Z" fill="url(#me{n})"/><path d="{d}" stroke="{_CR}" stroke-width="4" fill="none" stroke-linecap="round"/>'
_ti=lambda x,y,s,z=34,c=K,a='middle',w=800:f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}" letter-spacing="-.03em">{s}</text>'
_so=f'<circle cx="566" cy="42" r="20" fill="{K}"/>'+''.join(f'<path d="M{566+29*_m.cos(q):.1f} {42+29*_m.sin(q):.1f}L{566+39*_m.cos(q):.1f} {42+39*_m.sin(q):.1f}" stroke="{K}" stroke-width="6" stroke-linecap="round"/>' for q in [k*_m.pi/4 for k in range(8)])
_sv=lambda h,lab,x:f'<svg viewBox="0 0 640 {h}" role="img" aria-label="{lab}">{x}</svg>'
D_JOUR=_sv(178,'Le bateau regarde devant lui en plein jour, une baleine est cachée juste sous la surface',_mer(88,90,1)+_hyd(20,34,120)+f'<path d="M172 60H510" stroke="{_CR}" stroke-width="4" stroke-dasharray="1 13" stroke-linecap="round"/>'+_so+_bal(230,108,300,K))
D_EQUI=_sv(178,'Une baleine est à 1 km devant le bateau',_mer(88,90,2)+_hyd(16,34,120)+_bal(478,66,146,K)+_ti(304,64,'1 km',46)+_fle(156,452,128))
D_POSI=_sv(150,'21 navires équipés, aucun n’a ralenti',''.join(_fer(8+q%7*91,8+q//7*48,74) for q in range(21)))
D_DRON=_sv(190,'Un drone vole 100 mètres devant le bateau',_mer(100,90,3)+_hyd(16,46,120)+f'<path d="M530 52L450 188H610Z" fill="{K}" opacity=".3"/>'+_bal(456,122,150,K)+f'<g transform="translate(478 -6) scale(.52)"><path d="M34 62L76 78M166 62L124 78M34 62V46M166 62V46M4 44H64M136 44H196" stroke="{_CR}" stroke-width="11" stroke-linecap="round" fill="none"/><rect x="62" y="62" width="76" height="40" rx="16" fill="{_CR}"/><circle cx="100" cy="108" r="15" fill="{_CR}"/></g>'+_ti(294,78,'100 m',46)+_fle(156,430,140))
# ---- carte du sanctuaire
_pt=lambda k:_F[k]
def _lg(b,q,e): return f'<path d="M{b[0]} {b[1]}Q{q[0]} {q[1]} {e[0]} {e[1]}" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>'
_b=_F['bastia']; _nm=lambda p,dx,dy,n,u,a='start',z=25:f'<text x="{p[0]+dx}" y="{p[1]+dy}" font-size="{z}" font-weight="800" fill="#fff" text-anchor="{a}">{n}'+(f'<tspan x="{p[0]+dx}" dy="24" font-size="21" font-weight="600">{u}</tspan>' if u else '')+'</text>'
CARTE_PEL=f'''<svg viewBox="0 0 {_F['W']} {_F['H']}" role="img" aria-label="Carte du sanctuaire Pelagos. Toute la Corse est dedans. 3 lignes partent de Bastia vers Gênes, Livourne et Civitavecchia."><path d="{_F['terre']}" fill="#1E4A50"/><path d="{_F['pel']}" fill="#247C82"/>'''+''.join(f'<path d="M{a[0]} {a[1]}L{b_[0]} {b_[1]}" stroke="#fff" stroke-width="3" stroke-linecap="round"/>' for a,b_ in _F['lim'])+f'''<path d="{_F['corse']}" fill="#C7E3E7"/>'''+_lg(_b,_F['l1'][0],_F['livourne'])+_lg(_b,_F['l1'][1],_F['genes'])+_lg(_b,_F['l1'][2],_F['civi'])+''.join(f'<circle cx="{_F[k][0]}" cy="{_F[k][1]}" r="5.5" fill="#fff"/>' for k in ('bastia','livourne','genes','civi'))+_nm(_F['livourne'],13,2,'Livourne','2 h 15')+_nm(_F['genes'],-12,6,'Gênes','3 h 30','end')+_nm(_F['civi'],62,42,'Civitavecchia','3 h 15','end')+_nm(_b,-13,-7,'Bastia','','end',28)+f'<text x="76" y="{_b[1]-58}" font-size="25" font-weight="800" fill="#fff">Sanctuaire</text><text x="76" y="{_b[1]-32}" font-size="25" font-weight="800" fill="#fff">Pelagos</text></svg>'
# ---- la courbe, reprise par baleines.js
_x=lambda k:8+k*344/70; _y=lambda p:182-p*150
_cp=[(_x(i/2),_y(_PL(i/2))) for i in range(141)]
COURBE=f'''<svg id="cbe" viewBox="0 0 360 214" role="img" aria-label="Risque qu’un choc soit mortel pour une grande baleine selon la vitesse du bateau. 2 sur 10 à 16 km/h, 5 sur 10 à 22 km/h, 8 sur 10 à 28 km/h, presque 10 sur 10 à partir de 44 km/h."><defs><linearGradient id="gcb" x2="0" y2="1"><stop stop-color="{K}" stop-opacity=".5"/><stop offset="1" stop-color="{K}" stop-opacity=".04"/></linearGradient></defs>
<rect x="{_x(19):.0f}" y="32" width="{_x(24)-_x(19):.0f}" height="150" fill="#fff" opacity=".17"/><rect x="{_x(28):.0f}" y="32" width="{_x(41)-_x(28):.0f}" height="150" fill="#fff" opacity=".08"/>
<path d="{pl(_cp)}V182H8Z" fill="url(#gcb)"/><path d="M8 182H352" stroke="{E_}" stroke-opacity=".5"/><path d="{pl(_cp[:89])}" fill="none" stroke="{K}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/><path d="M{_cp[88][0]+9:.1f} {_y(1):.1f}H352" stroke="{K}" stroke-width="4" stroke-dasharray="1 8" stroke-linecap="round"/>
{t(_x(21.5),24,'conseillé',13,700,E_,'middle')}{t(_x(36),24,'ferries',13,700,E_,'middle')}{''.join(t(_x(k),204,str(k),14,700,E_,'middle') for k in (16,28,44))}{t(354,204,'65 km/h',14,700,E_,'end')}
<path id="cbl" d="M{_x(65):.1f} 32V182" stroke="#fff" stroke-width="1.5" stroke-dasharray="2 6"/><circle id="cbp" cx="{_x(65):.1f}" cy="{_y(1):.1f}" r="8" fill="#fff" stroke="#0A3439" stroke-width="3"/></svg>'''
OUTIL=f'''<div class="ov" id="ov"><div class="ovr"><div><b id="ov1">presque 10 sur 10</b><span>Baleines tuées si le bateau en percute une</span></div><div><b id="ov2">1 h 45</b><span>De Bastia à Livourne, en mer</span></div><div><b id="ov3">2,8 secondes</b><span>Pour parcourir 50 mètres</span></div></div>
{COURBE}
<label for="vit">Vitesse du bateau, <b id="ov0">65 km/h</b></label><input id="vit" type="range" min="10" max="65" step="1" value="65">
<div class="ch2" role="group" aria-label="Vitesses repères"><button type="button" data-v="22" aria-pressed="false">Conseillée</button><button type="button" data-v="33" aria-pressed="false">Ferry</button><button type="button" data-v="65" aria-pressed="true">Cors’Express</button></div>
<p class="s">Risque calculé avec le modèle de Vanderlaan et Taggart, tracé jusqu’à 44 km/h dans leur étude et prolongé ici en pointillé. Trajet de 116 km à vitesse constante, sans les manœuvres au port ni le mauvais temps. La compagnie, elle, annonce 2 h 15.</p></div>'''
SILH='<div class="sil" id="sil" role="img" aria-label="33 rorquals, dont 17 pour l’estimation basse">'+''.join(f'<svg viewBox="0 0 {_F["bw"]:.0f} {_F["bh"]:.0f}"{" class=x" if i>16 else ""}><use href="#bln"/></svg>' for i in range(33))+'</div>'
ECHELLE=f'<svg viewBox="-6 -6 {_F["bw"]+12:.0f} {_F["bh"]+12:.0f}" role="img" aria-label="Un rorqual de 20 mètres et un plongeur à la même échelle"><path fill="{_CR}" d="{_F["DB"]}"/><path fill="#0A3439" fill-rule="evenodd" d="{_F["DL"]}"/><path fill="{K}" d="{_F["DP"]}"/></svg>'
_mes=lambda n,st,des,x:f'<li><div class="bqt"><h3>{n}</h3><b>{st}</b></div>{des}{x}</li>'
BALEI=f'''<article class="art vx bq">
<svg width="0" height="0" style="position:absolute;width:0;height:0;overflow:hidden" aria-hidden="true" focusable="false"><defs><path id="bln" d="{_F["DB"]}"/></defs></svg>
<div class="ph"><img src="@img/rorqual.jpg" srcset="@img/rorqual.jpg 1200w, @img/rorqual-grand.webp 2400w" sizes="100vw" alt="Un rorqual commun souffle à la surface, vu du ciel" width="1200" height="800"></div>
<div class="tx te"><h1>Le bateau rapide qui inquiète pour les baleines</h1>
<p class="chapo">Au printemps 2027, un bateau pouvant atteindre 65 km/h doit relier Bastia à l’Italie. La Corse y gagnerait du temps. Des associations y voient un danger pour les baleines. On a vérifié les arguments des 2 côtés, puis cherché ce qui marche vraiment.</p>
<ul class="es"><li>Bastia-Livourne se ferait en 2 h 15, contre environ 4 h 30 en ferry.</li><li>À 65 km/h, un choc serait presque toujours mortel pour une baleine.</li><li>Quand on ne peut pas contourner les baleines, ralentir est la seule mesure prouvée.</li></ul>
<p class="s dt">Capiscu, 26 décembre 2026. @mn minutes de lecture.</p></div>
<div class="tx bl"><div class="ba"><h2>Un bateau qui se soulève au-dessus de l’eau</h2>
<p>Le Christine L est un hydroptère de 32 mètres. Sous sa coque, des ailes appelées foils le soulèvent quand il prend de la vitesse. La coque ne frotte presque plus dans l’eau, et le bateau peut atteindre 35 nœuds, soit 65 km/h.</p>
<p>Il peut transporter 219 passagers, sans voiture. La compagnie Cors’Express, créée à Bastia début 2026, prévoit jusqu’à 24 traversées par semaine en haute saison, à partir de 39,99 € l’aller.</p></div>
<figure class="fi"><img src="@img/hydroptere.webp" width="1300" height="780" loading="lazy" alt="Un hydroptère lancé à pleine vitesse, la coque soulevée au-dessus de l’eau"><figcaption>Un autre hydroptère, en Italie. Petr Vykoukal, Wikimedia Commons, CC BY 2.5, recadrée.</figcaption></figure></div>
<div class="tx bl"><div class="ba"><h2>Ce que la Corse y gagnerait</h2>
<p>Du temps, d’abord. Vers Livourne, la traversée serait environ 2 fois plus courte qu’en ferry. Un aller-retour dans la journée deviendrait plus facile, sans attendre l’embarquement des voitures.</p>
<p>La compagnie dit vouloir compléter les ferries et mieux relier l’île aux grands ports italiens. Selon Paroles de Corse, les Italiens sont les premiers touristes étrangers de l’île.</p></div>
{barres([('Cors’Express',2.25,1),('Ferry',4.5,0)],4.5,'Durée de Bastia à Livourne. Durée annoncée par la compagnie, et durée habituelle en ferry selon les comparateurs.',' h').replace('>2,25 h<','>2 h 15<').replace('>4,5 h<','>4 h 30<')}</div>
<div class="tx lg cm"><div class="ci"><h2>La Corse est au cœur d’un sanctuaire</h2>
<p>Le sanctuaire Pelagos a été créé en 1999 par la France, l’Italie et Monaco pour protéger les baleines et les dauphins. Il couvre 87 500 km², 10 fois la surface de la Corse, et l’île est entièrement dedans.</p>
<p>Le mot peut tromper. Les bateaux ont le droit d’y passer, et des ferries le traversent déjà chaque jour, entre 28 et 41 km/h. Les 3 lignes prévues partiraient de Bastia, en plein milieu.</p></div>
<figure class="map3">{CARTE_PEL}<figcaption>Limites de l’accord Pelagos. Tracés indicatifs et durées annoncées par la compagnie.</figcaption></figure></div>
<div class="tx hs"><h2>2 géants menacés vivent ici</h2></div>
<div class="tx ech"><figure>{ECHELLE}<figcaption>Un rorqual de 20 mètres et un plongeur, à la même échelle. D’après Chris Huh, CC BY-SA 3.0.</figcaption></figure></div>
<div class="tx du"><div><h3>Le rorqual commun</h3>
<p>C’est le 2e plus grand animal du monde, derrière la baleine bleue. Il mesure environ 20 mètres et vit en moyenne 80 ans. Un comptage de 2018 estime qu’il y en a environ 3 300 en Méditerranée.</p></div>
<div><h3>Le cachalot</h3>
<p>Le même comptage en estime environ 2 700, avec une grosse marge d’erreur, de 1 700 à 4 100. Il plonge en moyenne 45 minutes, puis reste environ 9 minutes à la surface pour respirer. C’est là qu’un bateau peut le toucher.</p></div></div>
<div class="tx du d2b"><div><p>En Méditerranée, les 2 espèces sont classées en danger. Et leur rôle dépasse leur propre survie. Leurs déjections apportent du fer et de l’azote au plancton, qui nourrit le krill, puis les poissons.</p></div></div>
<div class="tx ill"><figure><img src="@img/cachalots.webp" width="1600" height="900" loading="lazy" alt="Une mère cachalot et son petit nagent sous l’eau"><figcaption>Une mère cachalot et son petit, à l’île Maurice. Gabriel Barathieu, Wikimedia Commons, CC BY-SA 2.0.</figcaption></figure></div>
<div class="tx bl"><div class="ba"><h2>Des bateaux en tuent déjà</h2>
<p>Les collisions sont la première cause de mort non naturelle des grandes baleines en Méditerranée. Personne ne peut les compter une par une, parce que beaucoup de corps coulent sans être vus.</p>
<p>Des chercheurs ont donc fait une estimation à partir des rorquals échoués entre 2012 et 2018. Elle va de 17 à 33 morts par an dans le nord-ouest de la Méditerranée.</p>
<div class="ch2" role="group" aria-label="Estimation affichée" id="est"><button type="button" data-v="17" aria-pressed="false">17, estimation basse</button><button type="button" data-v="33" aria-pressed="true">33, estimation haute</button></div>
<p class="cl" id="esl" aria-live="polite">Avec les collisions confirmées et celles qui sont seulement suspectées, on arrive à 33 rorquals tués par an.</p></div>
<figure class="fsil">{SILH}<figcaption>1 dessin pour 1 rorqual tué chaque année. Sèbe et autres, 2023.</figcaption></figure></div>
<div class="tx pho2"><figure><img src="@img/survivor.webp" width="1693" height="714" loading="lazy" alt="Le dos d’un cachalot avec une entaille profonde"><figcaption>Survivor a le dos entaillé par une hélice. Ce cachalot a été revu en Méditerranée en juillet 2026. © V&amp;F Sarano / Longitude 181</figcaption></figure>
<figure><img src="@img/athos.webp" width="1181" height="736" loading="lazy" alt="La queue d’un cachalot, amputée à gauche"><figcaption>Athos a perdu une partie de la queue. Il a été observé en septembre 2026. L’association ne précise pas la cause. © V&amp;F Sarano / Longitude 181</figcaption></figure></div>
<div class="tx bl"><div class="ba"><h2>La Corse a déjà connu ces vitesses</h2>
<p>Ce ne serait pas une première. En 1996, la SNCM a mis en service 2 navires à grande vitesse entre Nice et la Corse, l’Asco et l’Aliso, à 69 km/h. Le Liamone, encore plus rapide, a suivi en 2000.</p>
<p>2 collisions avec des cétacés sont connues sur la ligne Ajaccio-Nice. En août 1998, l’Asco a heurté un rorqual. La coque a été enfoncée et le navire a pris l’eau, avec environ 413 passagers à bord. Le 2 août 1999, l’Aliso a percuté un autre cétacé au large de la Corse et a dû se dérouter vers L’Île-Rousse.</p></div>
{TAB(['','Vitesse','Vers la Corse'],[(('Asco','69 km/h','1996-2005'),0),(('Aliso','69 km/h','1996-2004'),0),(('Liamone','78 km/h','2000-2009'),0),(('Christine L','65 km/h','prévu en 2027'),1)],'Vitesses de service, et vitesse maximale pour le Christine L. Archives de presse et Wikipédia.')}
<div class="bb dd"><div><h3>Le danger existe aussi pour les passagers</h3><p>Aucun blessé n’a été signalé dans ces 2 accidents. Mais ils montrent qu’un choc à cette vitesse peut abîmer le bateau, et pas seulement l’animal.</p></div>
<div><h3>Pourquoi ces navires ont disparu</h3><p>Le Liamone a été retiré après l’été 2009 parce qu’il consommait trop de carburant. La protection des baleines n’y était pour rien. Ces navires de plus de 100 mètres embarquaient des voitures, et n’avaient rien à voir en taille avec le Christine L.</p></div></div></div>
<div class="tx hs"><h2>Essaie toi-même, la vitesse change tout</h2><p>Fais glisser le curseur. Plus le bateau va vite, plus le trajet est court, et plus un choc risque d’être mortel.</p></div>
<div class="tx">{OUTIL}</div>
<div class="tx du"><div><h3>Pourquoi la vitesse compte autant</h3>
<p>Elle joue 2 fois. Le choc est plus violent, et tout le monde a moins de temps pour réagir, l’équipage comme la baleine.</p>
<p>Elle fait aussi du bruit, ce qui gêne les cétacés pour communiquer et se nourrir. Selon une étude de 2019, si tous les navires du monde ralentissaient de 10 %, l’énergie du bruit baisserait d’environ 40 % et le risque de collision de moitié. Son auteur travaille pour IFAW, une association de protection des animaux.</p></div>
<div><h3>Ce que cette courbe ne dit pas</h3>
<p>Elle montre le risque de mourir si un choc a lieu. Elle ne dit pas combien de chocs auraient lieu.</p>
<p>Elle repose sur 47 collisions passées, et suppose un navire bien plus lourd que la baleine. On n’a trouvé aucune étude publiée sur un hydroptère de cette taille. Les associations pensent que ses foils le rendent plus dangereux. La compagnie répond qu’il faut tenir compte de sa maniabilité. Aucune des 2 idées n’est démontrée.</p></div></div>
<div class="tx hs"><h2>Ce que propose la compagnie</h2><p>Cors’Express ne conteste pas le lien entre la vitesse et le danger. Elle promet 4 mesures. On les a regardées une par une.</p></div>
<div class="tx"><ol class="mes">
{_mes('Naviguer seulement de jour','Faisable',D_JOUR,'<p>On voit mieux que de nuit, c’est un vrai plus. Mais une baleine peut être juste sous la surface sans qu’on la voie, et un cachalot passe l’essentiel de son temps en plongée.</p>')}
{_mes('Former l’équipage à guetter','Faisable',D_EQUI,'<p>Une surveillance continue est prévue. Mais à 65 km/h, le bateau parcourt 1 km en moins d’1 minute. Il faut repérer la baleine de loin, décider, puis manœuvrer.</p>')}
{_mes('Partager les positions des baleines','Existe déjà',D_POSI,'<p>Le système s’appelle REPCET. Quand un navire signale une baleine, les autres sont prévenus. À l’été 2018, une étude pour le WWF a suivi 21 navires équipés dans le sanctuaire. Aucun n’avait ralenti ni changé de route dans les zones à risque. Elle ne porte que sur un été, et ne dit pas si les équipages étaient plus attentifs.</p>')}
{_mes('Envoyer un drone devant','À l’essai',D_DRON,'<p>Le drone doit voler 50 à 100 mètres devant et repérer la chaleur des animaux. À 65 km/h, le bateau parcourt 100 mètres en moins de 6 secondes. Les premiers essais ont eu lieu à Ajaccio en novembre 2026, sans résultat publié pour l’instant. Son autonomie n’est pas précisée, alors que les traversées dureraient de 2 h 15 à 3 h 30.</p>')}
</ol></div>
<div class="tx du"><div><h3>Une promesse de plus, sans chiffre</h3>
<p>La compagnie dit aussi que le bateau adaptera sa vitesse et sa route si une baleine est repérée. Elle ne précise pas à quelle vitesse il descendrait.</p></div>
<div><h3>Des efforts réels</h3>
<p>Elle a adhéré à REPCET sans y être encore obligée, et se dit prête à accueillir des biologistes à bord. Même les associations encouragent ce type de mesures. Pour elles, le problème est qu’elles ne compensent pas la vitesse.</p></div></div>
<div class="tx hs"><h2>Les arguments des 2 côtés</h2></div>
<div class="tx pc"><section><h3>Pour le projet</h3><ul><li>Un trajet environ 2 fois plus court vers Livourne.</li><li>Une liaison pour les piétons, à partir de 39,99 €.</li><li>Une compagnie créée à Bastia, qui veut ouvrir l’île vers l’Italie.</li><li>Des traversées de jour, un équipage formé et une détection à l’étude.</li><li>Des navires aussi rapides ont déjà relié la Corse.</li></ul></section>
<section><h3>Contre le projet</h3><ul><li>Un choc serait presque toujours mortel pour une baleine.</li><li>Les lignes traversent un sanctuaire créé pour les protéger.</li><li>Les 2 espèces concernées sont déjà en danger.</li><li>L’efficacité des mesures prévues n’est pas démontrée.</li><li>2 collisions ont eu lieu avec les anciens navires rapides.</li></ul></section></div>
<div class="tx du"><div><h3>Ce que demandent les associations</h3>
<p>Le 28 août 2026, une première tribune demandait d’interdire le Christine L dans le sanctuaire et de lui refuser le pavillon français. En novembre, 17 organisations, dont l’association corse Mare Vivu, sont allées plus loin. Elles veulent interdire la navigation à grande vitesse dans toutes les eaux françaises de Méditerranée, y compris pour les grands yachts.</p></div>
<div><h3>Ce que répond la compagnie</h3>
<p>Elle a jugé la première demande « particulièrement radicale » et regrette de ne pas avoir été contactée avant. Elle propose de travailler avec les associations, les chercheurs et l’État, et demande une évaluation sur des bases scientifiques.</p></div></div>
<div class="tx bl"><div class="ba"><h2>Ce qui a marché ailleurs</h2>
<p>Dans le golfe de Hauraki, en Nouvelle-Zélande, les navires tuaient un peu plus de 2 baleines par an. À partir de 2013, on leur a demandé de ralentir, sans les obliger. Leur vitesse moyenne est passée de 24 à 19 km/h, et le risque qu’un choc soit mortel a presque été divisé par 2.</p>
<p>Aux États-Unis, la limite est obligatoire depuis 2008 dans certaines zones et à certaines saisons, à 19 km/h. Les chercheurs estiment que le risque de mort par collision y a baissé de 80 à 90 %.</p></div>
{barres([('Avant, à 24 km/h',51,0),('Après, à 19 km/h',26,1)],51,'Risque qu’un choc soit mortel dans le golfe de Hauraki. Ebdon et autres, 2020.')}
<div class="bb dd"><div><h3>Même là-bas, ce n’est pas parfait</h3><p>Aux États-Unis, l’administration a constaté en 2020 que les morts avaient baissé, mais que les blessures graves, elles, avaient augmenté. Ralentir réduit le danger, sans le supprimer.</p></div>
<div><h3>L’avis des experts</h3><p>Pour les pays de l’accord Accobams, qui protège les cétacés en Méditerranée, le mieux est de séparer la route des bateaux et celle des baleines. Quand c’est impossible, réduire la vitesse est la seule mesure démontrée contre les chocs mortels.</p></div></div></div>
<div class="tx du"><div><h2>Le vrai problème</h2>
<p>Dans le nord-ouest de la Méditerranée, il est déjà conseillé de descendre entre 19 et 24 km/h là où des baleines sont signalées. Ce n’est pas obligatoire.</p>
<p>Si le Christine L faisait tout le trajet à cette vitesse, il mettrait plus de 5 heures pour aller à Livourne. Plus longtemps qu’un ferry. Le projet perdrait son intérêt.</p></div>
<div><h3>La question n’est donc pas seulement oui ou non</h3>
<p>Entre 65 km/h partout et 22 km/h partout, il y a des choix à faire. Où ralentir, à quelle saison, à quelle vitesse, et qui contrôle. C’est exactement ce que personne n’a encore fixé.</p>
<p class="ex2">Et la question se pose aussi pour les ferries, qui vont déjà plus vite que la vitesse conseillée.</p></div></div>
<div class="tx hs"><h2>Et maintenant ?</h2></div>
<div class="tx"><ol class="fri">
<li><time>10 août 2026</time><p>Le Christine L arrive à Bastia. Les premières traversées étaient prévues pour l’été.</p></li>
<li><time>28 août 2026</time><p>Des associations demandent de l’interdire dans le sanctuaire.</p></li>
<li><time>Septembre 2026</time><p>Un contrôle relève plusieurs points à corriger. Le bateau est immobilisé.</p></li>
<li><time>23 novembre 2026</time><p>L’État crée une commission pour protéger les cétacés.</p></li>
<li><time>30 novembre 2026</time><p>L’immobilisation est levée.</p></li>
<li class="av"><time>D’ici mars 2027</time><p>La commission doit proposer ses premières mesures.</p></li>
<li class="av"><time>Avril 2027</time><p>Cors’Express vise ses premières traversées avec des passagers.</p></li></ol>
<p class="aps">Des règles obligatoires sont possibles, mais pas décidées. L’État dit les envisager après une étude, et avec l’Italie, l’Espagne et Monaco.</p></div>
<div class="tx bl"><div class="ba"><h2>Ce qu’il faut retenir</h2>
<p class="ccl">Personne n’a encore démontré qu’on peut aller aussi vite sans danger pour les baleines</p>
<p>Le projet a un intérêt réel, et la compagnie ne nie pas le problème. Mais aucune des solutions qu’elle propose n’a prouvé qu’elle suffit à 65 km/h.</p>
<p>La seule qui a fait ses preuves est de ralentir, et c’est aussi celle qui remet le plus en cause le projet. La réponse dépendra surtout des règles attendues au printemps.</p></div>
<ul class="q"><li><b>On sait</b> que la vitesse rend les chocs plus mortels.</li><li><b>On sait</b> que ralentir a fait baisser le risque ailleurs.</li><li><b>On estime</b> que 17 à 33 rorquals meurent percutés chaque année.</li><li><b>On ne sait pas</b> combien de chocs ce bateau provoquerait.</li><li><b>On ne sait pas</b> si le drone fonctionnera à cette vitesse.</li><li><b>On ne sait pas</b> si une limite deviendra obligatoire.</li></ul></div>
<div class="tx"><p class="fin">Tu mettrais 2 heures de plus pour protéger les baleines ?</p>
<button class="go" id="pt" type="button">Partager le décryptage</button>
<a class="lire" href="@vie"><span class="s">À lire aussi</span><b>En Corse, on vit plus vieux malgré la pauvreté</b></a>
<details class="so"><summary>Comment on a calculé</summary><div class="src">
<p>Le risque de mort vient de la formule publiée par Vanderlaan et Taggart en 2007. Leur graphique s’arrête à 24 nœuds, soit 44 km/h. L’étude indique que le risque se rapproche de 100 % au-delà de 15 nœuds, soit 28 km/h. On a prolongé la courbe jusqu’à 65 km/h, la vitesse maximale du Christine L.</p>
<p>Les temps de trajet supposent 116 km de Bastia à Livourne, à vitesse constante. Ils servent à comparer, pas à prévoir un horaire. À 22 km/h, le milieu de la vitesse conseillée, on trouve 5 h 15.</p>
<p>Pour les morts par collision, l’étude de 2023 part des rorquals échoués et de la part des corps qui arrivent jusqu’à la côte, estimée à moins de 5 %. Avec les seules collisions confirmées, elle trouve 17 morts par an. En ajoutant les collisions suspectées, 33.</p>
<p>Le comptage de 2018 a été corrigé pour les rorquals qui étaient sous l’eau au passage des avions. Sans correction, il en donnait environ 1 700. C’est pour cela qu’on lit parfois ce chiffre.</p>
<p>Pour les collisions de 1998 et 1999, on a suivi les articles de presse de l’époque. Wikipédia attribue les 2 à l’Aliso, alors que la presse parlait de l’Asco pour la première.</p>
<p>Les vitesses en nœuds sont converties en km/h, avec 1 nœud pour 1,852 km/h.</p></div></details>
<details class="so"><summary>Sources</summary><ul class="src">
<li>{A("https://www.corsenetinfos.corsica/Des-associations-appellent-a-interdire-les-navires-a-grande-vitesse-en-Mediterranee-pour-preserver-les-cetaces_a94188.html","Corse Net Infos, l’appel des 17 organisations")}, 25 décembre 2026</li>
<li>{A("https://www.corsenetinfos.corsica/Avant-meme-ses-premieres-rotations-le-navire-a-grande-vitesse-de-Cors-Express-suscite-des-inquietudes-pour-les-cetaces_a92471.html","Corse Net Infos, la réponse de Cors’Express")}, septembre 2026</li>
<li>{A("https://www.corsenetinfos.corsica/La-compagnie-maritime-Cors-Express-veut-tester-un-drone-detecteur-de-cetaces-a-bord-du-Christine-L_a94140.html","Corse Net Infos, le drone sur le Christine L")}, décembre 2026</li>
<li>{A("https://www.corsenetinfos.corsica/Au-large-de-la-Corse-les-navires-pourront-bientot-eviter-les-collisions-avec-les-baleines-grace-a-des-drones_a93541.html","Corse Net Infos, les essais du drone à Ajaccio")}, novembre 2026</li>
<li>{A("https://stampa-paese.com/actus-societe/article/bastia-apres-une-annee-2026-mouvementee-corsexpress-met-le-cap-sur-avril-2027","Stampa Paese, le calendrier de Cors’Express")}, décembre 2026</li>
<li>{A("https://www.parolesdecorse.fr/corsexpress-le-transport-nouvelle-vague/","Paroles de Corse, le projet de la compagnie")}, 2026</li>
<li>{A("https://www.longitude181.org/2026/11/27/tribune-navires-grande-vitesse-fin-des-cetaces-en-mediterranee/","Longitude 181, le texte de la tribune")}, novembre 2026</li>
<li>{A("https://pelagos-sanctuary.org/pelagos-agreement","Accord Pelagos, création et surface du sanctuaire")}</li>
<li>{A("https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1748-7692.2006.00098.x","Vanderlaan et Taggart, vitesse et mortalité des collisions")}, Marine Mammal Science, 2007</li>
<li>{A("https://archimer.ifremer.fr/doc/00825/93687/122246.pdf","Sèbe et autres, rorquals tués par collision")}, Ocean and Coastal Management, 2023</li>
<li>{A("https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2023.1270513/full","Panigada et autres, comptage des cétacés de 2018")}, Accobams, 2024</li>
<li>{A("https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2024.1164026/full","Boisseau et autres, comptage des cachalots de 2018")}, Accobams, 2024</li>
<li>{A("https://www.researchgate.net/publication/250020601_Diving_and_Feeding_Behaviour_of_Sperm_Whales_Physeter_macrocephalus_in_the_Northwestern_Mediterranean_Sea","Étude sur les plongées des cachalots dans le nord-ouest de la Méditerranée")}, 2004</li>
<li>{A("https://pelagos-sanctuary.org/fr/especes/","Sanctuaire Pelagos, fiche du rorqual commun")}</li>
<li>{A("https://accobams.org/wp-content/uploads/2020/01/SC13.Inf14_Study-REPCET-Pelagos-Sanctuary.pdf","Quiet-Oceans pour le WWF, étude sur REPCET")}, 2019</li>
<li>{A("https://accobams.org/wp-content/uploads/2023/01/MOP8.Doc31_Annex13_Res8.18.pdf","Accobams, résolution 8.18 sur les collisions")}, 2022</li>
<li>{A("https://wwwcdn.imo.org/localresources/en/publications/Documents/Supplements/English/QA545E_supplement_February2024_PQ.pdf","Organisation maritime internationale, vitesse conseillée")}, 2023</li>
<li>{A("https://www.sciencedirect.com/science/article/abs/pii/S0964569119309044","Ebdon et autres, le golfe de Hauraki")}, 2020</li>
<li>{A("https://esajournals.onlinelibrary.wiley.com/doi/10.1890/ES13-00004.1","Conn et Silber, la limite de vitesse aux États-Unis")}, 2013</li>
<li>{A("https://media.fisheries.noaa.gov/2021-01/FINAL_NARW_Vessel_Speed_Rule_Report_Jun_2020.pdf","NOAA, bilan de la limite de vitesse")}, 2020</li>
<li>{A("https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2019.00505/full","Leaper, vitesse, bruit et collisions")}, 2019</li>
<li>{A("https://fr.wikipedia.org/wiki/NGV_Aliso","Wikipédia, NGV Aliso")}, {A("https://fr.wikipedia.org/wiki/NGV_Asco","NGV Asco")} et {A("https://fr.wikipedia.org/wiki/NGV_Liamone","NGV Liamone")}</li>
<li>{A("http://xav99.chez.com/ngvsncm.htm","Archives de presse sur les navires rapides de la SNCM")}, 1996 à 1999</li>
<li>{A("https://www.premar-mediterranee.gouv.fr/communiques-presse","Préfecture maritime de la Méditerranée, création de la commission")}, novembre 2026</li>
<li>{A("https://www.info.gouv.fr/upload/media/mixed/0001/18/481dc000b85af0eae1d9f39dfe672cbfa687d116.pdf","Secrétariat général de la mer, orientations 2026")}, novembre 2026</li>
<li>{A("https://www.directferries.fr/bastia_livourne_ferry.htm","Direct Ferries, durée habituelle de Bastia-Livourne")}</li>
<li>{A("https://baleinesendirect.org/","Baleines en direct")}, le rôle des baleines dans la mer</li>
<li>Photo du haut de page, un rorqual commun au Groenland, Aqqa Rosing-Asvid, Wikimedia Commons, CC BY 2.0. Photo d’illustration.</li>
<li>Photos de Survivor et d’Athos publiées avec l’accord de Longitude 181. L’association fait partie des signataires de la tribune contre la grande vitesse.</li>
</ul></details>
<p class="s">Une erreur, une précision ? Écris à <a href="https://www.instagram.com/capiscu.corsica/">Capiscu sur Instagram</a>, on corrige et on l’indique dans l’article.</p>
</div></article>'''
_mots=len(re.sub(r'<[^>]+>',' ',re.sub(r'<svg.*?</svg>','',BALEI[:BALEI.index('class="so"')],flags=re.S)).split()); BALEI=BALEI.replace('@mn',str(max(1,round(_mots/210)))); print('baleines',_mots,'mots')
BALEI=''.join(x if x.startswith('<') else re.sub(r'(\d) (?=\d{3}(?!\d))','\\1\u00a0',re.sub(r' (?=[%?»€])|(?<=«) |(?<=\d) (?=(?:h|ans|an|km|km²|m|mètres|minutes|minute|secondes|fois|nœuds|sur)\b)','\u00a0',x)) for x in re.split(r'(<[^>]+>)',BALEI))
CSS_BALEI='''
/* ---- décryptage baleines */
.bq .ph img{object-position:62% 46%}.bq .fi{margin:26px 0 0}.bq .fi img,.pho2 img{display:block;width:100%;height:auto;border-radius:16px}.bq figcaption{margin-top:10px}
.bq .bar b{white-space:nowrap}.map3{margin:22px 0 0}.map3 svg,.ech svg,.mes svg,.ov svg{display:block;width:100%;height:auto}.map3 text{paint-order:stroke;stroke:rgba(10,52,57,.55);stroke-width:4px;stroke-linejoin:round}
.ech figure{margin:18px 0 6px}.bq .hs+.ech{margin-top:0}.ovr b,.ovr span{min-width:0}.d2b p{margin-top:22px}.bq .ch2{margin-top:20px}.bq .cl{font-weight:700;margin-top:16px;min-height:4.7em}
.fsil{margin:20px 0 0}.sil{display:grid;grid-template-columns:repeat(5,1fr);gap:18px 12px}.sil svg{width:100%;height:auto;fill:var(--k);transition:opacity .35s}.sil[data-n="17"] .x{opacity:.16}
.pho2{display:grid;gap:26px;margin-top:44px!important}.pho2 figure{margin:0}
.ov{margin-top:22px}.ovr{display:grid;gap:2px 20px;grid-template-columns:1fr 1fr}.ovr div:first-child{grid-column:1/-1}.ovr b{display:block;font-size:clamp(24px,7.2vw,30px);line-height:1.1;font-weight:800;letter-spacing:-.04em;white-space:nowrap;font-variant-numeric:tabular-nums}.ovr div:first-child b{font-size:clamp(40px,11vw,64px);letter-spacing:-.05em;color:var(--k)}.ovr span{display:block;font-size:16px;line-height:1.3;color:var(--b);margin:3px 0 14px}
.ov label{display:block;font-size:20px;font-weight:600;margin-top:10px}.ov label b{font-variant-numeric:tabular-nums}.ov input{display:block;width:100%;height:48px;margin:2px 0 0;accent-color:var(--k);cursor:pointer}.ov .s{margin-top:18px}
.mes{list-style:none;margin:8px 0 0;padding:0}.mes li{padding:26px 0 24px;border-top:1px solid rgba(163,211,218,.28)}.mes li:last-child{border-bottom:1px solid rgba(163,211,218,.28)}.bqt{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:baseline;gap:14px;margin-bottom:16px}.art .mes .bqt h3{margin:0!important}.bqt b{color:var(--k);font-size:18px;white-space:nowrap}.mes p{margin-top:14px}
.bq .pc{display:grid;gap:14px 0}.bq .pc section{padding:0;background:none}.pc ul{list-style:none;margin:0;padding:0}.pc li{padding:13px 0;border-top:1px solid rgba(163,211,218,.28);line-height:1.4}.art .pc h3{margin-top:18px!important}.pc section:last-child h3{color:var(--k)}
.fri{list-style:none;margin:14px 0 0;padding:0 0 0 30px;position:relative}.fri::before{content:"";position:absolute;left:7px;top:12px;bottom:30px;width:3px;background:rgba(163,211,218,.35)}.fri li{position:relative;padding:0 0 22px}.fri li::before{content:"";position:absolute;left:-30px;top:7px;width:17px;height:17px;border-radius:50%;background:#fff}.fri .av::before{background:var(--k)}.fri time{font-weight:800;font-size:22px;letter-spacing:-.025em}.fri .av time{color:var(--k)}.fri p{margin:2px 0 0}
@media(min-width:960px){.bq .ph img{object-position:60% 44%}.map3{margin:0}.bq .ech{margin-top:10px}.ech figure{max-width:1000px;margin:0 auto 20px}.pho2{grid-template-columns:2.371fr 1.605fr;align-items:start;gap:32px;margin-top:88px!important}
.ov svg{max-width:640px;margin:14px auto 6px}.ov{max-width:1000px;margin:26px auto 0}.ovr{grid-template-columns:2fr 1fr 1fr;gap:2px 40px}.ovr div:first-child{grid-column:auto}.ovr div:first-child b{font-size:58px}.ovr b{font-size:40px;line-height:62px}.ov input{height:56px}.ov+.du,.bq .tx:has(.ov)+.du{margin-top:64px}
.mes{display:grid;grid-template-columns:1fr 1fr;gap:0 72px}.mes li:nth-last-child(2){border-bottom:1px solid rgba(163,211,218,.28)}.bqt b{font-size:20px}.bq .pc{grid-template-columns:1fr 1fr;gap:0 72px}.d2b>div{max-width:40em}
.fri{display:grid;grid-template-columns:repeat(4,1fr);gap:34px 40px;padding:0}.fri::before{display:none}.fri li{padding:28px 0 0;border-top:3px solid rgba(163,211,218,.35)}.fri li::before{left:0;top:-10px}.aps{margin-top:34px;max-width:40em}.fsil{margin:0!important}.sil{gap:24px 18px}}
'''
