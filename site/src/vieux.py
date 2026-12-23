# Décryptage « En Corse, on vit plus vieux malgré la pauvreté ». Fabrique VIEUX (texte), CSS_VIEUX et VIEUX_JS.
# Réutilise t, pl, barres, A et les styles de article.py.
from shapely.geometry import shape as _sh
# ---- espérance de vie à la naissance en 2025, provisoire (Insee 2012749)
HO={'11':82.0,'94':81.6,'84':81.1,'93':80.8,'76':80.6,'52':80.4,'75':80.3,'24':79.9,'53':79.6,'44':79.4,'27':79.0,'28':78.9,'32':78.4}
FE={'11':86.5,'94':86.3,'84':86.2,'93':86.1,'76':85.8,'52':86.1,'75':85.8,'24':85.1,'53':85.3,'44':84.6,'27':85.3,'28':85.0,'32':84.1}
from decimal import Decimal as _D, ROUND_HALF_UP as _U
MO={k:float(((_D(str(HO[k]))+_D(str(FE[k])))/2).quantize(_D('0.1'),_U)) for k in HO}
assert sorted(MO,key=lambda k:-MO[k])[:2]==['11','94'] and sorted(HO,key=lambda k:-HO[k])[:2]==['11','94'] and sorted(FE,key=lambda k:-FE[k])[:2]==['11','94']
_kx=.688; _s=36.5; _X=lambda lo:(lo+5.15)*_kx*_s*1.02+4; _Y=lambda la:(51.1-la)*_s*.985+4
_P={'11':(2.5,48.62),'84':(4.55,45.35),'93':(6.05,43.95),'76':(2.2,43.65),'52':(-.8,47.42),'75':(.25,45.0),'24':(1.6,47.45),'53':(-2.9,48.15),'44':(5.6,48.65),'27':(4.8,47.2),'28':(.1,49.05),'32':(2.8,49.95)}
def _chemin(g):
    L=[g] if g.geom_type=='Polygon' else list(g.geoms)
    return ''.join('M'+'L'.join(f'{_X(x):.1f} {_Y(y):.1f}' for x,y in p.exterior.coords)+'Z' for p in L if p.area>.004)
_g=_l=''
for f in json.load(open('/home/claude/longevite/geo/regions.geojson'))['features']:
    k=f['properties']['code']; g_=_sh(f['geometry']).simplify(.022 if k!='94' else .008); _g+=f'<path data-r="{k}" d="{_chemin(g_)}"/>'
    x,y=(_X(_P[k][0]),_Y(_P[k][1])+5) if k in _P else (_X(8.42),_Y(42.05)+6)
    _l+=f'<text data-r="{k}" x="{x:.0f}" y="{y:.0f}" text-anchor="{"middle" if k!="94" else "end"}"></text>'
