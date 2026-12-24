# décryptage « Pourquoi la Corse reste si attachée aux traditions chrétiennes », validé par Anthony le 24 décembre 2026
_CB=lambda L,m,f:'<div class="dl"><ul>'+''.join(f'<li{" class=on" if c else ""}><span>{n}</span><i><em style="width:{v/m*100:.1f}%"></em></i><b>{f(v)}</b></li>' for n,v,c in L)+'</ul></div>'
_BA=(320/365636*1e5,13234/69.1e6*1e5); assert 87<_BA[0]<89 and 19<_BA[1]<19.5 and _BA[0]/_BA[1]>4.5
# couvents franciscains d'avant la Revolution, liste Wikipedia recoupee (Santo-Pietro compte 1 fois, Saint-Julien de Bonifacio et la Mission de Bastia ecartes)
import json as _j,collections as _co
_COUV='Ersa,Luri,Cagnano,Brando,San-Martino-di-Lota,Santa-Reparata-di-Balagna,Speloncato,Santo-Pietro-di-Tenda,Bastia,Corte,Vescovato,Linguizzetta,Ampriani,Piedicorte-di-Gaggio,Prunelli-di-Fiumorbo,Ajaccio,Olmeto,Rogliano,Pino,Canari,Nonza,Calvi,Zilia,Corbara,Costa,Oletta,Bastia,Lucciana,Calacuccia,Castifao,Corte,Venzolasca,Talasani,Cervione,Morosaglia,Piedicroce,Piazzali,Alando,Matra,Vico,Ajaccio,Valle-di-Mezzana,Santa-Maria-Siché,Petreto-Bicchisano,Sainte-Lucie-de-Tallano,Bonifacio,Sisco,Brando,Murato,Bastia,Omessa,Ghisoni,Cateri'.split(',')
assert len(_COUV)==53
_MA={m[1]:(m[4],m[5]) for m in _j.load(open('/home/claude/site/src/mairies.json'))}
_XY=lambda la,lo:(38.5+(22.1+(lo-8.757)*(88.7-22.1)/(9.451-8.757))*2.464,(4.4+(42.959-la)*(96.6-4.4)/(42.959-41.387))*5.45)
_vu=_co.Counter();_cr=''
for c in _COUV:
    x,y=_XY(*_MA[c]);x+=_vu[c]*-9;_vu[c]+=1
    _cr+=f'<path class="{"k" if c in ("Piedicroce","Piazzali") else ""}" d="M{x:.1f} {y-4.5:.1f}v9M{x-3.1:.1f} {y-1.5:.1f}h6.2"/>'
