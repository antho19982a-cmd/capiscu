# Décryptage « Le peuple corse peut-il disparaître ? ». Fabrique ART (texte), CSS_ART et PEUPLE_JS.
import io,contextlib,json,re
with contextlib.redirect_stdout(io.StringIO()):
    g={}; b=open('/home/claude/court/build.py',encoding='utf-8').read(); exec(b[:b.index('a3=doc(')],g)
N75,D75,OBS,Q19,P19=g['N75'],g['D75'],g['OBS'],g['Q19'],g['P']
K,E_='#FF6B5A','#A3D3DA'
def t(x,y,s,k=13,w=600,c='#fff',a='start'): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{k}" font-weight="{w}" fill="{c}" text-anchor="{a}">{s}</text>'
pl=lambda p:'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in p)
# ---- population : recensements puis estimations annuelles de l'Insee
PO={1954:175818,1962:180862,1968:205268}; PO.update({1975+i:v for i,v in enumerate(OBS)}); PO[2025]=361655
X=lambda a:8+(a-1954)*4.84; Y=lambda v:186-v/380000*172; p=[(X(a),Y(v)) for a,v in sorted(PO.items())]
AXE=lambda an:''.join(t(x,206,a,13.5,600,E_,k) for x,a,k in an)
S1=f'''<svg viewBox="0 0 360 212" role="img" aria-label="Population de la Corse de 1954 à 2025"><defs><clipPath id="k1"><rect x="0" y="0" width="360" height="212"/></clipPath></defs>
<line x1="0" x2="360" y1="186" y2="186" stroke="rgba(163,211,218,.4)"/>
<path d="{pl(p)}" fill="none" stroke="{E_}" stroke-opacity=".28" stroke-width="2.5"/><g clip-path="url(#k1)"><path d="{pl(p+[(X(2025),186),(X(1954),186)])}Z" fill="{E_}" fill-opacity=".16"/><path d="{pl(p)}" fill="none" stroke="{K}" stroke-width="4" stroke-linejoin="round"/></g>
<circle r="7" fill="{K}" stroke="#0A3439" stroke-width="3" cx="{X(2025):.1f}" cy="{Y(361655):.1f}"/>{AXE([(6,'1954','start'),(X(1999),'1999','middle'),(354,'2025','end')])}</svg>'''
# ---- naissances et décès, de 1975 à 2025. L'axe commence à 2 000, il est écrit sur le graphique
X2=lambda a:8+(a-1975)*6.88; Y2=lambda v:186-(v-2000)/1900*172
pn=[(X2(1975+i),Y2(v)) for i,v in enumerate(N75)]; pd=[(X2(1975+i),Y2(v)) for i,v in enumerate(D75)]
S2=f'''<svg viewBox="0 0 360 212" role="img" aria-label="Naissances et décès par an en Corse de 1975 à 2025"><defs><clipPath id="k2"><rect x="0" y="0" width="360" height="212"/></clipPath></defs>
{''.join(f'<line x1="0" x2="360" y1="{Y2(v):.1f}" y2="{Y2(v):.1f}" stroke="rgba(163,211,218,.22)"/>'+t(2,Y2(v)-5,s,12.5,600,E_) for v,s in ((2000,'2 000'),(3000,'3 000')))}
<path d="{pl(pd)}M{pl(pn)[1:]}" fill="none" stroke="{E_}" stroke-opacity=".28" stroke-width="2"/><g clip-path="url(#k2)"><path d="{pl(pd[38:]+pn[38:][::-1])}Z" fill="{K}" fill-opacity=".26"/><path d="{pl(pd)}" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round"/><path d="{pl(pn)}" fill="none" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>
<line x1="{X2(2013):.1f}" x2="{X2(2013):.1f}" y1="14" y2="186" stroke="{E_}" stroke-width="2" stroke-dasharray="3 5"/></g>
<circle r="6.5" fill="#fff" stroke="#0A3439" stroke-width="3" cx="{X2(2025):.1f}" cy="{Y2(D75[-1]):.1f}"/><circle r="6.5" fill="{K}" stroke="#0A3439" stroke-width="3" cx="{X2(2025):.1f}" cy="{Y2(N75[-1]):.1f}"/>{AXE([(6,'1975','start'),(X2(2013),'2013','middle'),(354,'2025','end')])}</svg>'''
# ---- avec et sans les arrivées, écart avec 2019
AN=[2019,2020,2021,2022,2025]; P0=PO[2019]; AV=[PO[a]-P0 for a in AN]; SA=[sum(N75[y-1975]-D75[y-1975] for y in range(2019,a)) for a in AN]
assert P0==sum(Q19.values()) and AV[-1]==21215 and SA[-1]==-5021
# ---- communes : population 2019, dans l'ordre de communes.js
s=open('/home/claude/site/communes.js',encoding='utf-8').read(); CO=json.loads('['+s.split('COMMUNES=[')[1].rsplit('];',1)[0].strip()+']')
C19=[c[1][-2] for c in CO]
ev=[c[1][-1]-q for c,q in zip(CO,C19)]; assert [sum(e<0 for e in ev),sum(e>0 for e in ev),sum(e==0 for e in ev)]==[149,206,5]
PEUPLE_DATA='const POPU='+json.dumps(sorted(PO.items()),separators=(',',':'))+f',NA={json.dumps(N75,separators=(",",":"))},DE={json.dumps(D75,separators=(",",":"))},AN={AN},AV={AV},SA={SA};\n'
def barres(L,m,src,u='\u00a0%'): return '<figure class="bar">'+''.join(f'<div{" class=k" if k else ""} style="--l:{v/m*.72:.3f}"><span>{a}</span><i></i><b>{f"{v:,}".replace(",","\u00a0") if isinstance(v,int) else str(v).replace(".",",")}{u}</b></div>' for a,v,k in L)+f'<figcaption>{src}</figcaption></figure>'
X3=lambda a:8+(a-2019)*57.3; Y3=lambda v:150-v/21215*132
S3=f'''<svg viewBox="0 0 360 212" role="img" aria-label="Évolution de la population de 2019 à 2025, avec et sans les arrivées"><defs><clipPath id="k3"><rect x="0" y="0" width="360" height="212"/></clipPath><clipPath id="k4"><rect x="0" y="0" width="360" height="212"/></clipPath></defs>
<line x1="0" x2="360" y1="150" y2="150" stroke="{E_}" stroke-width="1.5" stroke-dasharray="4 5"/>{t(4,172,'Niveau de 2019',13.5,600,E_)}
<path d="{pl([(X3(a),Y3(v)) for a,v in zip(AN,AV)])}" fill="none" stroke="{E_}" stroke-opacity=".28" stroke-width="2.5"/><g clip-path="url(#k3)"><path d="{pl([(X3(a),Y3(v)) for a,v in zip(AN,AV)]+[(X3(2025),150),(X3(2019),150)])}Z" fill="{E_}" fill-opacity=".14"/><path d="{pl([(X3(a),Y3(v)) for a,v in zip(AN,AV)])}" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round"/></g>
<g clip-path="url(#k4)"><path d="{pl([(X3(a),Y3(v)) for a,v in zip(AN,SA)])}" fill="none" stroke="{K}" stroke-width="4" stroke-linejoin="round"/></g>
<circle r="6.5" fill="#fff" stroke="#0A3439" stroke-width="3" cx="{X3(2025):.1f}" cy="{Y3(AV[-1]):.1f}"/><circle r="6.5" fill="{K}" stroke="#0A3439" stroke-width="3" cx="{X3(2025):.1f}" cy="{Y3(SA[-1]):.1f}"/>{AXE([(6,'2019','start'),(354,'2025','end')])}</svg>'''
def pas(i,svg,tete,L,src): return f'''<div class="sc" id="{i}"><div class="gr"><div class="gl">{tete}</div>{svg}<p class="s">{src}</p></div><div class="ets">{''.join(f'<div class="et" data-a="{a}"><p>{x}</p></div>' for a,x in L)}</div></div>'''
A=lambda u,x:f'<a href="{u}">{x}</a>'
ART=f'''<article class="art">
<div class="ph"><img src="@img/boules.jpg" srcset="@img/boules.jpg 1700w, @img/boules-grand.webp 2600w" sizes="100vw" alt="Partie de boules sur le port de Bonifacio en août 1975" width="1700" height="1133"></div>
<div class="tx te"><h1>Le peuple corse peut-il disparaître ?</h1>
<p class="chapo">Cette question en cache 3 autres. Combien d’enfants naissent en Corse, qui vient s’y installer et quelle langue se transmet à la maison ? Voici ce que disent les chiffres, et ce qu’ils ne disent pas.</p>
<ul class="es"><li>La population augmente, exclusivement par les arrivées.</li><li>Les décès dépassent les naissances depuis 2013.</li><li>Le corse se transmet de moins en moins à la maison.</li></ul>
<p class="s dt">Capiscu, 23 décembre 2026. 6 minutes de lecture.</p></div>
<div class="tx hs"><h2>La population a plus que doublé en 70 ans</h2></div>
{pas('s1',S1,'<b id="v1">361 700</b><span id="a1">habitants en 2025</span>',[(1954,'En 1954, la Corse compte 175 800 habitants. Elle sort d’un creux, avec 46 000 habitants de moins qu’en 1936.'),(1999,'En 1999, ils sont 260 200. L’île a mis 45 ans à gagner 84 000 habitants.'),(2025,'Puis tout s’accélère. L’île gagne plus de 100 000 habitants en 26 ans et en compte 361 700.')],'Insee, recensements et estimations au 1er janvier.')}
<div class="tx hs"><h2>Les décès dépassent les naissances</h2></div>
{pas('s2',S2,'<div><b id="v2">3 500</b><span>décès</span></div><div class="k"><b id="v3">2 300</b><span>naissances</span></div><em id="a2">2025</em>',[(1990,'Pendant longtemps, les deux courbes se suivent de près.'),(2013,'En 2013, les décès passent devant. Depuis, c’est le cas chaque année.'),(2025,'L’écart se creuse. Il manquait 120 naissances pour compenser les décès en 2013, il en manque 1 200 en 2025.')],'Insee, état civil. L’année 2025 est provisoire.')}
<div class="tx du"><div><h3>Pourquoi si peu de naissances ?</h3>
<p>Depuis 2013, leur nombre a baissé de 21 %. Les femmes ont en moyenne 1,12 enfant en Corse. C’est le niveau le plus bas de France, où la moyenne est de 1,56.</p>
<p>L’île ne manque pourtant pas de jeunes femmes. Le nombre de femmes de 20 à 40 ans a même augmenté de 5,5 % depuis 2011. Mais elles ont moins d’enfants, et plus tard. L’âge moyen à l’accouchement est passé de 29 ans et demi en 2010 à 31 ans et 7 mois en 2025.</p>
<p>L’Insee avance plusieurs raisons, comme l’emploi précaire, le logement, l’inflation et l’inquiétude pour l’avenir.</p>
</div><div><h3>Pourquoi plus de décès ?</h3>
<p>Leur nombre a augmenté de 15 % depuis 2013, parce que la population vieillit. En 20 ans, la part des 65 ans et plus est passée de 20 % à 25 % des habitants, et la génération du baby-boom arrive à des âges où la mortalité est plus forte.</p>
<p>On vit pourtant plus longtemps en Corse qu’ailleurs en France. L’espérance de vie y est de 86 ans et 3 mois pour les femmes et de 81 ans et 6 mois pour les hommes, soit 1 an et 3 mois de plus que la moyenne pour ces derniers.</p></div></div>
<div class="tx hs"><h2>Toute la hausse vient des arrivées</h2></div>
{pas('s3',S3,'<div><b id="v4">+21 200</b><span>avec les arrivées</span></div><div class="k" id="b5"><b id="v5">−5 000</b><span>sans les arrivées</span></div>',[(1,'Entre 2019 et 2025, la Corse a gagné 21 200 habitants.'),(2,'Sans les arrivées, elle en aurait perdu 5 000, parce que les décès dépassent les naissances.')],'Insee, calculs Capiscu. Arrivées moins départs.')}
<div class="tx bl"><div class="ba"><h3>Qui s’installe en Corse ?</h3>
<p>En 2022, 7 300 personnes sont venues vivre sur l’île. Près de 9 sur 10 n’y étaient pas nées.</p>
<p>Ce ne sont pas d’abord des retraités. En 2016, plus de la moitié des arrivants travaillaient ou cherchaient un emploi, et la moitié avait moins de 34 ans. Près d’un tiers venait de Provence-Alpes-Côte d’Azur.</p></div>
{barres([('Actifs',53,1),('Retraités',17,0),('Enfants de moins de 14\u00a0ans',15,0),('Lycéens et étudiants',7,0)],53,'Situation des personnes arrivées d’une autre région française. Les 8 % restants sont dans une autre situation. Insee, données 2016.')}
</div>
<div class="tx bl b3"><div class="ba"><h3>Quel travail font-ils ?</h3>
<p>Dans le détail, 39 % des arrivants avaient un emploi et 14 % étaient au chômage.</p>
<p>Ceux qui travaillaient étaient surtout des employés et des professions intermédiaires, comme les infirmiers, les professeurs des écoles ou les techniciens. 1 sur 5 était cadre.</p>
<p>Côté secteurs, 43 % travaillaient dans l’administration, la santé ou l’action sociale, et autant dans le commerce, les transports et les services. La construction n’en occupait que 6 %.</p></div>
{barres([('Employés',30,1),('Professions intermédiaires',28,0),('Cadres',20,0),('Ouvriers',14,0),('Artisans, commerçants, patrons et agriculteurs',8,0)],30,'Métier des personnes arrivées d’une autre région française et qui ont un emploi. Les arrivées de l’étranger ne sont pas comptées. Insee, données 2016.')}
<div class="bb"><h3>Qui part ?</h3>
<p>En 2016, 4 800 personnes ont quitté l’île pour une autre région, contre 7 100 arrivées. Ce sont surtout des jeunes. À 18 ans, on comptait 3 fois plus de départs que d’arrivées, parce que beaucoup partent faire leurs études. Une partie revient ensuite.</p>
<p>Au total, 52 100 personnes nées en Corse vivent dans une autre région, soit 1 sur 5. Plus d’un tiers habite en Provence-Alpes-Côte d’Azur.</p></div></div>
<div class="tx bl"><div class="ba"><h2>45 % des habitants sont nés ailleurs</h2>
<p>Sur 355 500 habitants, 160 300 sont nés hors de l’île. Parmi eux, 7 sur 10 sont nés dans une autre région française et 3 sur 10 à l’étranger, d’abord au Maroc et au Portugal.</p>
<p>Ils sont plus souvent en âge de travailler que les habitants nés en Corse, 66 % contre 55 %.</p></div>
{barres([('Provence-Alpes-Côte d’Azur',20,1),('Île-de-France',16,0),('Autres régions françaises',34,0),('Maroc',8,0),('Portugal',5,0),('Italie',3,0),('Autres pays',14,0)],34,'Lieu de naissance des habitants nés hors de Corse. Insee, 2023.')}
<div class="bb"><p>La Corse n’est pas un cas à part. La part d’habitants nés ailleurs est la même en Occitanie, et elle atteint 48 % en Provence-Alpes-Côte d’Azur. Elle a aussi peu bougé, avec 0,9 point de plus en 10 ans.</p>
<p class="ex2">Le lieu de naissance ne dit rien des origines familiales ni de l’identité. On peut naître à Marseille dans une famille corse, ou naître à Bastia de parents venus d’ailleurs.</p></div></div>
<div class="tx lg cm"><div class="ci"><h2>Des villages se vident, d’autres explosent</h2>
<p>149 communes sur 360 ont perdu des habitants depuis 2019, surtout à l’intérieur de l’île et dans le Cap. Cherche ta commune ou touche la carte.</p>
<div class="ch"><input id="q" type="text" autocomplete="off" spellcheck="false" placeholder="Par exemple Sartène" role="combobox" aria-expanded="false" aria-controls="o" aria-label="Ta commune"><div id="o" hidden></div></div>
<div class="cr" aria-live="polite"><h3 id="cn"></h3><b id="ce"></b><p id="cp2"></p><a class="s" id="cl2" href="@pop">Voir tous ses chiffres</a></div></div>
<figure class="map"><svg id="kc" role="img" aria-label="Carte des communes de Corse qui gagnent ou perdent des habitants"></svg><ul><li><i style="background:{K}"></i>Perd des habitants</li><li><i style="background:#BFE0E4"></i>En gagne</li><li><i style="background:#3E93A3"></i>En gagne plus de 20 %</li></ul><figcaption>Évolution entre 2019 et 2025. Insee.</figcaption></figure></div>
<div class="tx bl"><div class="ba"><h2>À la maison, le corse recule</h2>
<p>Parmi les 60 ans et plus, 35 % ont grandi dans une maison où on parlait uniquement corse. Chez les moins de 40 ans, ils sont 2 %.</p></div>
{barres([('60 ans et plus',35,0),('50 à 59 ans',19,0),('40 à 49 ans',5,0),('18 à 39 ans',2,1)],35,'Part des habitants qui ont grandi, jusqu’à 6 ans, dans une maison où on parlait uniquement corse. Enquête Collectivité et Université de Corse, 2021, 1 500 personnes.')}
<div class="bb"><p>La langue n’a pas disparu pour autant. Chez les moins de 40 ans, 46 % ont grandi en entendant à la fois le corse et le français. Et 65 % des adultes disent le parler, même si seuls 41 % ont répondu à l’enquête en corse.</p>
<p>Mais la chaîne se fragilise. Aujourd’hui, 45 % des parents parlent uniquement français à leurs enfants, et 8 % uniquement corse. L’école prend une partie du relais, même si 68 % des personnes interrogées jugent ses cours insuffisants pour apprendre la langue.</p></div></div>
<div class="tx bl"><div class="ba"><h2>Vers un plafond en 2064</h2>
<p>Si les tendances actuelles continuent, l’île compterait 410 000 habitants en 2064, puis ce nombre ne bougerait presque plus. Les arrivées ne suffiraient plus à compenser des décès toujours plus nombreux.</p>
<p>C’est une projection, pas une prédiction. L’Insee a calculé 3 scénarios, et dans le plus bas, la Corse perdrait des habitants à partir de 2038.</p></div>
{barres([('Aujourd’hui',365600,0),('2070, scénario bas',341000,0),('2070, scénario central',410000,1),('2070, scénario haut',485000,0)],610000,'Nombre d’habitants. Insee, estimation au 1er janvier 2026 et projections publiées en novembre 2026.','')}
<div class="bb"><p>L’île serait surtout beaucoup plus âgée. Dans le scénario central, on compterait 249 personnes de 65 ans et plus pour 100 jeunes de moins de 20 ans en 2070, contre 128 en 2023.</p></div></div>
<div class="tx bl"><div class="ba"><h2>Alors, <span class="nb">peut-il</span> disparaître ?</h2>
<p>Tout dépend de ce qu’on appelle le peuple corse, et il n’existe pas de définition officielle. En 1991, le Conseil constitutionnel a refusé que la loi reconnaisse un « peuple corse », parce que la Constitution ne connaît que le peuple français.</p></div>
<ul class="q">
<li><b>Si ce sont les habitants de l’île,</b> ils sont 2 fois plus nombreux qu’en 1954 et leur nombre augmenterait encore pendant près de 40 ans.</li>
<li><b>Si ce sont les gens nés en Corse,</b> ils forment 55 % de la population de l’île, et plus de 50 000 autres vivent ailleurs en France.</li>
<li><b>Si c’est une langue et une culture,</b> tout se joue dans la transmission, qui passe beaucoup moins par la maison qu’avant.</li>
</ul>
<div class="bb"><p>Pour certains, on est corse par la famille. Pour d’autres, par la langue, l’attachement à l’île ou le fait d’y vivre. Aucun chiffre ne tranche cette question.</p></div></div>
<div class="tx"><p class="fin">Pour toi, c’est quoi, être corse ?</p>
<button class="go" id="pt" type="button">Partager le décryptage</button>
<details class="so"><summary>Sources</summary><ul class="src">
<li>{A("https://www.insee.fr/fr/statistiques/8973577","Insee, bilan démographique 2025 de la Corse")}, avril 2026</li>
<li>{A("https://www.insee.fr/fr/statistiques/9167359?geo=REG-94","Insee, populations de référence 2025")}, décembre 2026</li>
<li>{A("https://www.insee.fr/fr/statistiques/9111757","Insee, où sont nés les habitants de Corse")}, novembre 2026</li>
<li>{A("https://www.insee.fr/fr/statistiques/4283384","Insee, qui arrive en Corse et qui en part")}, janvier 2020</li>
<li>{A("https://www.insee.fr/fr/statistiques/9142053","Insee, projections de population à l’horizon 2070")}, novembre 2026</li>
<li>{A("https://www.isula.corsica/linguacorsa/attachment/2405793","Enquête sociolinguistique sur la langue corse")}, Collectivité et Université de Corse, 2021</li>
<li>{A("https://www.conseil-constitutionnel.fr/decision/1991/91290DC.htm","Conseil constitutionnel, décision du 9 mai 1991")}</li>
<li>Photo de Bonifacio en août 1975, Buonasera / Hic et nunc, Wikimedia Commons, CC BY-SA 3.0, recadrée</li>
</ul></details>
<p class="s">Une erreur, une précision ? Écris à <a href="https://www.instagram.com/capiscu.corsica/">Capiscu sur Instagram</a>, on corrige et on l’indique dans l’article.</p>
</div></article>'''
ART=''.join(x if x.startswith('<') else re.sub(r'(\d) (?=\d{3}(?!\d))','\\1\u00a0',re.sub(r' (?=[%?»])|(?<=«) |(?<=\d) (?=h\b)|(?<= h) (?=\d)','\u00a0',x)) for x in re.split(r'(<[^>]+>)',ART))
CSS_ART='''
.art{--h:100px}.art .ph img{display:block;width:100%;height:clamp(230px,44vw,520px);object-fit:cover;object-position:60% 82%}
.art .tx{max-width:680px;margin:0 auto;padding:0 20px;font-size:19px;line-height:1.55}.art .te{padding-top:34px}.art>.tx:last-child{padding-bottom:64px}
.art h1{margin-bottom:18px}.art .chapo{font-size:21px;line-height:1.45;font-weight:500;color:var(--b);margin:0 0 24px}.es{margin:0 0 18px}.es li{font-size:21px;line-height:1.35;font-weight:700;padding:13px 0;border-top:1px solid rgba(163,211,218,.28)}.es li:last-child{border-bottom:1px solid rgba(163,211,218,.28)}
.art .tx h3:not(#cn){font-size:clamp(23px,6vw,28px);font-weight:800;letter-spacing:-.025em;margin:40px 0 10px}.art .sc+.tx h3{margin-top:24px}.bb>:first-child{margin-top:16px}.ba+.q{margin-top:22px}.nb{white-space:nowrap}
.art h2{font-size:clamp(29px,7.6vw,38px);margin:60px 0 14px;text-wrap:balance}.art .hs h2{margin-bottom:6px}
.art p+p{margin-top:16px}.art p+ul{margin-top:20px}.art figure+p{margin-top:8px}
figure{margin:26px 0 24px}.art svg{display:block;width:100%;height:auto;overflow:visible;font-family:inherit}
figcaption{font-size:14px;line-height:1.4;color:var(--e);margin-top:14px}
.gr .s{margin-top:6px}
/* courbes : elles restent en place pendant que les phrases défilent */
.sc{max-width:680px;margin:0 auto;padding:0 20px}.gr{position:sticky;top:var(--h);z-index:2;background:var(--p);padding:14px 0 6px}.gr::after{content:"";position:absolute;left:0;right:0;top:100%;height:34px;background:linear-gradient(var(--p),rgba(10,52,57,0))}
.gl{display:flex;align-items:baseline;gap:4px 12px;margin-bottom:8px;font-variant-numeric:tabular-nums;white-space:nowrap}.gl b{font-size:clamp(40px,12vw,58px);line-height:1;font-weight:800;letter-spacing:-.05em}.gl span{font-size:18px;font-weight:600;color:var(--b)}
#s1 .gl b,.gl .k b,.gl .k span{color:var(--k)}#s2 .gl,#s3 .gl{gap:22px}#s2 .gl b,#s3 .gl b{display:block;font-size:clamp(34px,10vw,50px)}#s2 .gl span,#s3 .gl span{display:block;font-size:17px;margin-top:3px}#b5{transition:opacity .3s}#s2 .gl em{margin-left:auto;font-style:normal;font-size:clamp(24px,7vw,34px);font-weight:800;letter-spacing:-.04em;color:var(--e)}
.et{min-height:46svh;display:flex;align-items:center}.et p{font-size:23px;line-height:1.36;font-weight:700;letter-spacing:-.015em;max-width:24em;text-wrap:balance;transition:opacity .3s}.js .et:not(.on) p{opacity:.22}.et:last-child{min-height:40svh}
/* barres */
.bar div{display:grid;grid-template-columns:118px minmax(0,1fr);gap:10px;align-items:center;padding:6px 0;font-size:16px;line-height:1.2;font-weight:600}.bar div i{grid-row:1;grid-column:2;width:calc(100%*var(--l));height:36px;background:var(--e);border-radius:0 6px 6px 0;transition:width .9s cubic-bezier(.2,.7,.2,1)}.bar div b{grid-row:1;grid-column:2;margin-left:calc(100%*var(--l) + 10px);font-size:22px;font-weight:800;white-space:nowrap}.bar .k i{background:var(--k)}.bar .k b{color:var(--k)}.js .bar:not(.vu) i{width:0}
/* carte des communes */
.cm .ch{margin:22px 0 0}.cr{margin-top:26px}.cr h3{font-size:28px;font-weight:800;letter-spacing:-.03em}.cr b{display:block;font-size:clamp(46px,13.5vw,84px);line-height:1.02;font-weight:800;letter-spacing:-.055em;white-space:nowrap}.cr p{font-weight:600}.cr a{display:inline-block;margin-top:8px;font-size:17px;color:#fff;text-underline-offset:5px;text-decoration-color:var(--k);text-decoration-thickness:2px}
.map{margin:22px 0 0}.art .map svg{width:min(100%,330px);margin:0 auto}.map path{stroke:#0A3439;stroke-width:13;cursor:pointer;transition:opacity .2s}.art .map path.on{fill:var(--j);stroke-width:40;stroke-linejoin:round}
.map ul{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:20px;font-size:16px;font-weight:600}.map li{display:flex;align-items:center;gap:8px}.map i{width:16px;height:16px;border-radius:5px}.map figcaption{margin-top:8px}
.ex2{font-weight:700;color:#fff}
.q li{padding:16px 0;border-top:1px solid rgba(163,211,218,.28)}.q li:last-child{border-bottom:1px solid rgba(163,211,218,.28);margin-bottom:22px}.q b{color:var(--k)}
.art .fin{font-size:clamp(34px,9vw,48px);line-height:1.06;font-weight:800;letter-spacing:-.035em;color:var(--k);margin:40px 0 18px;text-wrap:balance}
.so{margin:44px 0 14px;border-top:1px solid rgba(163,211,218,.28);border-bottom:1px solid rgba(163,211,218,.28)}.so summary{font-size:21px;font-weight:700;padding:16px 0;cursor:pointer}.src{padding-bottom:14px}.src li{font-size:15px;line-height:1.4;padding:6px 0;color:var(--b)}
@media(max-width:959px){.ci{display:contents}.cr{position:sticky;top:var(--h);z-index:2;background:var(--p);margin-top:12px;padding:14px 0 10px;display:grid;grid-template-columns:1fr auto;gap:2px 14px;align-items:end;line-height:1.35}.cr h3{line-height:1.05;padding-bottom:4px}.cr p,.cr a{grid-column:1/-1;font-size:18px}.cr p{min-height:2.7em}.cr a{justify-self:start;margin-top:2px;padding:6px 0}.map{margin-top:14px}}
@media(max-height:620px){.gl b{font-size:34px}.et p{font-size:20px}}
'''
PEUPLE_JS=PEUPLE_DATA+open('/home/claude/site/src/js/peuple.js',encoding='utf-8').read()