FR=f'<svg id="frc" viewBox="0 0 390 372" role="img" aria-label="Carte de l’espérance de vie par région en 2025. La Corse est 2e, derrière l’Île-de-France.">{_g}{_l}</svg>'
# ---- espérance de vie, hommes et femmes ensemble, 1990 à 2024 (Eurostat demo_r_mlifexp)
EF=[77.0,77.2,77.5,77.5,78.0,78.1,78.2,78.6,78.7,78.9,79.2,79.3,79.4,79.3,80.3,80.3,80.9,81.3,81.4,81.5,81.8,82.3,82.1,82.4,82.4,82.1,82.4,82.4,82.6,82.7,82.2,82.2,82.2,82.9,83.0]
EC=[76.6,76.7,76.3,76.5,76.8,77.2,78.4,78.6,78.9,79.4,79.0,79.9,80.0,80.1,80.7,80.9,81.8,81.9,82.0,81.8,81.7,82.3,83.1,82.5,82.9,82.8,83.0,83.4,83.7,83.5,83.7,83.2,82.8,83.8,84.0]
assert len(EF)==len(EC)==35 and all(EC[i]>EF[i] for i in range(22,35)) and all(EC[i]<EF[i] for i in range(6)) and EC[6]>EF[6]
XV=lambda a:8+(a-1990)*10.12; YV=lambda v:186-(v-76)/8.4*172
_pf=[(XV(1990+i),YV(v)) for i,v in enumerate(EF)]; _pc=[(XV(1990+i),YV(v)) for i,v in enumerate(EC)]
S4=f'''<svg viewBox="0 0 360 212" role="img" aria-label="Espérance de vie en Corse et en France de 1990 à 2024"><defs><clipPath id="k1"><rect x="0" y="0" width="360" height="212"/></clipPath></defs>
{''.join(f'<line x1="0" x2="360" y1="{YV(v):.1f}" y2="{YV(v):.1f}" stroke="rgba(163,211,218,.22)"/>'+(t(2,YV(v)-5,f'{v} ans',12.5,600,E_) if v==84 else t(358,YV(v)-5,f'{v} ans',12.5,600,E_,'end')) for v in (76,80,84))}
<path d="{pl(_pf)}M{pl(_pc)[1:]}" fill="none" stroke="{E_}" stroke-opacity=".28" stroke-width="2"/><g clip-path="url(#k1)"><path d="{pl(_pf)}" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round"/><path d="{pl(_pc)}" fill="none" stroke="{K}" stroke-width="4" stroke-linejoin="round"/></g>
<circle r="6.5" fill="#fff" stroke="#0A3439" stroke-width="3" cx="{XV(2024):.1f}" cy="{YV(EF[-1]):.1f}"/><circle r="6.5" fill="{K}" stroke="#0A3439" stroke-width="3" cx="{XV(2024):.1f}" cy="{YV(EC[-1]):.1f}"/>{AXE([(6,'1990','start'),(XV(2007),'2007','middle'),(354,'2024','end')])}</svg>'''
# ---- îles de Méditerranée, 2015 à 2024 (Eurostat)
IL={'Corse':[82.8,83.0,83.4,83.7,83.5,83.7,83.2,82.8,83.8,84.0],'Baléares':[82.3,82.9,82.7,83.0,83.5,83.2,83.0,82.9,83.7,83.5],'Chypre':[81.9,82.8,82.4,83.0,82.6,82.7,81.8,82.2,83.0,83.5],'Sardaigne':[82.4,82.9,82.8,83.3,83.3,82.7,82.7,82.1,83.0,83.2],'Malte':[81.7,82.1,82.0,82.1,82.4,81.9,82.0,82.1,83.1,83.0],'Sicile':[81.4,82.0,81.6,82.0,82.2,81.8,81.3,81.5,81.7,82.6],'Crète':[81.6,82.0,81.7,82.5,82.1,82.5,81.6,81.7,82.3,82.4]}
_seule=sum(IL['Corse'][i]>max(v[i] for n,v in IL.items() if n!='Corse') for i in range(10)); assert _seule==8
vg=lambda v:f'{v:.1f}'.replace('.',',')
RANG='<figure class="rk"><ol>'+''.join(f'<li{" class=k" if n=="Corse" else ""}><span>{n}</span><b>{vg(v[-1])} ans</b></li>' for n,v in sorted(IL.items(),key=lambda x:-x[1][-1]))+'</ol><figcaption>Espérance de vie en 2024, hommes et femmes ensemble. Eurostat, données provisoires pour la Corse.</figcaption></figure>'
# ---- vérifications des chiffres écrits dans le texte
_mt=(80.4+85.9)/2; print('mois : Corse',(HO['94']+FE['94'])/2*12-_mt*12,'PACA',(HO['93']+FE['93'])/2*12-_mt*12,'H',(81.6-80.3)*12,'F',(86.3-85.9)*12); assert round((82.1+87.2)/2,2)==84.65 and round((81.2+85.5)/2,2)==83.35
assert round(148/362253*1e5)==41 and round(34979/68882600*1e5)==51 and round(3909/5285125*1e5)==74
TAB=lambda T,L,src:'<figure class="tb"><table><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in T)+'</tr></thead><tbody>'+''.join(f'<tr{" class=k" if k else ""}><th scope="row">{l[0]}</th>'+''.join(f'<td>{x}</td>' for x in l[1:])+'</tr>' for l,k in L)+f'</tbody></table><figcaption>{src}</figcaption></figure>'
V=lambda x:f'<p class="vd">{x}</p>'
VIEUX=f'''<article class="art vx">
<div class="ph"><img src="@img/banc.jpg" srcset="@img/banc.jpg 1200w, @img/banc-grand.webp 2084w" sizes="100vw" alt="Deux hommes âgés assis sur un banc, au soleil" width="1200" height="1136"></div>
<div class="tx te"><h1>En Corse, on vit plus vieux malgré la pauvreté</h1>
<p class="chapo">D’habitude, moins on a d’argent, plus on meurt tôt. Pourtant la Corse est à la fois la région la plus pauvre de métropole et la 2e où on vit le plus vieux. On a vérifié une par une les raisons qu’on entend tout le temps, le soleil, la nourriture, la famille, et on en a trouvé d’autres.</p>
<ul class="es"><li>L’espérance de vie atteint 84 ans, la 2e de métropole.</li><li>Ce n’était pas le cas en 1990.</li><li>L’explication tient sans doute à la façon de vivre. Être entouré est l’indice le plus net.</li></ul>
<p class="s dt">Capiscu, 23 décembre 2026. @mn minutes de lecture.</p></div>
<div class="tx lg cm"><div class="ci"><h2>2e région de métropole</h2>
<p>En Corse, l’espérance de vie est de 86,3 ans pour les femmes et de 81,6 ans pour les hommes. Seule l’Île-de-France fait mieux, dans les deux cas.</p>
<div class="ch2" role="group" aria-label="Ce que montre la carte"><button type="button" data-v="m" aria-pressed="true">Moyenne</button><button type="button" data-v="f" aria-pressed="false">Femmes</button><button type="button" data-v="h" aria-pressed="false">Hommes</button></div>
<p class="cl" id="cl" aria-live="polite">Avec la moyenne des femmes et des hommes, la Corse est à 84 ans. C’est près de 3 ans de plus que dans les Hauts-de-France.</p></div>
<figure class="map2">{FR}<figcaption>Espérance de vie à la naissance en 2025, en années. Insee, données provisoires. Moyenne calculée par Capiscu.</figcaption></figure></div>
<div class="tx du"><div><h3>L’avance se joue surtout chez les hommes</h3>
<p>En Corse, les hommes vivent 1 an et 3 mois de plus que la moyenne française, les femmes seulement 5 mois. Et à 60 ans, un homme peut espérer vivre encore 25,1 ans en Corse. C’est autant qu’en Île-de-France, et personne ne fait mieux.</p></div>
<div><h3>84 ans, ça veut dire quoi ?</h3>
<p>Ce n’est pas l’âge auquel on meurt en moyenne, ni une promesse pour un bébé né aujourd’hui. C’est l’âge qu’on atteindrait si on traversait toute sa vie avec les risques de mourir observés en 2025. Ce chiffre sert surtout à comparer les régions et les époques.</p></div></div>
<div class="tx bl"><div class="ba"><h2>La 1re des grandes îles de Méditerranée</h2>
<p>La Corse fait aussi mieux que ses voisines, y compris la Sardaigne, connue dans le monde entier pour ses centenaires.</p>
<p>Ce n’est pas un coup de chance. En 10 ans, la Corse a été seule en tête 8 fois. Mais les écarts sont petits, et les Baléares l’ont devancée en 2022.</p></div>
{RANG}</div>
<div class="tx hs"><h2>En 1990, c’était l’inverse</h2></div>
{pas('s4',S4,'<div class="k"><b id="v1">84,0</b><span>en Corse</span></div><div><b id="v2">83,0</b><span>en France</span></div><em id="a1">2024</em>',[(1990,'En 1990, on vivait 5 mois de moins en Corse que la moyenne française.'),(1996,'À la fin des années 1990, la Corse passe devant. Les deux courbes restent encore très proches.'),(2012,'Depuis 2012, la Corse est devant chaque année.'),(2024,'En 2024, on y vit 1 an de plus que la moyenne française.')],'Hommes et femmes ensemble. Eurostat, données 2023 et 2024 provisoires.')}
<div class="tx du"><div><h3>Un avantage qui va et vient</h3>
<p>L’Insee l’avait déjà remarqué à l’époque. En 1982, l’écart était largement favorable à la Corse. En 1990, il avait disparu.</p>
<p>L’île s’est ensuite rattrapée très vite. Entre les années 1990 et les années 2000, la mortalité y a baissé de 23 %, contre 16 % dans l’ensemble du pays.</p></div>
<div><h3>Pourquoi c’est important</h3>
<p>En 1990, le soleil, la cuisine et les familles corses étaient déjà là. Si ces raisons suffisaient, la Corse aurait toujours été devant.</p>
<p class="ex2">Il faut donc chercher plusieurs explications, et pas une recette magique.</p></div></div>
<div class="tx bl"><div class="ba"><h2>Normalement, la pauvreté fait mourir plus tôt</h2>
<p>En France, l’argent compte énormément. Entre les hommes les plus modestes et les plus aisés, l’écart est de 13 ans.</p>
<p>L’Insee y voit plusieurs raisons, comme les soins qu’on repousse faute d’argent, les métiers plus durs et le tabac, plus fréquent chez les personnes sans diplôme.</p></div>
{barres([('Hommes, les plus modestes',72.0,1),('Hommes, les plus aisés',85.0,0),('Femmes, les plus modestes',80.1,1),('Femmes, les plus aisées',88.7,0)],88.7,'Espérance de vie des 5 % les plus modestes et des 5 % les plus aisés, 2020 à 2024. Insee.',' ans')}
<div class="bb dd"><div><h3>L’Île-de-France a un avantage que la Corse n’a pas</h3>
<p>Si l’Île-de-France est 1re, c’est parce qu’on y gagne plus. L’Insee a fait le calcul. À niveau de vie égal, elle perd sa 1re place et se retrouve 9e sur 12.</p>
<p>La Corse, elle, est 2e alors que 20 % des habitants y vivent sous le seuil de pauvreté, le taux le plus élevé de métropole. L’Insee n’a pas pu refaire le calcul pour elle, parce que trop peu de Corses figurent dans son échantillon.</p>
</div><div><h3>Peut-être un effet du Sud</h3>
<p>En Provence-Alpes-Côte d’Azur, la pauvreté est presque aussi forte, et on y vit 4 mois de plus que la moyenne de métropole. Mais l’écart est bien plus net en Corse, avec 10 mois.</p></div></div></div>
<div class="tx bl"><div class="ba"><h3>Les anciens sont les plus touchés</h3>
<p>En métropole, la pauvreté recule avec l’âge. Pas en Corse. Après 75 ans, 1 habitant sur 5 est pauvre, 2 fois plus que la moyenne.</p>
<p>C’est à cet âge que l’écart avec le continent est le plus grand. Et c’est justement chez les anciens qu’on s’attendrait à en voir les effets sur la durée de vie.</p></div>
{barres([('Corse',19.9,1),('Provence-Alpes-Côte d’Azur',12.8,0),('Occitanie',12.1,0),('Hauts-de-France',11.2,0),('Métropole',9.8,0)],19.9,'Part des 75 ans et plus sous le seuil de pauvreté en 2023. Insee, Filosofi.')}
<div class="bb dd"><div><h3>À l’intérieur de l’île, la règle revient</h3>
<p>La Haute-Corse est plus pauvre que la Corse-du-Sud, et on y vit moins longtemps. L’écart dépasse 1 an.</p></div><div>
{TAB(['','Pauvreté','Femmes','Hommes'],[(('Corse-du-Sud','17,9 %','87,2 ans','82,1 ans'),0),(('Haute-Corse','21,8 %','85,5 ans','81,2 ans'),1)],'Taux de pauvreté 2023 et espérance de vie 2025. Insee.')}</div></div></div>
<div class="tx du"><div><h2>Et l’hôpital universitaire est de l’autre côté de la mer</h2>
<p>La Corse est la seule région de métropole sans CHU. Pour certains soins, il faut aller à Marseille, à Nice ou à Paris. Le chiffre qui revient partout est de 26 000 déplacements médicaux par an. Il date de 2018.</p>
<p>Le Sénat a voté une loi pour créer un CHU en février 2026. L’Assemblée nationale doit encore l’examiner, et l’ouverture est prévue en 2031.</p></div>
<div><h3>Mais les infirmiers sont partout</h3>
<p>L’île compte 430 infirmiers pour 100 000 habitants, 2 fois plus que la province. Beaucoup d’anciens sont donc soignés chez eux. En Corse, 97 % des plus de 60 ans vivent à domicile.</p>
<p>Est-ce que ça allonge la vie ? Aucun chiffre ne permet de le dire.</p></div></div>
<div class="tx hs gd"><h2>Les pistes, une par une</h2><p>Pour l’Insee, l’avance de la Corse peut s’expliquer par le climat, l’alimentation, la vie active dehors et les liens entre les gens. L’institut ne donne pas de preuve. On a donc cherché les chiffres.</p></div>
<div class="tx bl"><div class="ba">{V('Aide peut-être, sans suffire')}<h2>Le soleil</h2>
<p>Si le soleil suffisait, Marseille serait devant Ajaccio, et Paris loin derrière. Ce n’est pas le cas.</p></div>
{TAB(['','Soleil par an','On y vit'],[(('Marseille','2 898 h','83,5 ans'),0),(('Ajaccio','2 802 h','84,0 ans'),1),(('Paris','1 717 h','84,3 ans'),0),(('Lille','1 627 h','81,3 ans'),0)],'Moyenne 1991-2020, et 1991-2018 pour Lille, Météo-France. Espérance de vie de la région en 2025, moyenne des femmes et des hommes, Insee et calculs Capiscu.')}
<div class="bb dd"><div><h3>Le soleil peut quand même jouer</h3>
<p>Au Royaume-Uni, une grande étude a trouvé moins de décès chez les personnes les plus exposées. Mais une synthèse de toutes les recherches arrive à des résultats contradictoires, et le soleil reste la première cause des cancers de la peau.</p>
</div><div><h3>Son effet le plus solide est indirect</h3>
<p>En Angleterre, les personnes âgées bougent jusqu’à 10 % de moins quand il fait mauvais ou que les jours sont courts. Le beau temps fait sortir, marcher et voir du monde.</p></div></div></div>
<div class="tx bl"><div class="ba">{V('Peut jouer, pas prouvé ici')}<h2>L’alimentation</h2>
<p>Sur le principe, la piste est sérieuse. Chez les seniors, bien suivre un régime méditerranéen va avec 23 % de risque de décès en moins.</p>
<p>Encore faut-il manger comme ça. On n’a trouvé aucune étude récente sur ce que les Corses mettent vraiment dans leur assiette.</p></div>
{barres([('Corse',8.4,1),('France',7.1,0)],8.4,'Part des 18 à 79 ans qui déclarent un diabète en 2024. Santé publique France. Pour la Corse, le vrai chiffre se situe entre 6,1 % et 11,2 %.')}
<div class="bb"><p>Et un indice va dans l’autre sens. La Corse fait partie des régions de l’Hexagone où le diabète est le plus fréquent, alors que cette maladie est liée en partie à l’alimentation.</p></div></div>
<div class="tx bl"><div class="ba">{V('Un vrai indice')}<h2>Le mouvement</h2>
<p>La Corse est la région la moins sédentaire de l’Hexagone. On y passe moins de temps assis, et la sédentarité est liée à une mortalité plus forte, selon l’OMS.</p>
<p>En Corse, les hommes sont encore moins assis que les femmes. Seulement 16 % d’entre eux dépassent 7 heures par jour, contre 26 % des femmes.</p></div>
{barres([('Corse',21,1),('France',28,0)],28,'Part des 18 à 79 ans assis plus de 7 heures par jour en 2024. Santé publique France.')}
<div class="bb dd"><div><h3>Ce n’est pas une question de sport</h3>
<p>On ne fait pas plus de sport en Corse qu’ailleurs. Environ 4 adultes sur 10 en font régulièrement, comme dans le reste du pays.</p>
</div><div><h3>La différence vient peut-être du travail</h3>
<p>En Corse, un tiers des cadres restent assis plus de 7 heures par jour, contre 6 % des ouvriers. Or le bâtiment, les hôtels et les restaurants représentent 23 % des emplois salariés en Corse, contre 11 % en métropole. L’île est aussi la région où le moins de métiers peuvent se faire en télétravail.</p></div></div></div>
<div class="tx ill"><figure><img src="@img/cartes.jpg" alt="Quatre hommes âgés jouent aux cartes dehors" width="1200" height="764" loading="lazy"><figcaption>Partie de cartes à Funchal, au Portugal. Photo d’illustration, alexandr Kornienko, Unsplash.</figcaption></figure></div>
<div class="tx bl"><div class="ba">{V('L’indice le plus net')}<h2>La famille, les amis, le village</h2>
<p>En Corse, 22 % des 85 ans et plus vivent avec un enfant ou un autre proche, sans compter le conjoint. En France, c’est 8 %.</p>
<p>Sur le continent, cette façon de vivre est devenue rare. En 1990, 24 % des Français de cet âge vivaient encore ainsi. La Corse a gardé ce que le continent a perdu.</p></div>
{barres([('Avec un proche, Corse',22,1),('Avec un proche, France',8,0),('En établissement, Corse',11,1),('En établissement, France',19,0)],22,'Mode de vie des 85 ans et plus en 2021. Insee. En établissement, surtout en maison de retraite. Le chiffre va de 10 % en Haute-Corse à 11 % en Corse-du-Sud.')}
<div class="bb dd"><div><h3>On se sent aussi moins seul</h3>
<p>Dans une enquête de 2025, 3 % des 60 ans et plus se sentent seuls tous les jours ou souvent en Corse, contre 13 % en France. C’est le taux le plus bas de métropole. Il faut rester prudent, parce que seulement 111 personnes ont répondu sur l’île. Le vrai chiffre peut aller de 1 % à 8 %.</p>
<p>Or les liens comptent pour la santé. Selon l’OMS, la solitude est associée à plus de 871 000 décès par an dans le monde, et des liens forts peuvent allonger la vie.</p>
</div><div><h3>Mais ça ne suffit pas non plus</h3>
<p>Dans les départements d’outre-mer, 29 % des 85 ans et plus vivent avec un proche, encore plus qu’en Corse. Pourtant l’espérance de vie y est plus basse qu’en métropole. Et tous les anciens ne sont pas entourés. En Corse, 3 seniors sur 10 vivent seuls.</p></div></div></div>
<div class="tx bl"><div class="ba">{V('Une piste dont on parle peu')}<h2>L’alcool</h2>
<p>La Corse est la région de l’Hexagone où le moins d’hommes boivent trop. C’est un indice solide, parce que l’écart est net et que l’avance de la Corse se joue justement chez les hommes.</p></div>
{barres([('Hommes, Corse',24.7,1),('Hommes, France',30.3,0),('Femmes, Corse',13.5,1),('Femmes, France',14.6,0)],30.3,'Part des 18 à 79 ans qui dépassent les repères de consommation à moindre risque, en 2024. Santé publique France.')}
<div class="bb"><h3>Pas d’avantage côté tabac</h3>
<p>En Corse, 19 % des adultes fument tous les jours, contre 17 % en France. L’écart est trop petit pour dire qu’on fume plus, mais on ne fume pas moins. Chez les femmes, le niveau est même très élevé.</p></div></div>
<div class="tx du"><div>{V('Impossible à mesurer ici')}<h2>Les départs et les arrivées</h2>
<p>En Corse, 45 % des habitants sont nés ailleurs. Et ceux qui déménagent loin sont souvent en meilleure santé que la moyenne. Les chercheurs appellent ça l’effet du migrant en bonne santé.</p>
<p>Si des personnes plutôt en forme s’installent sur l’île, l’espérance de vie monte sans que rien ne change pour les autres. On ne connaît pas l’ampleur de cet effet en Corse.</p></div>
<div><h3>Et la génétique ?</h3>
<p>Elle joue un rôle dans la longévité, partout dans le monde. Mais les gènes d’une population ne changent pas en 30 ans. La génétique ne peut donc pas expliquer pourquoi la Corse est passée de derrière à devant depuis 1990.</p></div></div>
<div class="tx bl"><div class="ba"><h2>Vivre plus vieux, mais pas toujours en forme</h2>
<p>En Corse, 10 % des plus de 60 ans qui vivent chez eux sont en perte d’autonomie, contre 7 % en métropole. Cela représente environ 10 000 personnes.</p></div>
{barres([('Corse',9.9,1),('Métropole',7.2,0)],9.9,'Part des 60 ans et plus en perte d’autonomie parmi ceux qui vivent à domicile, 2021. Drees et Insee.')}
<div class="bb dd"><div><p>Une partie de l’écart vient sans doute du fait que l’île garde ses anciens à la maison, alors qu’ailleurs les plus fragiles sont plus souvent en établissement. Il y a d’ailleurs 2 fois moins de places de maison de retraite en Corse que dans le reste du pays.</p>
</div><div><p>La famille prend le relais. Parmi les seniors en perte d’autonomie, 9 sur 10 sont aidés par leur entourage.</p></div></div></div>
<div class="tx bl"><div class="ba"><h2>Non, la Corse n’a pas le plus de centenaires</h2>
<p>On pourrait le croire, mais c’est faux. Début 2025, l’île comptait 148 centenaires. Rapporté à la population, c’est moins que la moyenne, et la 10e place sur 13 régions.</p></div>
{barres([('Provence-Alpes-Côte d’Azur',74,0),('France',51,0),('Corse',41,1)],74,'Centenaires pour 100 000 habitants au 1er janvier 2025. Eurostat, calculs Capiscu, données provisoires.','')}
<div class="bb dd"><div><p>Ce n’est pas contradictoire. L’espérance de vie mesure les risques de mourir aujourd’hui. Le nombre de centenaires dépend des naissances d’il y a 100 ans, et de ceux qui sont partis ou arrivés depuis.</p>
</div><div><p>Ça pourrait changer. L’Insee prévoit environ 2 000 centenaires en Corse vers 2070.</p></div></div></div>
<div class="tx bl"><div class="ba"><h2>Alors, pourquoi vit-on plus vieux en Corse ?</h2>
<p class="ccl">Sans doute grâce à la façon d’y vivre.</p>
<p>Ni l’argent, ni l’hôpital, ni le soleil ne suffisent à expliquer l’avance de la Corse. Les 3 indices les plus nets viennent du quotidien. On est plus entouré, on reste moins assis, et moins d’hommes boivent trop.</p>
<p>Aucune de ces raisons ne suffit toute seule, mais elles peuvent se renforcer. Le beau temps fait sortir, sortir fait bouger et voir du monde, et être entouré aide à rester en vie.</p>
<h3>Mais rien n’est acquis</h3>
<p>En 1990, on vivait moins longtemps en Corse que la moyenne française. Et en 30 ans, la part des 85 ans et plus qui vivent avec un proche est passée de 24 % à 8 % en France. Si la Corse suit le même chemin, elle peut perdre son meilleur atout.</p>
<p class="ex2">Ce sont des indices, pas encore des preuves. Pour en être sûr, il faudrait suivre des milliers de Corses pendant des années. À notre connaissance, personne ne l’a encore fait.</p></div>
<ul class="q">
<li><b>Être entouré,</b> l’indice le plus net.</li>
<li><b>Rester moins assis,</b> un vrai indice, surtout chez les hommes.</li>
<li><b>Boire moins d’alcool,</b> un vrai indice chez les hommes.</li>
<li><b>Le soleil,</b> qui aide peut-être, sans suffire.</li>
<li><b>L’alimentation,</b> qui peut jouer, mais rien ne le prouve ici.</li>
<li><b>Les arrivées,</b> un effet possible qu’on ne sait pas mesurer.</li>
</ul></div>
<div class="tx"><p class="fin">Et chez toi, qui est le doyen ou la doyenne du village ?</p>
<button class="go" id="pt" type="button">Partager le décryptage</button>
<a class="lire" href="@art"><span class="s">À lire aussi</span><b>Le peuple corse peut-il disparaître ?</b></a>
<details class="so"><summary>Comment on a calculé</summary><div class="src">
<p>L’Insee publie l’espérance de vie des femmes et celle des hommes. Pour avoir un seul chiffre par région, on a fait la moyenne simple des deux. Eurostat, qui calcule un chiffre pour l’ensemble de la population, trouve aussi 84,0 ans pour la Corse en 2024.</p>
<p>La Corse compte peu d’habitants, donc ses chiffres bougent plus d’une année à l’autre que ceux des grandes régions. Il faut regarder la tendance plutôt qu’une seule année.</p>
<p>Le baromètre de Santé publique France et l’enquête des Petits Frères des Pauvres sont des sondages. Quand la marge d’erreur est grande, on l’écrit.</p>
<p>Pour la solitude, la fourchette de 1 % à 8 % est un calcul de Capiscu à partir des 111 réponses.</p></div></details>
<details class="so"><summary>Sources</summary><ul class="src">
<li>{A("https://www.insee.fr/fr/statistiques/2012749","Insee, espérance de vie 2025 par région et département")}</li>
<li>{A("https://www.insee.fr/fr/statistiques/8973577","Insee, bilan démographique 2025 de la Corse")}, avril 2026</li>
<li>{A("https://doi.org/10.2908/DEMO_R_MLIFEXP","Eurostat, espérance de vie par région depuis 1990")}</li>
<li>{A("https://gallica.bnf.fr/ark:/12148/bpt6k6327136m/texteBrut","Insee, Tableaux de l’économie corse")}, pour les années 1982 et 1990</li>
<li>{A("https://www.ces-asso.org/wp-content/uploads/2021/09/Sante-et-territoires.pdf","Collège des économistes de la santé, d’après la Fnors")}, baisse de la mortalité entre 1991-1997 et 2001-2007</li>
<li>{A("https://www.insee.fr/fr/statistiques/8679561","Insee, espérance de vie selon le niveau de vie")}, décembre 2025</li>
<li>{A("https://www.insee.fr/fr/statistiques/2012803","Insee, taux de pauvreté par âge en 2023")}, mai 2026</li>
<li>{A("https://www.vie-publique.fr/loi/296543-corse-creation-dun-chu-proposition-de-loi","Vie publique, proposition de loi sur le CHU de Corse")}, 2026</li>
<li>{A("https://isula.corsica/cesec/file/222338","Cesec de Corse, déplacements médicaux vers le continent")}, 2018</li>
<li>{A("https://www.insee.fr/fr/statistiques/7729025","Insee, seniors en perte d’autonomie en Corse")}, décembre 2023</li>
<li>{A("https://www.insee.fr/fr/statistiques/9002447","Insee, maintien à domicile des seniors en Corse")}, juin 2026</li>
<li>{A("https://donneespubliques.meteofrance.fr/FichesClim/FICHECLIM_13054001.pdf","Météo-France, fiches climatologiques")} de Marignane, Ajaccio, Paris et Lille</li>
<li>{A("https://pubmed.ncbi.nlm.nih.gov/39094281/","Étude UK Biobank sur les ultraviolets et la mortalité")}, 2024</li>
<li>{A("https://openresearch.nihr.ac.uk/articles/5-51","Synthèse des études sur le soleil et la mortalité")}, NIHR, 2025</li>
<li>{A("https://publications.mrc-epid.cam.ac.uk/publication/2774","Étude EPIC-Norfolk sur la météo et l’activité des seniors")}</li>
<li>{A("https://pubmed.ncbi.nlm.nih.gov/39599734/","Synthèse des études sur le régime méditerranéen après 60 ans")}, 2024</li>
<li>{A("https://www.santepubliquefrance.fr/sites/default/files/cadic_files/documents/spf00006402.pdf","Santé publique France, baromètre 2024 en Corse")}, mai 2026</li>
<li>{A("https://www.who.int/mediacentre/factsheets/fs385/fr/","OMS, activité physique et sédentarité")}</li>
<li>{A("https://www.insee.fr/fr/statistiques/8284972","Insee, emplois et télétravail en Corse")}, novembre 2024</li>
<li>{A("https://www.insee.fr/fr/statistiques/8349408","Insee, avec qui vivent les seniors")}, février 2025</li>
<li>{A("https://www.petitsfreresdespauvres.fr/wp-content/uploads/2025/09/BAROMETRE-10-2025_V21_BD.pdf","Baromètre 2025 Petits Frères des Pauvres, Solitude et isolement, quand on a plus de 60 ans en France")}</li>
<li>{A("https://who.int/news/item/30-06-2025-social-connection-linked-to-improved-heath-and-reduced-risk-of-early-death","OMS, liens sociaux et santé")}, juin 2025</li>
<li>{A("https://www.insee.fr/fr/statistiques/9111757","Insee, où sont nés les habitants de Corse")}, novembre 2026</li>
<li>{A("https://www.ined.fr/fr/ressources-methodes/ined-digests/immigrant-en-bonne-sante-le-role-de-la-selection-par-le-niveau-dinstruction","Ined, l’effet de l’immigrant en bonne santé")}</li>
<li>{A("https://doi.org/10.2908/DEMO_R_D2JAN","Eurostat, population par âge et par région")}, 2025</li>
<li>{A("https://www.insee.fr/fr/statistiques/fichier/version-html/6663439/co_ina_43.pdf","Insee, projections de population en Corse")}, novembre 2022</li>
<li>Photo du haut de page, Aysegul Aytören, Unsplash. Photo d’illustration.</li>
</ul></details>
<p class="s">Une erreur, une précision ? Écris à <a href="https://www.instagram.com/capiscu.corsica/">Capiscu sur Instagram</a>, on corrige et on l’indique dans l’article.</p>
</div></article>'''
_mots=len(re.sub(r'<[^>]+>',' ',VIEUX[:VIEUX.index('class="so"')]).split()); VIEUX=VIEUX.replace('@mn',str(max(1,round(_mots/210)))); MOTS_V=_mots
VIEUX=''.join(x if x.startswith('<') else re.sub(r'(\d) (?=\d{3}(?!\d))','\\1\u00a0',re.sub(r' (?=[%?»])|(?<=«) |(?<=\d) (?=(?:h|ans|an|mois|fois|heures)\b)','\u00a0',x)) for x in re.split(r'(<[^>]+>)',VIEUX))
CSS_VIEUX='''
.dd>div>:first-child{margin-top:0}.dd>div+div{margin-top:36px}.dd>div+div>p:first-child{margin-top:-20px}.dd .tb{margin-top:0}
.ccl{text-wrap:balance;color:var(--k);font-weight:800;font-size:clamp(26px,7vw,34px)!important;line-height:1.14!important;letter-spacing:-.035em;margin-bottom:6px}
.vx .bar div i{width:calc((100% - 92px)*var(--l)/.72)}.vx .bar div b{margin-left:calc((100% - 92px)*var(--l)/.72 + 10px)}.js .vx .bar:not(.vu) i{width:0}
/* ---- décryptage « On vit plus vieux » */
.vx .ph img{object-position:50% 36%}
#s4 .gl{gap:22px}#s4 .gl b{display:block;font-size:clamp(34px,10vw,50px)}#s4 .gl span{display:block;font-size:17px;margin-top:3px}#s4 .gl em{margin-left:auto;font-style:normal;font-size:clamp(24px,7vw,34px);font-weight:800;letter-spacing:-.04em;color:var(--e)}
.vx .cm .ch2{margin-top:20px}.vx .cl{font-weight:700;margin-top:18px;min-height:4.7em}
.map2{margin:20px 0 0}.map2 path{stroke:#0A3439;stroke-width:1.6;stroke-linejoin:round;transition:fill .25s}.map2 text{font-size:14.5px;font-weight:700;letter-spacing:-.02em}.map2 text[data-r="94"]{font-size:27px;font-weight:800;letter-spacing:-.045em}
.vd{color:var(--k);font-weight:700;font-size:19px;margin-bottom:-2px}.vx .vd+h2{margin-top:2px;margin-bottom:12px}.art .vd{margin-top:60px}
.gd{padding-top:12px!important}.gd h2{font-size:clamp(36px,9.6vw,56px)!important}
.rk ol{list-style:none;margin:0;padding:0}.rk li{list-style:none}.rk li{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:13px 0;border-top:1px solid rgba(163,211,218,.28);font-size:20px;font-weight:600}.rk li:last-child{border-bottom:1px solid rgba(163,211,218,.28)}.rk b{font-size:24px;font-weight:800;letter-spacing:-.03em;white-space:nowrap}.rk .k{color:var(--k)}.rk .k span{font-weight:800}
.tb table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}.tb th,.tb td{padding:13px 0 13px 10px;text-align:right;font-size:18px;font-weight:700;border-top:1px solid rgba(163,211,218,.28);white-space:nowrap}.tb thead th{border-top:0;font-size:15px;font-weight:600;color:var(--e);padding-bottom:8px;vertical-align:bottom}.tb th:first-child{text-align:left;padding-left:0;font-weight:600}.tb tbody tr:last-child>*{border-bottom:1px solid rgba(163,211,218,.28)}.tb .k>*{color:var(--k)}
.ill figure{margin:60px 0 0}.ill img{display:block;width:100%;height:auto;border-radius:18px}
.lire{display:block;text-decoration:none;color:#fff;margin-top:44px;padding-top:20px;border-top:1px solid rgba(163,211,218,.28)}.lire b{display:block;font-size:clamp(23px,6vw,30px);line-height:1.15;font-weight:800;letter-spacing:-.03em;text-decoration:underline var(--k) 3px;text-underline-offset:6px;margin-top:4px}.lire+.so{margin-top:34px}.so+.so{margin-top:0;border-top:0}.src p{font-size:16px;line-height:1.5;color:var(--b)}
footer nav[aria-label="Pied de page"]{gap:0 20px}
/* accueil : la liste des décryptages */
.dq{display:grid;gap:44px;margin:26px 0 30px}.dq a{display:block;text-decoration:none}.dq img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;object-position:60% 82%;border-radius:18px}.dq li:first-child img{object-position:50% 34%}#une.uv img{object-position:28% 40%}@media(max-width:860px){#une.uv img{height:60%;object-position:48% 0}#une.uv::after{background:linear-gradient(0deg,#0A3439 40.5%,rgba(10,52,57,.74) 51%,rgba(10,52,57,0) 70%)}}.dq h3{font-size:clamp(25px,6.6vw,34px);line-height:1.1;margin-top:18px;text-wrap:balance}.dq p{margin-top:8px;font-size:18px;line-height:1.45;max-width:32em}
@media(max-width:379px){.tb th,.tb td{font-size:15px;padding-left:5px}.tb thead th{font-size:13px}.vx .bar div{grid-template-columns:96px minmax(0,1fr);font-size:15px}}
@media(min-width:960px){
.bl:has(>.dd)>figure{grid-area:1/2;align-self:center}.bl>.dd{grid-area:2/1/3/3;display:grid;grid-template-columns:minmax(0,1fr) 640px;gap:0 96px;margin-top:52px}.bl>.dd>div,.dd>div+div>p:first-child{margin-top:0}.art:not(.vx) .bl:has(>.bb>h3:first-child)>figure{grid-area:1/2}
.vx .ph img{object-position:50% 33%;height:min(62svh,660px)}
.map2{margin:0}.map2 svg{width:min(100%,600px);margin:0 auto}.map2 figcaption{text-align:center}
.vd{font-size:21px}.art .vd{margin-top:0}.art .bl:has(>.ba>.vd){margin-top:104px}.art .du:has(.vd),.vx .du:has(h2){margin-top:104px}.vx .du h2{margin-top:0;margin-bottom:14px}.vx .du:has(h2) h3{margin-top:8px}
.gd{margin-top:120px!important;display:grid;grid-template-columns:minmax(0,1fr) 640px;gap:0 96px;align-items:end}.gd h2{margin:0!important;font-size:72px!important}.gd p{margin:0!important}
.bb .tb{max-width:640px}.tb th,.tb td{font-size:20px;padding:15px 0 15px 14px}.tb thead th{font-size:16px}.rk li{font-size:22px;padding:15px 0}.rk b{font-size:27px}
.ill figure{margin:104px auto 0;max-width:1000px}
.dq{grid-template-columns:1fr 1fr;gap:0 56px;margin:36px 0 34px}.dq p{font-size:20px}
}
@media(hover:hover){.dq a:hover h3{text-decoration:underline var(--k) 3px;text-underline-offset:6px}}
@media(min-width:960px) and (max-width:1180px){.gd,.bl>.dd{grid-template-columns:minmax(0,1fr) 460px;gap:0 48px}}
'''
VIEUX_JS='const REG='+json.dumps({'m':MO,'h':HO,'f':FE},separators=(',',':'))+f',EF={json.dumps(EF)},EC={json.dumps(EC)};\n'+open(R+'src/js/vieux.js',encoding='utf-8').read()