_NO=[('Bastia',42.702,9.451,8,-1,'start'),('Calvi',42.566,8.757,-8,4,'end'),('Orezza',42.374,9.367,55,1,'k'),('Alisgiani',42.331,9.419,42,11,'k'),('Corti',42.306,9.149,-17,14,'end'),('Vicu',42.166,8.797,-8,5,'end'),('Aiacciu',41.919,8.739,-20,5,'end'),('Tallà',41.698,9.066,9,5,'start'),('Bunifaziu',41.387,9.157,-9,4,'end')]
_no=''.join(f'<text x="{_XY(a,o)[0]+dx:.0f}" y="{_XY(a,o)[1]+dy:.0f}" {'class="k"' if an=='k' else f'text-anchor="{an}"'}>{n}</text>' for n,a,o,dx,dy,an in _NO)
CONV=f'''<div class="mm cvt"><picture><source media="(min-width:960px)" srcset="@img/meteo-grand.webp"><img src="@img/meteo.webp" width="591" height="1307" loading="lazy" alt=""></picture><svg viewBox="0 0 350 545" role="img" aria-label="Carte de 53 couvents franciscains de Corse fondés avant la Révolution, très nombreux dans le Nord et en Castagniccia">{_cr}{_no}</svg></div>'''
RELI=fr(f'''<article class="art vx sv" id="re">
<div class="tx te"><figure class="ouv"><img src="@img/catenacciu-procession.webp" width="790" height="750" alt="Des confrères en cape rouge entourent le pénitent qui porte la croix, la nuit, à Sartène"><figcaption>U Catenacciu, à Sartène, en avril 2009. Photo Tiresa, Wikimedia Commons, domaine public, passée en noir et blanc.</figcaption></figure><h1>Pourquoi la Corse reste si attachée aux traditions chrétiennes</h1>
<p class="chapo">Les églises se vident le dimanche, mais les processions attirent toujours et les confréries se multiplient. Une explication ressort. En Corse, ces traditions n’appartiennent pas qu’aux prêtres. Les habitants les portent depuis des siècles.</p></div>
<div class="tx bl"><div class="ba"><h2>L’attachement est plus fort que sur le continent</h2>
<p>À Pâques 2026, 320 adultes ont été baptisés en Corse. Par rapport à la population, c’est plus de 4 fois la moyenne française.</p>
<p>Les enfants aussi sont plus souvent baptisés. En 2013, dernière comparaison que nous ayons trouvée, on comptait 53 baptêmes pour 100 naissances en Corse, contre 36 en France.</p>
<p>La Corse n’est pas seule dans ce cas. En 2012, une étude de l’Ifop la classait parmi les bastions catholiques du pays, avec la Bretagne, le Pays basque et une partie de l’Est.</p>
<p>On pourrait en conclure que les Corses croient plus que les autres. Ce n’est pas si simple.</p></div>
<figure>{_CB([("Corse",_BA[0],1),("France",_BA[1],0)],_BA[0],lambda v:f'{v:.0f}')}
<figcaption>Adultes baptisés à Pâques 2026 pour 100 000 habitants. France 3 Corse et Conférence des évêques de France, population Insee, calcul Capiscu.</figcaption></figure></div>
<div class="tx bl"><div class="ba"><h2>Pourtant, la foi n’explique pas tout</h2>
<p>Pour 72 % des habitants, le catholicisme joue encore un rôle important dans la société corse. Mais 74 % disent que la foi est peu importante dans leur propre vie.</p>
<p>Cela se voit dans les églises. Elles se remplissent pour Noël, pour les fêtes patronales et pour les enterrements, beaucoup moins le dimanche. Et les prêtres sont de moins en moins nombreux.</p>
<p>Quant aux 9 Corses sur 10 qui seraient catholiques, le chiffre vient de l’Église, et aucune étude récente ne le confirme.</p></div>
<figure>{_CB([("Important dans la société",72,1),("Important dans sa vie",26,0)],72,lambda v:'72 %' if v==72 else 'environ 1 sur 4')}
<figcaption>La place du catholicisme, puis celle de la foi. Sondage Opinion of Corsica pour Paroles de Corse et C2C, publié en novembre 2024, 505 habitants, marge d’erreur de 3 à 5 points. Nous n’avons pas trouvé la même question posée sur le continent.</figcaption>
<div class="pre">{_CB([("1950",300,0),("2023",80,1)],300,lambda v:'environ 300' if v==300 else str(v))}<figcaption>Nombre de prêtres en Corse. France 3 Corse, 2023.</figcaption></div></figure></div>
<div class="tx hs"><h2>Alors, qu’est-ce qui fait tenir ces traditions ?</h2><p>Aucune étude ne mesure le poids de chaque cause. Mais les travaux des chercheurs et l’histoire de l’île donnent des pistes. Il faut remonter au Moyen Âge, quand la religion est sortie des églises.</p></div>
<div class="tx bl"><div class="ba"><h2>Tout commence avec les franciscains</h2>
<p>Entre le XIIIe et le XVe siècle, les franciscains prêchent en corse et font sortir les cérémonies dans la rue et sur les chemins. Selon la chercheuse Angelina Antonetti, les processions viennent de là.</p>
<p>Leurs couvents finissent par couvrir l’île. En 1769, on en compte 63, avec environ 650 religieux.</p>
<p>Dehors, les habitants ne sont plus seulement spectateurs. Ils prennent une vraie place dans les rites, les femmes aussi. Encore faut-il s’organiser pour les faire vivre, et c’est le rôle des confréries.</p></div>
<figure>{CONV}<figcaption>53 couvents franciscains fondés avant la Révolution, placés sur leur commune. En rouge, le couvent d’Orezza, où l’indépendance est proclamée en 1735, et celui d’Alisgiani, où Théodore devient roi en 1736. Nous n’avons pas pu placer les autres. Liste de Wikipédia, recoupée par Capiscu. Total de 1769 donné par l’historien Pierre Moracchini.</figcaption></figure></div>
<div class="tx ill"><figure><img src="@img/fresques-sermanu.webp" width="1267" height="845" loading="lazy" alt="Fresque du Christ entouré de la Vierge et de saint Jean-Baptiste, au-dessus des apôtres"><figcaption>Fresques du XVe siècle dans la chapelle San Niculaiu, à Sermanu. Photo Cosudibastia, Wikimedia Commons, <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.fr">CC BY-SA 4.0</a>, recadrée.</figcaption></figure></div>
<div class="tx du"><div><h2>Les confréries entrent dans la vie de tous</h2>
<p>Ces groupes d’habitants ne s’occupaient pas que des processions. Les confrères aidaient les malades et les pauvres, et enterraient les morts. Contre une cotisation chaque année, les membres avaient droit à une messe, des bougies et un cercueil.</p>
<p>Ce rôle n’a pas disparu. À Calvi, la confrérie Saint-Antoine-Abbé chante à tous les enterrements. À Casamacciuli, la confrérie aide les personnes âgées, surtout l’hiver.</p></div>
<div><h2>La fête religieuse devient celle du village</h2>
<p>À force d’être portée par les habitants, la procession finit par les représenter. Elle les relie à leur terre, à leurs morts et aux villages voisins. À San Bertuli d’Orezza, on tourne la statue vers les 4 points cardinaux pour bénir les 4 pieve autour.</p>
<p>La fête peut même se passer de prêtre. À Sermanu, de 2021 à 2023, des chanteurs et des fidèles ont assuré eux-mêmes l’office de Sant’Alesiu.</p></div></div>
<div class="tx ill"><figure><img src="@img/zilia-1900.webp" width="946" height="566" loading="lazy" alt="Un prêtre et les habitants de Zilia devant l’église, face à un troupeau de cochons"><figcaption>La bénédiction des cochons à Zilia, au début du XXe siècle. Carte postale Lévy, Wikimedia Commons, domaine public, recadrée.</figcaption></figure></div>
<div class="tx bl"><div class="ba"><h2>Puis celle de toute une nation</h2>
<p>En 1735, ce lien dépasse le village. Au couvent franciscain d’Orezza, les chefs corses rompent avec Gênes et placent l’île sous la protection de l’Immaculée Conception. Le Dio vi salvi Regina devient leur hymne.</p>
<p>Près de 3 siècles plus tard, l’hymne corse est toujours un chant à la Vierge, et a Festa di a Nazione se fête le 8 décembre, jour de l’Immaculée Conception.</p></div>
<figure class="orz"><img src="@img/couvent-orezza.webp" width="1105" height="795" loading="lazy" alt="Les ruines du couvent d’Orezza et son clocher, à Piedicroce"><figcaption>Le couvent d’Orezza, à Piedicroce, aujourd’hui en ruine. Photo Pierre Bona, Wikimedia Commons, <a href="https://creativecommons.org/licenses/by-sa/3.0/deed.fr">CC BY-SA 3.0</a>, recadrée et passée en noir et blanc.</figcaption></figure></div>
<div class="tx bl"><div class="ba"><h2>Au XXe siècle, tout a failli disparaître</h2>
<p>Ces traditions tenaient grâce aux villages. Quand les villages se sont vidés, elles ont vacillé avec eux. En 1905, chaque village avait sa confrérie, parfois 2. Après les guerres et les départs vers les villes, beaucoup se sont éteintes.</p>
<p>Le Riacquistu a renversé le mouvement. En cherchant à sauver la langue et les chants, des groupes ont retrouvé les chants sacrés. Certaines confréries ont réappris les leurs grâce à des enregistrements de 1949. D’autres n’ont rien retrouvé, et elles en inventent.</p>
<p>Le retour continue aujourd’hui. Le nombre de confréries augmente, et en Alisgiani, les plus jeunes rallument u falloru depuis le début des années 2000.</p></div>
<figure>{_CB([("Fin 2024",92,0),("2026",106,1)],106,lambda v:str(v))}
<figcaption>Nombre de confréries en Corse. Ouest-France en décembre 2024, annuaire du diocèse en 2026.</figcaption></figure></div>
<div class="tx hs"><h2>On y revient souvent pour rester corse</h2><p>Ce retour est passé par la culture avant de passer par la foi, et cela change la raison d’y venir. Angelina Antonetti, qui a consacré sa thèse à ces traditions, raconte que des confrères viennent d’abord pour sauver leur culture et leur identité, sans forcément croire en Dieu. La foi arrive parfois ensuite.</p><p>Son collègue Sébastien Quenot parle d’un catholicisme d’appartenance, plus que de croyance ou de pratique. Cela aide à comprendre le sondage du début. On peut tenir à la procession de son village sans aller à la messe. À Sartène, u Catenacciu attire encore entre 3 000 et 4 000 personnes chaque année.</p></div>
<div class="tx ill cx"><figure><img src="@img/catenacciu-croix.webp" width="725" height="870" loading="lazy" alt="La croix en bois et les chaînes du Catenacciu, contre un mur de l’église Sainte-Marie de Sartène"><figcaption>La croix et les chaînes du Catenacciu, dans l’église Sainte-Marie de Sartène. Photo Isiwal, Wikimedia Commons, <a href="https://creativecommons.org/licenses/by-sa/3.0/deed.fr">CC BY-SA 3.0</a>, recadrée.</figcaption></figure></div>
<div class="tx hs"><h2>Voilà pourquoi ces symboles comptent autant</h2><p>Quand la religion fait partie de l’identité, une crèche ou une statue n’est plus seulement un objet de culte. Ajaccio installe une crèche dans le hall de sa mairie, et cet hiver, plusieurs communes de Haute-Corse en ont mis sur leurs ronds-points.</p><p>Mais ces symboles se trouvent alors dans l’espace public, et le débat peut vite devenir politique. En décembre 2025, un candidat aux municipales a apporté une crèche à la mairie de Bastia, qui en avait déjà une, et le maire s’y est opposé. 2 autres affaires ont marqué l’île en 2026.</p></div>
<div class="tx du"><div><h2>À Porto-Vecchio, 1 000 personnes pour une statue</h2>
<p>La Vierge du rond-point du Stabiacciu était là depuis 2020. Dans la nuit du 30 septembre au 1er octobre 2026, 2 saisonniers l’ont détruite en se filmant.</p>
<p>Le 21 novembre, près de 1 000 personnes sont venues pour son retour, et la foule a chanté le Dio vi salvi Regina, l’hymne de 1735.</p>
<p>Le 23 novembre, les 2 hommes ont été condamnés à 18 mois de prison, dont 6 mois ferme pour l’un et 3 mois pour l’autre, sous bracelet électronique. Le tribunal n’a pas retenu le motif religieux.</p></div>
<div><h2>À Quasquara, la justice a dit non à la croix</h2>
<p>L’attachement a aussi ses limites, celles de la loi. La commune avait installé une croix de 3 mètres à l’entrée du village en 2022, et une habitante a demandé son retrait au nom de la laïcité.</p>
<p>La cour d’appel de Marseille lui a donné raison le 26 juin 2026, après le tribunal de Bastia. La loi de 1905 interdit d’ajouter un symbole religieux sur un emplacement public.</p>
<p>La pétition pour garder la croix a dépassé 42 000 signatures. Là encore, ses défenseurs parlent de patrimoine et d’identité, plus que de foi.</p></div></div>
<div class="tx hs"><h2>Ce qu’il faut retenir</h2><p>La messe dépend du prêtre. La procession, le chant et la confrérie dépendent des habitants. C’est sans doute pour cela que ces traditions tiennent, alors que la pratique recule.</p><p>Des franciscains au Riacquistu, elles ont aussi servi à autre chose que prier. On y retrouve son village, ses morts, sa langue et ses chants.</p><p>Angelina Antonetti y voit aussi un risque. Une tradition gardée sans la foi peut mener au repli identitaire.</p></div>
{FINP([
A("https://www.pressreader.com/france/la-vie-quercynoise/20260402/282656104001739","France 3 Corse, les 320 baptêmes d’adultes")+", avril 2026",
A("https://catechese.catholique.fr/wp-content/uploads/sites/15/2026/03/20260325_Dossier_presse_catechumenes_2026.pdf","Conférence des évêques de France, enquête sur les baptêmes de Pâques")+", mars 2026",
A("https://privatif.fr/sites/laverite/eglise/bapt1.pdf","La vérité des chiffres, baptêmes et catholiques par diocèse")+", 2014",
A("https://www.jean-jaures.org/wp-content/uploads/drupal_fjj/publication-print/religiondevoilee.pdf","Jérôme Fourquet et Hervé Le Bras, La religion dévoilée, Fondation Jean-Jaurès")+", 2014",
A("https://france3-regions.franceinfo.fr/bretagne/2014/04/23/la-bretagne-toujours-un-bastion-catholique-selon-une-etude-464651.html","France 3 Bretagne, les bastions catholiques")+", avril 2014",
A("https://www.parolesdecorse.fr/religion-foi-et-tradition-un-heritage-vivant-une-croyance-intime-sondage-exclusif-paroles-de-corse-opinion-of-corsica-c2c-corse/","Paroles de Corse, sondage sur la religion et la foi")+", novembre 2024",
A("https://www.journaldelacorse.corsica/articles/4830/leglise-et-la-catholicite-en-corse","Journal de la Corse, l’Église et la catholicité en Corse")+", octobre 2026",
A("https://shs.cairn.info/revue-ethnologie-francaise-2008-3-page-479?lang=fr","Ethnologie française, La Vierge, les lycéens, la Corse")+", 2008",
A("https://www.corse.catholique.fr/vie-chretienne-quotidien/agir-et-servir/les-confreries/","Église de Corse, annuaire des confréries")+", 2026",
A("https://www.ouest-france.fr/societe/religions/pape-francois/visite-du-pape-les-corses-des-croyants-pas-comme-les-autres-14d19b7e-b2ed-11ef-b82d-25c6d02b5baf","Ouest-France, les confréries et les franciscains")+", décembre 2024",
A("https://france3-regions.franceinfo.fr/corse/la-semaine-sainte-en-corse-entre-religion-tradition-et-partage-3140009.html","France 3 Corse, la Semaine sainte en Corse")+", avril 2025",
A("https://m3c.universita.corsica/lumi/entre-sacre-et-profane-les-religiosites-populaires-en-corse-face-aux-defis-de-la-laicite-contemporaine/","Angelina Antonetti, Université de Corse, Entre sacré et profane"),
A("https://actu.universita.corsica/plugins/actu/actu-front.php?id=11157&id_site=24","Université de Corse, thèse d’Angelina Antonetti sur les religiosités populaires")+", décembre 2025",
A("https://www.messagerdesaintantoine.com/content/retour-en-corse-franciscaine","Pierre Moracchini, Retour en Corse franciscaine, Le Messager de saint Antoine")+", mars 2025",
A("https://fr.wikipedia.org/wiki/Liste_des_couvents_de_Corse","Wikipédia, liste des couvents de Corse"),
A("https://www.isula.corsica/assemblea/docs/rapports/2024O1036-.pdf","Collectivité de Corse, l’acquisition du couvent d’Orezza")+", 2024",
A("https://www.vaticannews.va/fr/podcast/les-dossiers-de-la-redaction/2024/12/le-pape-a-la-decouverte-de-la-religiosite-populaire-corse.html","Vatican News, la religiosité populaire corse")+", décembre 2024",
A("https://www.museudiacorsica.corsica/wp-content/uploads/2021/03/9.-Journal-Colleges-Confreries.pdf","Musée de la Corse, les confréries de Corse"),
A("https://www.cnews.fr/videos/france/2026-12-06/corse-des-creches-installees-sur-les-ronds-points-au-nord-de-lile-1967131","CNews, les crèches sur les ronds-points")+", décembre 2026",
A("https://tribunechretienne.com/en-corse-les-creches-de-noel-apparaissent-jusque-dans-les-ronds-points-et-cela-ne-choque-personne/","Tribune chrétienne, la crèche de la mairie d’Ajaccio")+", novembre 2025",
A("https://france3-regions.franceinfo.fr/corse/haute-corse/bastia/video-municipales-2026-nicolas-battini-depose-une-creche-a-la-mairie-de-bastia-pierre-savelli-s-interpose-3269780.html","France 3 Corse, la crèche à la mairie de Bastia")+", décembre 2025",
A("https://france3-regions.franceinfo.fr/corse/corse-du-sud/porto-vecchio/destruction-de-la-vierge-de-porto-vecchio-les-deux-saisonniers-condamnes-a-18-mois-d-emprisonnement-3454197.html","France 3 Corse, la statue de Porto-Vecchio, le jugement")+", novembre 2026",
A("https://stampa-paese.com/actus-societe/article/portivechju-la-vierge-marie-retrouve-sa-place","Stampa Paese, le retour de la statue à Porto-Vecchio")+", novembre 2026",
A("https://marseille.cour-administrative-appel.fr/decisions-de-justice/dernieres-decisions/laicite-dans-l-espace-public-l-installation-en-2022-de-la-croix-de-quasquara-n-est-pas-conforme-a-la-loi","Cour administrative d’appel de Marseille, la croix de Quasquara")+", juin 2026",
A("https://www.ouest-france.fr/societe/religions/en-corse-les-habitants-dun-village-saccrochent-a-leur-croix-ee1a187c-ade0-11f0-b964-d83e5c3fb2f9","Ouest-France, la pétition de Quasquara")+", octobre 2025",
A("https://france3-regions.franceinfo.fr/corse/la-religion-catholique-perd-elle-du-terrain-en-corse-2748790.html","France 3 Corse, la religion catholique en Corse")+", 2023",
A("https://m3c.universita.corsica/lumi/religiosites-de-la-corsitude-du-riacquistu-a-nos-jours-la-corsite-a-lepreuve-des-religions/","Sébastien Quenot, Université de Corse, Religiosités de la corsitude")])}
</article>''').replace('Dossier mis à jour','Décryptage mis à jour').replace('Partager ce dossier','Partager ce décryptage')
import re as re_; RELI,n_r=re_.subn(r'mis à jour le.{1,40}?2026','publié le 24\u00a0décembre 2026',RELI); assert n_r==1
CSS_RELI='''
.cvt{margin:26px auto 14px}.cvt picture{display:block;position:absolute;inset:0;filter:brightness(.62) saturate(.6)}.cvt svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}.cvt path{stroke:#FFF3E6;stroke-width:1.9;stroke-linecap:round;fill:none}.cvt path.k{stroke:var(--k);stroke-width:3}.cvt text{fill:#fff;font-weight:700;font-size:15px;paint-order:stroke;stroke:#0A3439;stroke-width:4px;stroke-linejoin:round}.cvt text.k{fill:var(--k)}.pre{margin-top:30px}.pre .dl{margin:0}#re .orz img{display:block;width:100%;height:auto;border-radius:18px}
.dl ul{margin:0}.dl li{list-style:none;display:grid;grid-template-columns:1fr auto;gap:5px 12px;padding:7px 0;font-size:16px;line-height:1.25}.dl li b{font-weight:700}.dl li i{grid-column:1/-1;grid-row:2;height:9px;border-radius:3px;background:rgba(163,211,218,.14)}.dl em{display:block;height:100%;border-radius:3px;background:#5E9BA6}.dl li.on{font-weight:700}.dl li.on em{background:var(--k)}.dl li.on b{color:var(--k)}.dl li b{white-space:nowrap}.sv figure div.dl{margin:0}
#re .te{padding-top:0}#re .ouv{margin:0 -20px 30px}#re .ouv img{display:block;width:100%;height:auto;aspect-ratio:6/5;object-fit:cover;object-position:40% 20%}#re .ouv figcaption{padding:0 20px}#re .cx img{aspect-ratio:1/1;object-fit:cover;object-position:50% 35%}
@media(min-width:960px){#re .te{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,500px);grid-template-rows:auto 1fr;gap:0 72px;padding-top:52px}#re .te h1{grid-area:1/1}#re .te .chapo{grid-area:2/1}#re .ouv{grid-area:1/2/3/3;margin:0}#re .ouv img{border-radius:18px;aspect-ratio:1/1}#re .ouv figcaption{padding:0}#re .cx figure{max-width:620px}.dl li{grid-template-columns:230px 1fr 56px;align-items:center;padding:6px 0;font-size:17px}.dl li i{grid-column:2;grid-row:1;height:14px}.dl li b{text-align:right}#re .bl .dl li{grid-template-columns:230px 1fr 120px}.dq.t3{grid-template-columns:repeat(3,1fr);gap:0 40px}.dq.t3 h3{font-size:28px}}
.dq.t3 li:nth-child(1) img{object-position:46% 24%}.dq.t3 li:nth-child(2) img{object-position:50% 34%}
'''
