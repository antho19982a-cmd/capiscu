# ---------- « Où en est-on ? » : les dossiers suivis dans la durée
MAJ='23 décembre 2026'
def fr(t):   # espaces insécables, comme les décryptages
    return ''.join(x if x.startswith('<') else re.sub(r'(\d) (?=\d{3}(?!\d))','\\1\u00a0',re.sub(r' (?=[%?»€])|(?<=«) |(?<=\d) (?=(?:h|ans|an|mois|places|voix|millions|jours|chambres|janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre)\b)','\u00a0',x)) for x in re.split(r'(<[^>]+>)',t))
FRISE=lambda L:'<ol class="fz">'+''.join(f'<li{" class=av" if v else ""}><time>{d}</time><div><b>{t}</b>{f"<p>{p}</p>" if p else ""}</div></li>' for d,t,p,v in L)+'</ol>'
NQ={"Mossa Palatina et le Rassemblement national":"Nicolas Battini"}   # la personne à montrer quand la ligne porte un autre nom
def QUI(L,im=None):   # nom, rôle, position, et si besoin le vote (texte, couleur) ; im = une image ronde par ligne
    return f'<dl class="qd{" qi" if im else ""}">'+''.join('<div>'+(f'<dt>{im[n]}<div>{q[0]}<span>{q[1]}</span></div></dt>' if im else f'<dt>{q[0]}<span>{q[1]}</span></dt>')+'<dd>'+(f'<b class="{q[4]}">{q[3]}</b>' if len(q)>3 else '')+f'{q[2]}</dd></div>' for n,q in enumerate(L))+'</dl>'
_PO=json.load(open(R+'img/portraits/credits.json',encoding='utf-8'))   # portraits envoyés par Anthony, avec auteur et licence
def _sl(n): import unicodedata; return re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFD',n).encode('ascii','ignore').decode().lower()).strip('-')
def QUIP(L):   # comme QUI, avec le portrait (ou les initiales) de chacun et les crédits dessous
    N=[NQ.get(q[0],q[0]) for q in L]; im=[]; cr=[]
    for n in N:
        c=_PO.get(_sl(n)); m=re.split(r'[\s-]+',n)
        im.append(f'<img src="@img/portraits/{c["fichier"]}" width="288" height="288" loading="lazy" alt="{n}">' if c else f'<i aria-hidden="true">{m[0][0]}{m[-1][0]}</i>')
        if c: cr.append(A(c['page'].replace('&','&amp;'),n)+f' par {c["auteur"]}'+(f" ({A(c['licence_url'],c['licence']) if c['licence_url'] else c['licence']})" if c['licence'] else ''))
    return QUI(L,im)+(f'<p class="s cpo">Portraits recadrés. {", ".join(cr)}</p>' if cr else '')
def DATES(titre,L):   # la ou les prochaines dates en clair, les précédentes repliées
    av=[x for x in L if x[3]]; ap=[x for x in L if not x[3]]
    return f'<div class="tx bl pd"><div class="ba"><h2>{titre}</h2></div><div class="pdr">{FRISE(av)}<details class="da"><summary><span>Voir les {len(ap)} dates précédentes</span><span>Replier</span></summary>{FRISE(ap)}</details></div></div>'
def PARTS(t,L):   # une barre partagée, et ses parts en dessous
    return f'<div class="pa"><h3>{t}</h3><div class="bp" aria-hidden="true">'+''.join(f'<i class="{c}" style="flex:{v}"></i>' for _,_,v,c in L)+'</div><ul>'+''.join(f'<li><i class="{c}"></i><span>{n}</span><b>{m}</b></li>' for n,m,v,c in L)+'</ul></div>'
def PHO(nom,ws,h,alt,leg,cr,tailles='(min-width:960px) 64vw, 100vw'):   # photo : légende puis crédit
    ws_=', '.join(f'@img/{nom}-{w}.webp {w}w' for w in ws)
    return f'<figure><img src="@img/{nom}-{ws[0]}.webp" srcset="{ws_}" sizes="{tailles}" width="{ws[0]}" height="{h}" loading="lazy" alt="{alt}"><figcaption>{leg} <span>{cr}</span></figcaption></figure>'
_MAI='Photo Ville d’Ajaccio'; _ARC='Image Versini Architectes Associés et Atelier(s) Alfonso Femia, Ville d’Ajaccio'
ETAT=lambda t,c:f'<p class="eta {c}">{t}</p>'
FINP=lambda src:f'''<div class="tx fs"><button class="go" id="pt" type="button">Partager ce dossier</button>
<details class="so"><summary>Sources</summary><ul class="src">{"".join(f"<li>{x}</li>" for x in src)}</ul></details>
<p class="s">Dossier mis à jour le {MAJ}. Une erreur, une nouvelle ? Écris à <a href="https://www.instagram.com/capiscu.corsica/">Capiscu sur Instagram</a>, on corrige et on l’indique ici.</p></div>'''

# ===== place du Diamant
import datetime as _dt
def _mois(j): return (j.year-2024)*12+j.month-2+(j.day-1)/30.4    # mois écoulés depuis le début du chantier, en février 2024
_fin=_mois(_dt.date.today())+2.3     # la barre continue un peu après aujourd'hui, sans fin connue (recalculé dans la page par suivi.js)
FRI=f'''<figure class="frs" id="frs" style="--f:{23/_fin*100:.2f}%;--m:{25/_fin*100:.2f}%;--t:{(_fin-2.3)/_fin*100:.2f}%">
<div class="fup"><p class="a1"><b>Fin 2025</b><span>1re date annoncée</span></p><p class="a2"><b>Aujourd’hui</b><span>Toujours en travaux</span></p></div>
<div class="fba" aria-hidden="true"><i class="z1"></i><i class="z2"></i><i class="z3"></i></div>
<div class="fdo"><p class="a3"><b>Février 2024</b><span>Le chantier commence</span></p><p class="a4"><b>Début mars 2026</b><span>Dernière date annoncée</span></p></div>
<figcaption>Dates données par la mairie, relevées dans Corse Net Infos.</figcaption></figure>'''
DIAMANT=fr(f'''<article class="art vx sv" id="dg">
<div class="ph"><img src="@img/diamant-projet-1000.webp" srcset="@img/diamant-projet-1000.webp 1000w, @img/diamant-projet-2000.webp 2000w" sizes="100vw" alt="Vue aérienne du projet, une place couverte d’arbres et ouverte sur la mer" width="1000" height="553"><p class="phc">Image de synthèse du projet, architectes Versini et Femia</p></div>
<div class="tx te"><h1>La place du Diamant est en retard, et la mairie ne donne plus de date</h1>
<p class="chapo">Le parking a rouvert en juillet. La place, elle, est toujours en travaux, et la mairie est en conflit avec l’entreprise.</p></div>
<div class="tx jr"><b id="jr" data-d="2026-03-01">297</b><p>jours depuis la dernière échéance annoncée, début mars 2026</p></div>
<div class="tx bl fri"><div class="ba"><h2>La date de fin a reculé, puis elle a disparu</h2></div>
<div class="fte"><p>Au départ, tout devait être terminé fin 2025. L’échéance passe ensuite à février 2026, puis à début mars.</p>
<p>Cette date est passée, et nous n’avons trouvé aucune nouvelle échéance officielle.</p></div>
{FRI}</div>
<div class="tx pho duo">{PHO("diamant-chantier",(898,),1313,"Des pelles mécaniques et des ouvriers dans le trou du chantier, place du Diamant","Le chantier, le 27 juin 2024.",_MAI,"(min-width:960px) 24vw, 100vw")}{PHO("diamant-parking",(900,1800),674,"Le parking du Diamant rénové, avec ses murs et ses passages piétons verts","Le parking après les travaux, en juillet 2026.",_MAI,"(min-width:960px) 44vw, 100vw")}</div>
<div class="tx bl"><div class="ba"><h2>Le parking est ouvert, la place attend</h2>
<p>Le parking souterrain a été agrandi sous l’avenue de Paris et l’avenue Eugène-Macchini. Il passe de 635 à 840 places.</p>
<p>En surface, la mairie parle de la dernière phase des travaux. Elle a commencé le 5 octobre avec l’installation d’une grue.</p></div>
<figure class="pr"><ul>
<li><span>Un parking de 840 places</span><b class="ok">Ouvert</b><p>780 places étaient accessibles à la réouverture, le 18 juillet.</p></li>
<li><span>80 places pour recharger les voitures électriques</span><b>À venir</b><p>La mairie les annonçait « prochainement » en juillet.</p></li>
<li><span>Une place végétalisée à 60 %</span><b>En travaux</b><p>Une trentaine de pins parasols de 8 à 10 mètres sont prévus.</p></li>
<li><span>Un miroir d’eau</span><b>En travaux</b><p>Avec une fontaine et des jeux d’eau, d’après le projet de la mairie.</p></li></ul></figure></div>
<div class="tx pho">{PHO("diamant-miroir",(1000,2000),563,"Image du projet, des passants autour d’un miroir d’eau posé sur un sol en damier","Le miroir d’eau prévu sur la place, en image de synthèse.",_ARC,"100vw")}</div>
<div class="tx bl"><div class="ba"><h2>35 millions d’euros prévus, coût final inconnu</h2>
<p>La mairie a donné ce montant en octobre 2023, hors taxes, avant le début du chantier. Selon l’opposition, il n’a pas été mis à jour depuis. Le marché attribué en juin 2023 pesait 30,5 millions, dont plus de la moitié pour le parking.</p>
<p>Depuis le 1er août, se garer au Diamant coûte environ 20 % de plus. La mairie met en avant les nouveaux coûts d’exploitation.</p></div>
<figure class="eu">{PARTS("Ce que paient les 35 millions",[("Le parking","17,6 M€",17.62,"zp1"),("La place","12,9 M€",12.88,"zp2"),("Le reste, sans détail publié","4,5 M€",4.55,"zp5")])}{PARTS("D’où vient l’argent",[("L’État","9 M€",9.05,"zp3"),("L’Europe","2 M€",1.98,"zp4"),("La Ville et les autres collectivités","24 M€",24.02,"zp5")])}
<figcaption>Montants publiés par la Ville d’Ajaccio, hors taxes. Les 2 restes sont calculés par Capiscu. La Collectivité de Corse et l’agglomération participent, leur part n’est pas détaillée.</figcaption></figure></div>
<div class="tx hs"><h2>La mairie et l’entreprise sont en conflit</h2></div>
<div class="tx">{QUI([
("La mairie","Stéphane Sbraggia, maire, et Alexandre Farina, 1er adjoint","En juillet, le maire a parlé de retards, de malfaçons et de non-conformités. Il a estimé le préjudice de la Ville à plusieurs millions d’euros, et envisagé un accord ou un procès. Le 14 décembre, son premier adjoint a confirmé des désaccords sérieux sur le contrat. Il défend le plus grand projet d’Ajaccio depuis 50 ans, et rappelle qu’il figurait dans le programme de la majorité."),
("L’entreprise","GTM Sud, filiale de Vinci","D’après l’opposition, elle a écrit à la Ville le 15 juin pour réclamer le paiement de travaux supplémentaires. Elle y reproche aussi à la mairie des données fausses sur les structures existantes, et menace d’arrêter les travaux non payés. La mairie répond qu’un courrier de réclamation n’est pas une décision de justice. Capiscu n’a pas lu ce courrier."),
("L’opposition","Julia Tiberi, nationaliste, et d’autres conseillers municipaux","Le 14 décembre, elle a demandé la date de livraison, le coût total et la somme réclamée par l’entreprise. La réponse publiée par la mairie ne précise aucun de ces 3 points. En juillet, François Filoni, du RN, Luc Bernardini, nationaliste, et Jean-Paul Carrolaggi avaient contesté la hausse des tarifs du parking."),
],['<img src="@img/logo-ajaccio.webp" width="240" height="240" loading="lazy" alt="Logo de la Ville d’Ajaccio">','<img src="@img/logo-gtm-sud.webp" width="240" height="240" loading="lazy" alt="Logo de GTM Sud">','<img src="@img/julia-tiberi.webp" width="240" height="240" loading="lazy" alt="Julia Tiberi">'])}<p class="s" style="margin-top:16px">Portrait de Julia Tiberi, photo Assemblée de Corse.</p></div>
<div class="tx du"><div><h2>Les commerçants attendent</h2>
<p>La mairie a créé une commission pour indemniser les commerces touchés par le chantier. Elle rappelle que la loi ne l’y oblige pas.</p>
<p>Selon Julia Tiberi, le solde des indemnités de 2024 n’a été versé qu’en juin 2026. La commission ne s’est plus réunie depuis, et la prochaine réunion dépendrait de la livraison de la place.</p></div>
<div><h2>De l’eau dans le parking</h2>
<p>Des photos ont circulé cet automne. La mairie confirme que de l’eau est entrée par l’avenue de Paris.</p>
<p>Elle l’explique par une pluie d’une intensité exceptionnelle, alors que les évacuations n’étaient pas encore posées dans la rue. L’opposition demande si d’autres causes sont possibles.</p></div></div>
<div class="tx bl hi"><div class="ba"><h2>La place est refaite pour la 3e fois en 60 ans</h2>
<p>Son nom vient des anciens remparts d’Ajaccio, dont l’angle avait la forme d’un diamant. Quand Napoléon était jeune, c’était un terrain vague utilisé par l’armée.</p>
<p>Avec ses arbres, le projet actuel veut retrouver la part de végétation qu’elle avait au XIXe siècle.</p></div>
{FRISE([
("15 mai 1865","Le monument est inauguré","Napoléon et ses 4 frères regardent la mer. Les Ajacciens le surnomment « l’encrier ».",0),
("1969","La place est modernisée","Pour les 200 ans de la naissance de Napoléon. Le monument est tourné vers la ville.",0),
("Années 1980","La place est entièrement refaite","Sa dalle sera ensuite renforcée en 2017.",0),
("Depuis 2024","Le chantier actuel","1,7 hectare est réaménagé. Depuis avril 2026, le monument regarde de nouveau la mer.",1),
])}</div>
<div class="tx pho duo dup">{PHO("diamant-1890",(1000,1720),707,"La place du Diamant vers 1890, une grande esplanade bordée d’arbres, avec le monument à gauche au bord de la mer","La place vers 1890, avec le monument à gauche.","Photo Rijksmuseum, domaine public","(min-width:960px) 48vw, 100vw")}{PHO("diamant-2004",(1267,),950,"La place du Diamant en 2004, dallée de pierre, avec une fontaine et l’immeuble du Diamant","La place en 2004, avant le chantier actuel.","Photo Patricia Ripnel, Wikimedia Commons, CC BY-SA 3.0","(min-width:960px) 48vw, 100vw")}</div>
{DATES("La prochaine date à suivre",[
("Mai 2022","La mairie lance la procédure","",0),
("22 juin 2023","Le marché est attribué","Au groupement mené par GTM Sud et le cabinet Versini Architectes.",0),
("Février 2024","Le chantier commence","La fin est annoncée pour fin 2025.",0),
("1er août 2025","La mairie présente le chantier","La livraison est annoncée début mars 2026.",0),
("18 juillet 2026","Le parking rouvre","Après 27 mois de travaux, et un premier avis défavorable de la commission de sécurité fin juin.",0),
("23 juillet 2026","Le maire met en cause l’entreprise","Le même soir, le conseil municipal augmente les tarifs du parking.",0),
("5 octobre 2026","La dernière phase démarre","Une grue est installée sur la place.",0),
("14 décembre 2026","L’opposition interroge la mairie","Sur la date, le coût et la somme réclamée par l’entreprise.",0),
("31 décembre 2026","Fin prévue des restrictions de circulation","Sur le boulevard Pascal-Rossini.",1),
])}
{FINP([
A("https://ajaccio.corsica/conseil-municipal-alexandre-farina-repond-chantier-diamant/","Ville d’Ajaccio, la question de Julia Tiberi et la réponse d’Alexandre Farina")+", 15 décembre 2026",
A("https://ajaccio.corsica/parking-diamant-rouvre-samedi-18-juillet/","Ville d’Ajaccio, réouverture du parking et photo")+", 17 juillet 2026",
A("https://ajaccio.corsica/grands-projets/place-diamant/","Ville d’Ajaccio, le projet et ses montants"),
A("https://ajaccio.corsica/wp-content/uploads/2024/03/DP-presentation-jeudi-19-octobre-2023.pdf","Ville d’Ajaccio, dossier de presse, montants et images du projet")+", 19 octobre 2023",
A("https://ajaccio.corsica/chantier-diamant-operations-micro-minage-pour-mieux-agrandir-parking/","Ville d’Ajaccio, visite du chantier et photo")+", 11 juillet 2024",
A("https://www.corsenetinfos.corsica/Parking-du-Diamant-a-Ajaccio-la-hausse-des-tarifs-fait-grincer-des-dents-Stephane-Sbraggia-assume-et-regle-ses-comptes_a91854.html","Corse Net Infos, tarifs du parking et conflit avec GTM")+", 23 juillet 2026",
A("https://www.corsenetinfos.corsica/Place-Diamant-le-nouveau-coeur-d-Ajaccio-se-devoile_a85958.html","Corse Net Infos, visite du chantier")+", 1er août 2025",
A("https://www.corsenetinfos.corsica/Ajaccio-le-parking-du-Diamant-retrouve-60-de-sa-capacite-initiale_a85442.html","Corse Net Infos, livraison annoncée en février 2026")+", 2025",
A("https://www.corsenetinfos.corsica/A-Ajaccio-la-place-du-Diamant-a-commence-sa-mue_a76418.html","Corse Net Infos, début des travaux et fin annoncée pour 2025")+", février 2024",
A("https://www.ici.fr/infos/societe/ajaccio-le-chantier-de-la-place-du-diamant-entre-dans-sa-derniere-phase-1783795","Ici, le chantier entre dans sa dernière phase")+", 31 juillet 2025",
A("https://france3-regions.franceinfo.fr/corse/corse-du-sud/ajaccio/ajaccio-les-travaux-de-la-place-du-diamant-ont-commence-2917302.html","France 3 Corse, le projet et son financement")+", 2024",
A("https://www.isula.corsica/assemblea/Le-trombinoscope_a794.html","Assemblée de Corse, trombinoscope")+", portrait de Julia Tiberi",
A("https://ajaccio.corsica/journees-nationales-larchitecture-2024/","Ville d’Ajaccio, l’origine du nom")+", 2024",
A("https://ajaccio.corsica/depose-monument-a-memoire-napoleon-ier-quatre-freres-une-etape-cle-dans-lamenagement-future-place-diamant/","Ville d’Ajaccio, l’histoire du monument et les travaux de 1969 et des années 1980")+", 10 avril 2025",
A("https://ajaccio.corsica/reamenagement-place-diamant-200-places-parking-supplementaires/","Ville d’Ajaccio, la dalle renforcée en 2017"),
A("https://ajaccio.corsica/monument-napoleon-1er-quatre-freres-retour-place-diamant/","Ville d’Ajaccio, le retour du monument face à la mer")+", 2 avril 2026",
A("https://pop.culture.gouv.fr/notice/merimee/IA2A001903","Ministère de la Culture, la notice du monument"),
A("http://versini-aa.fr/projets/place-du-diamant-ajaccio/","Versini Architectes, le projet et la végétation du XIXe siècle"),
"Photos, Wikimedia Commons. "+A("https://commons.wikimedia.org/w/index.php?curid=85548499","La place entre 1886 et 1896, Rijksmuseum, sans doute par Henry Pauw van Wieldrecht")+", domaine public, recadrée. "+A("https://commons.wikimedia.org/wiki/File:Diamant_place.jpg","La place en 2004, Patricia Ripnel")+", sous licence "+A("https://creativecommons.org/licenses/by-sa/3.0/deed.fr","CC BY-SA 3.0")])}
</article>''')

# ===== autonomie
VOTES={'an':[['Rassemblement national',0,120,0],['Renaissance',66,5,11],['La France insoumise',60,2,0],['Socialistes',41,5,19],['Les Républicains',1,34,10],['Écologistes',27,5,4],['MoDem',25,0,11],['Horizons',22,0,6],['Liot',21,2,0],['UDR',0,17,0],['Communistes et outre-mer',6,6,2],['Sans groupe',2,6,1]],
 'se':[['Les Républicains',122,1,0],['Union centriste',0,58,0],['Socialistes',0,62,0],['Communistes',0,2,16],['Radicaux',3,13,1],['Renaissance',0,14,2],['Indépendants',9,0,6],['Rassemblement national',0,15,0],['Écologistes',0,15,0],['Sans groupe',0,1,0]]}
for _k,_t in (('an',(271,202,64)),('se',(134,181,25))): assert tuple(sum(g[i] for g in VOTES[_k]) for i in (1,2,3))==_t,_k
def _vote(k):
    L=sorted(VOTES[k],key=lambda g:(g[0]=='Sans groupe',-sum(g[1:]))); r=''
    for n,p,c,a in L:
        s=p+c+a; m=max((p,'pour'),(c,'contre'),(a,'abstentions' if a>1 else 'abstention')); eg=sorted((p,c,a))[-2]==m[0]
        r+=f'<li><span>{n}</span><div class="vb" role="img" aria-label="{p} pour, {c} contre, {a} abstentions">'+''.join(f'<i class="{q}" style="flex:{v}"></i>' for q,v in (('p',p),('c',c),('a',a)) if v)+f'</div><b>{"partagés" if eg else f"{m[0]} {m[1]}"}</b></li>'
    return r
VOTE=f'''<figure class="vo" id="vo" data-ong><div class="ch2" role="group" aria-label="Choisir le vote"><button type="button" data-v="se" aria-pressed="true">Sénat</button><button type="button" data-v="an" aria-pressed="false">Assemblée nationale</button></div>
<p class="lg3" aria-hidden="true"><span class="p">Pour</span><span class="c">Contre</span><span class="a">Abstention</span></p>
<div data-p="se"><p class="vt"><b>181 contre</b>, 134 pour, 25 abstentions</p><ul>{_vote("se")}</ul></div>
<div data-p="an"><p class="vt"><b>271 pour</b>, 202 contre, 64 abstentions</p><ul>{_vote("an")}</ul></div>
<figcaption>Sénat, scrutin du 26 octobre 2026, sur le texte modifié. Assemblée nationale, scrutin du 23 juin 2026. Le chiffre indique le vote le plus nombreux de chaque groupe. Rassemblement national au Sénat, groupe Union nationale pour les territoires.</figcaption></figure>'''
_il=json.load(open(R+'src/iles.json'))
ILES=f'''<figure class="ils"><div class="ilc"><svg viewBox="0 0 {_il['W']} {_il['H']}" role="img" aria-label="Carte de la Méditerranée occidentale. La Sicile, la Sardaigne et les Baléares en vert, la Corse en rouge."><path class="t" d="{_il['land']}"/><path class="v" d="{_il['si']}{_il['sa']}{_il['ba']}"/><path class="k" d="{_il['co']}"/></svg>
<p style="right:50.5%;top:15%" class="ld lco"><b>Corse</b>pas de lois propres</p><p style="right:52%;top:35%" class="ld"><b>Sardaigne</b>statut de 1948</p><p style="left:22%;top:69%" class="lm"><b>Baléares</b>statut de 1983</p><p style="right:28%;top:73%" class="ld"><b>Sicile</b>statut de 1946</p></div>
<figcaption>En vert, les îles dont le parlement vote des lois. D’après une étude du Sénat, juillet 2024.</figcaption></figure>'''
def _et(n,c,pos,alt,b,s): return f'<li class="{c}"><div class="eim"><img src="@img/etape-{n}.webp" width="800" height="533" loading="lazy" alt="{alt}" style="object-position:{pos} 50%"></div><div><b>{b}</b><span>{s}</span></div></li>'
ETAPES='<figure class="etp"><ol>'+''.join(_et(*x) for x in (
('beauvau','ok','50%','La grille du ministère de l’Intérieur, place Beauvau, à Paris','Un accord entre l’État et les élus corses','Trouvé à Beauvau en mars 2024'),
('an','ok','60%','L’hémicycle de l’Assemblée nationale','Un vote de l’Assemblée nationale','Adopté le 23 juin 2026'),
('senat','no','50%','L’hémicycle du Sénat','Un vote du Sénat','Rejeté le 26 octobre 2026'),
('vote','','50%','Les boutons de vote pour, contre et abstention','Le même texte voté par les 2 chambres','Assemblée nationale visée le 11 janvier 2027'),
('congres','','50%','La salle du Congrès, au château de Versailles','Le Congrès à Versailles','Il faut 3 votes sur 5'),
('urne','','50%','Une urne remplie de bulletins','Une loi organique et un vote des électeurs de Corse','Pour fixer les détails du statut')))+'''</ol><figcaption>Photos Chabe01, PanierAvide, Soleil1409, Baidax et Tiraden, CC BY-SA 4.0, et Jamain, CC BY 4.0, recadrées.</figcaption></figure>'''
AUTO=fr(f'''<article class="art vx sv" id="au">
<div class="ph"><picture><source media="(min-width:700px)" srcset="@img/corte-pano-1600.webp 1600w, @img/corte-pano-2600.webp 2600w" sizes="100vw" width="2600" height="847"><img src="@img/corte-tel-1200.webp" alt="La citadelle de Corte sur son rocher, avec les montagnes derrière" width="1200" height="805"></picture></div>
<div class="tx te"><h1>L’autonomie a été rejetée au Sénat, un nouveau vote est visé en janvier</h1>
<p class="chapo">L’Assemblée nationale a dit oui en juin, le Sénat a dit non en octobre. Il reste peu de temps avant l’élection présidentielle.</p></div>
<div class="tx che"><div class="cht"><h2>Le chemin qu’il reste à faire</h2>
<p>Changer la Constitution demande plus qu’une loi ordinaire. Les 2 chambres doivent d’abord voter le même texte, au mot près.</p>
<p>Le 8 décembre, Emmanuel Macron a reçu des élus corses. Selon lui, un Congrès pourrait se tenir avant la fin février si les conditions sont réunies.</p>
<p>Le gouvernement veut maintenant réécrire le texte pour janvier.</p></div>
{ETAPES}</div>
<div class="tx bl"><div class="ba"><h2>Au Sénat, la droite a voté pour et la gauche contre</h2>
<p>C’est l’inverse de ce qu’on pourrait croire. L’explication est dans le texte.</p>
<p>Avant le vote final, le Sénat l’avait beaucoup modifié. Il avait retiré le mot « communauté » et réduit les pouvoirs donnés à la Corse.</p>
<p>Presque tous les sénateurs LR ont soutenu cette version. Les socialistes, les écologistes, les centristes et le Rassemblement national ont voté contre.</p>
<p>Le texte est donc tombé sous les voix de 2 camps opposés, ceux qui refusent la réforme et ceux qui trouvaient la version du Sénat dénaturée.</p></div>
{VOTE}</div>
<div class="tx pho">{PHO("cdc-ajaccio",(1000,2000),538,"Un grand bâtiment ocre derrière des palmiers, avec les drapeaux européen, corse et français","L’hôtel de la Collectivité de Corse, à Ajaccio. C’est elle qui recevrait les nouveaux pouvoirs.","Photo Mussklprozz, CC BY-SA 4.0, recadrée")}</div>
<div class="tx du"><div><h2>Ce que prévoit le texte</h2>
<ul class="li"><li>La Corse aurait un statut d’autonomie dans la Constitution, au sein de la République.</li><li>La Collectivité pourrait adapter des lois, et fixer ses propres règles dans ses domaines.</li><li>Le Conseil d’État et le Conseil constitutionnel contrôleraient ces règles.</li><li>Les électeurs de Corse seraient obligatoirement consultés.</li></ul>
<p class="s">Version adoptée par l’Assemblée nationale le 23 juin 2026.</p></div>
<div><h2>Ce qu’il ne prévoit pas</h2>
<ul class="li"><li>La Corse ne pourrait pas toucher à la nationalité, à la justice, à l’ordre public, à la défense, à la monnaie ou au droit de vote.</li><li>Le texte ne crée ni statut de résident, ni coofficialité de la langue corse, et ne reconnaît pas de peuple corse. Il parle de « communauté insulaire ».</li></ul>
<p>Ces 3 demandes viennent des nationalistes. Le ministre Gérald Darmanin a rappelé en octobre qu’elles ne sont pas dans le texte.</p></div></div>
<div class="tx bl"><div class="ba"><h2>Les sujets qui pourraient changer en Corse</h2>
<p>Le texte ne donne pas de liste précise. Une loi organique la fixerait plus tard.</p>
<p>En juin, un rapport de l’Assemblée nationale a cité plusieurs pistes. Aucune n’est décidée.</p></div>
<figure class="pr"><ul>
<li><span>Le logement</span><p>Près de 40 % des logements sont des résidences secondaires. Le rapport veut un débat sur un « statut de la résidence », pour encadrer l’accès à la propriété. Il écarte le statut de résident.</p></li>
<li><span>L’urbanisme</span><p>De nombreux élus locaux jugent les lois Montagne et Littoral mal adaptées à la Corse.</p></li>
<li><span>La langue corse</span><p>Un statut de la langue protégerait mieux l’enseignement en immersion, aujourd’hui fragile sur le plan juridique.</p></li>
<li><span>Les déchets</span><p>Les règles des marchés publics seraient revues, car trop peu d’entreprises répondent aux appels d’offres.</p></li>
<li><span>Les impôts</span><p>Les élus corses demandent une autonomie fiscale. Le texte n’en parle pas.</p></li></ul></figure></div>
<div class="tx bl"><div class="ba"><h2>La Corse demande déjà à adapter des lois, l’État suit rarement</h2>
<p>Depuis 1991, la Corse peut proposer de modifier des lois et des règlements. L’État n’est pas obligé d’accepter.</p>
<p>Le Sénat donne 2 raisons à ce faible résultat. Les gouvernements ont tardé à traiter les demandes, et certaines ne respectaient pas les conditions prévues par la loi.</p></div>
<figure class="dmd"><p class="dmn"><b>13</b> demandes sur 73 ont fait changer une règle</p><div class="bp" aria-hidden="true"><i style="flex:13;background:#7FE0C3"></i><i style="flex:60;background:#4d7d84"></i></div>
<figcaption>Décompte du Sénat, octobre 2026. En juin, l’Assemblée nationale en comptait 4 sur 57.</figcaption></figure></div>
<div class="tx bl"><div class="ba"><h2>Les îles voisines votent déjà leurs propres lois</h2>
<p>La Sicile, la Sardaigne et les Baléares ont chacune un parlement. Ces parlements votent des lois sur l’urbanisme, les transports ou le tourisme.</p>
<p>La Crète est dans la même situation que la Corse. C’est une région grecque ordinaire, sans ce pouvoir.</p>
<p>Le projet corse fonctionnerait autrement. La Corse fixerait ses règles sur autorisation, dans un cadre écrit par le Parlement français.</p></div>
{ILES}</div>
<div class="tx bl dra"><div class="ba"><h2>Les 3 points qui bloquent</h2>
<h3>Un mot</h3><p>Les nationalistes tiennent à la « communauté », qui reconnaît une histoire, une langue et une culture. Le Conseil d’État et la droite du Sénat y voient un risque pour l’égalité entre les citoyens.</p>
<h3>Un pouvoir</h3><p>Le texte permet à la Corse de fixer elle-même certaines règles. LR veut que le Parlement garde la main. Les nationalistes, eux, en font une condition.</p>
<h3>Le temps</h3><p>L’élection présidentielle a lieu au printemps 2027. Après, plus rien ne garantit que le prochain président reprendra ce projet.</p></div>
<div class="pho">{PHO("bandera",(890,),870,"Un drapeau corse brandi au-dessus de la foule","Un drapeau corse dans la foule, le 15 décembre 2024.","Photo Azedda2A, domaine public, recadrée","(min-width:960px) 640px, 100vw")}</div></div>
<div class="tx hs"><h2>Qui veut quoi</h2><p>En juin, les députés ont voté le texte de l’Assemblée nationale. En octobre, les sénateurs ont voté une version modifiée.</p></div>
<div class="tx qv" data-ong><div class="ch2" role="group" aria-label="Choisir un camp"><button type="button" data-v="na" aria-pressed="true">Nationalistes</button><button type="button" data-v="dr" aria-pressed="false">Droite et RN</button><button type="button" data-v="pa" aria-pressed="false">À Paris</button></div>
<div data-p="na">{QUIP([
("Gilles Simeoni","Femu a Corsica, conseiller exécutif chargé de l’autonomie","Il estime que les nationalistes n’ont plus rien à céder, et continue de discuter avec l’État."),
("Jean-Christophe Angelini","PNC","Il juge l’accord encore possible, mais extrêmement difficile à obtenir."),
("Paul-Félix Benedetti","Core in Fronte","Pour son parti indépendantiste, le processus est terminé. Il n’est pas allé à la réunion du 7 décembre."),
("Michel Castellani","autonomiste, député de Haute-Corse","","A voté pour en juin","ok"),
("Paul-André Colombani","autonomiste, député de Corse-du-Sud","","A voté pour en juin","ok"),
("Paul Toussaint Parigi","sénateur de Haute-Corse","Il rejetait la version modifiée, et a quitté la séance avant le vote.","Compté contre en octobre","no"),
])}</div>
<div data-p="dr">{QUIP([
("Laurent Marcangeli","Horizons, député de Corse-du-Sud","Il défend le texte.","A voté pour en juin","ok"),
("François-Xavier Ceccoli","LR, député de Haute-Corse","Il demandait que le Parlement contrôle les adaptations de lois décidées en Corse.","S’est abstenu en juin","ab"),
("Jean-Jacques Panunzi","LR, sénateur de Corse-du-Sud","Il soutient la version du texte modifiée par le Sénat.","A voté pour en octobre","ok"),
("Jean-Martin Mondoloni","droite, Un Soffiu Novu","Il est contre un pouvoir législatif. Il regrette en revanche que le Sénat ait retiré le mot « communauté »."),
("Mossa Palatina et le Rassemblement national","Nicolas Battini","Le 17 décembre, Mossa Palatina a présenté un projet préparé avec le RN. Il prévoit des lois adaptées, sans pouvoir législatif, et une priorité pour les Français domiciliés en Corse depuis au moins 10 ans.","Le RN a voté contre","no"),
])}</div>
<div data-p="pa">{QUIP([
("Emmanuel Macron","président de la République","Il dit vouloir tenir ses engagements, et n’exclut pas un Congrès avant la fin février. Selon la présidente de l’Assemblée nationale, il réfléchit à y joindre 2 autres réformes, sur le budget de l’État et sur les procureurs."),
("Françoise Gatel","ministre de la Décentralisation","Début décembre, elle a demandé des propositions à tous les groupes pour réécrire le texte d’ici janvier."),
("Gérard Larcher","LR, président du Sénat","Le 16 décembre, il a jugé un accord possible, à condition de ne reconnaître qu’un seul peuple et un seul Parlement."),
])}</div></div>
{DATES("Les prochaines dates à suivre",[
("Mars 2022","L’État ouvre des discussions","Elles suivent l’agression mortelle d’Yvan Colonna en prison et les violences qui éclatent en Corse. C’est le processus de Beauvau.",0),
("Septembre 2023","Emmanuel Macron propose une autonomie","Devant l’Assemblée de Corse, à Ajaccio.",0),
("27 mars 2024","L’Assemblée de Corse adopte le projet","À une large majorité.",0),
("17 juillet 2025","Le Conseil d’État donne son avis","Il ne s’oppose pas au principe de l’autonomie, mais demande de retirer le mot « communauté ».",0),
("30 juillet 2025","Le gouvernement dépose le texte au Sénat","",0),
("27 avril 2026","Le texte change de chambre","Le gouvernement le retire du Sénat et le dépose à l’Assemblée nationale.",0),
("23 juin 2026","L’Assemblée nationale vote pour","271 voix contre 202.",0),
("26 octobre 2026","Le Sénat vote contre","181 voix contre 134. Les autonomistes annoncent leur retrait du processus.",0),
("5 novembre 2026","L’Assemblée de Corse demande un accord politique","47 voix contre 15. La droite a voté contre.",0),
("8 décembre 2026","Emmanuel Macron reçoit des élus corses","Une partie de la droite corse n’y est pas allée.",0),
("11 janvier 2027","Vote visé à l’Assemblée nationale","",1),
("Avant fin février 2027","Congrès possible à Versailles","Si les 2 chambres ont voté le même texte.",1),
])}
{FINP([
A("https://www.senat.fr/leg/pjl25-782.html","Sénat, le texte adopté par l’Assemblée nationale")+", 24 juin 2026",
A("https://www.assemblee-nationale.fr/dyn/17/scrutins/7454","Assemblée nationale, scrutin n° 7454")+", 23 juin 2026",
A("https://www.senat.fr/scrutin-public/2026/scr2026-34.html","Sénat, scrutin n° 34")+", 26 octobre 2026",
A("https://www.senat.fr/rap/l26-085/l26-085.html","Sénat, rapport de Muriel Jourda, avec l’avis du Conseil d’État")+", 21 octobre 2026",
A("https://www.senat.fr/lessentiel/pjl24-869.pdf","Sénat, résumé du rapport et de l’avis du Conseil d’État"),
A("https://www.maire-info.com/corse/l%27%C3%A9tat-et-les-elus-corses-aboutissent-%C3%A0-un-accord-pouvant-conduire-%C3%A0-l%27autonomie-de-la-corse-article-28403","Maire-info, l’accord de Beauvau")+", 12 mars 2024",
A("https://datan.fr/votes/legislature-17/vote_7417","Datan, amendement de François-Xavier Ceccoli")+", 17 juin 2026",
A("https://www.senat.fr/dossier-legislatif/pjl24-869.html","Sénat, toutes les étapes du texte"),
A("https://www.assemblee-nationale.fr/dyn/opendata/RAPPANR5L17B2865.html","Assemblée nationale, rapport de Florent Boudié, les sujets et les demandes passées")+", 3 juin 2026",
A("https://www.senat.fr/lc/lc342/lc342.pdf","Sénat, étude sur l’autonomie des îles de Méditerranée")+", juillet 2024",
A("https://www.ici.fr/corse/autonomie-la-reunion-de-paris-ne-debloque-pas-le-processus-6235680","Ici, la réunion avec Françoise Gatel")+", décembre 2026",
A("https://www.ici.fr/corse/l-autonomie-de-la-corse-au-coeur-d-un-pack-constitutionnel-le-nouveau-souhait-d-emmanuel-macron-5703875","Ici, le projet de Congrès sur 3 réformes")+", 13 décembre 2026",
A("https://www.maire-info.com/corse/le-projet-de-loi-sur-lavenir-de-la-corse-torpilla-au-sa-nat-les-autonomistes-a-quittent-le-processus-a-art26-31223","Maire-info, le vote du Sénat")+", 27 octobre 2026",
A("https://www.corsenetinfos.corsica/Autonomie-L-assemblee-de-Corse-adopte-a-une-large-majorite-une-resolution-solennelle-de-sortie-de-crise_a93526.html","Corse Net Infos, la session de l’Assemblée de Corse")+", 5 novembre 2026",
A("https://france3-regions.franceinfo.fr/corse/corse-du-sud/autonomie-de-la-corse-le-president-de-la-republique-a-dit-que-sa-volonte-etait-de-respecter-ses-engagements-assure-gilles-simeoni-apres-une-reunion-a-l-elysee-3463514.html","France 3 Corse, la réunion à l’Élysée")+", 9 décembre 2026",
A("https://www.corsenetinfos.corsica/Autonomie-oui-mais-ce-sera-extremement-difficile-pour-le-PNC_a94158.html","Corse Net Infos, la position du PNC")+", 12 décembre 2026",
A("https://www.corsenetinfos.corsica/Constitution-Larcher-voit-un-chemin-sur-la-Corse-moins-sur-la-regle-d-or_a94231.html","AFP et Corse Net Infos, la position de Gérard Larcher")+", 16 décembre 2026",
A("https://www.corsenetinfos.corsica/Mossa-Palatina-veut-inscrire-la-priorite-regionale-au-coeur-du-projet-d-autonomie-de-la-Corse_a94260.html","Corse Net Infos, le projet de Mossa Palatina")+", 17 décembre 2026",
"Photos, Wikimedia Commons. "+A("https://commons.wikimedia.org/wiki/File:Citadelle_of_corte_landscape.jpg","Corte, Dega180")+" et "+A("https://commons.wikimedia.org/wiki/File:Testa_Mora.jpg","le drapeau, Azedda2A")+", domaine public. "+A("https://commons.wikimedia.org/wiki/File:Assembl%C3%A9e_nationale_bo%C3%AEtier_vote.jpg","Boîtier de vote, Baidax")+", "+A("https://commons.wikimedia.org/wiki/File:Portail_H%C3%B4tel_Beauvau_-_Paris_VIII_(FR75)_-_2022-05-27_-_3.jpg","Beauvau, Chabe01")+", "+A("https://commons.wikimedia.org/wiki/File:Assembl%C3%A9e_nationale_(visite_septembre_2024)_41.jpg","Assemblée nationale, PanierAvide")+", "+A("https://commons.wikimedia.org/wiki/File:S%C3%A9nat,_h%C3%A9micycle.jpg","Sénat, Soleil1409")+", "+A("https://commons.wikimedia.org/wiki/File:AjaccioGrandH%C3%B4telOriental_2018-04.jpg","Ajaccio, Mussklprozz")+" et "+A("https://commons.wikimedia.org/wiki/File:Salle_du_Congr%C3%A8s_du_ch%C3%A2teau_de_Versailles,_tribunes_du_public_01.jpg","Versailles, Tiraden")+", sous licence "+A("https://creativecommons.org/licenses/by-sa/4.0/deed.fr","CC BY-SA 4.0")+". "+A("https://commons.wikimedia.org/wiki/File:Urne_%C3%A9lectorale_J3.jpg","Urne, Jamain")+", sous licence "+A("https://creativecommons.org/licenses/by/4.0/deed.fr","CC BY 4.0")+". Toutes sont recadrées"])}
</article>''')

# ===== page de la rubrique et bloc d’accueil
def _dos(n): return f'''<li><a href="@dia"><img src="@img/diamant-projet-1000.webp" alt="" width="1000" height="553" loading="lazy">{ETAT("En retard","k")}<{n}>La place du Diamant est en retard, et la mairie ne donne plus de date</{n}><p>Le parking a rouvert en juillet, la place attend toujours.</p></a></li>
<li><a href="@aut"><img src="@img/bandera-890.webp" alt="" width="890" height="870" loading="lazy">{ETAT("En suspens","j")}<{n}>L’autonomie a été rejetée au Sénat, un nouveau vote est visé en janvier</{n}><p>Le chemin qu’il reste à faire, les votes et la position de chacun.</p></a></li>'''
SUIVI=fr(f'''<section class="pg sui"><div class="w"><h1>Où en est-on ?</h1>
<p class="ac">Les grands dossiers corses, suivis dans la durée. Ce qui a été promis, ce qui a été fait, et la prochaine date.</p>
<ul class="dq ds">{_dos("h2")}</ul>
<p class="s">Dossiers mis à jour le {MAJ}. Place du Diamant, image du projet, Versini Architectes Associés et Atelier(s) Alfonso Femia, Ville d’Ajaccio. Drapeau corse, photo Azedda2A, Wikimedia Commons.</p></div></section>''')
BLOC_SUIVI=fr(f'''<section id="suivi"><div class="w"><h2>Où en est-on ?</h2>
<ul class="dq ds">{_dos("h3")}</ul>
<p class="s">Place du Diamant, image du projet, Versini Architectes Associés et Atelier(s) Alfonso Femia, Ville d’Ajaccio. Drapeau corse, photo Azedda2A, Wikimedia Commons.</p></div></section>
''')
CSS_SUIVI='''
/* ---- « Où en est-on ? » */
@media(max-width:560px){nav[aria-label="Rubriques"]{gap:8px}nav[aria-label="Rubriques"] a{font-size:clamp(12.5px,3.62vw,15px)}}
.sv .ph{position:relative}.art .phc{position:absolute;left:0;right:0;bottom:0;margin:0;padding:44px 20px 10px;font-size:13px;line-height:1.3;color:#fff;background:linear-gradient(rgba(10,52,57,0),rgba(10,52,57,.86));text-align:right}.sv#dg .ph img{object-position:50% 60%}.sv#au .ph img{object-position:42% 22%}.ph picture{display:block}
.eta{font-weight:800;font-size:17px;letter-spacing:-.01em;margin-top:18px!important}.eta.k{color:var(--k)}.eta.j{color:var(--j)}
.ds .eta+h3,.ds .eta+h2{margin-top:4px}.ds h2{font-size:clamp(25px,6.6vw,34px);line-height:1.1;text-wrap:balance}.dq.ds li img{object-position:50% 60%}.dq.ds li+li img{object-position:50% 46%}
#suivi{background:var(--p2)}
.sui .ac{font-size:clamp(19px,4.8vw,24px);line-height:1.4;color:var(--b);margin-top:14px;max-width:30em;text-wrap:balance}
.jr{padding-top:52px!important}.jr b{display:block;font-size:clamp(104px,34vw,260px);line-height:.86;font-weight:800;letter-spacing:-.065em;color:var(--k);font-variant-numeric:tabular-nums}.jr p{font-size:clamp(21px,5.6vw,34px);line-height:1.2;font-weight:700;letter-spacing:-.02em;margin-top:16px;max-width:20em;text-wrap:balance}
.fri>figure{margin:40px 0 0}.fup,.fdo{position:relative;display:grid}.frs p{margin:0!important;grid-area:1/1;line-height:1.25;color:var(--b);font-size:15px;box-sizing:border-box}.frs b{display:block;font-size:18px;letter-spacing:-.02em;color:#fff;line-height:1.2;margin-bottom:2px}.frs span{display:block}
.fup p{text-align:right;align-self:end;padding:0 10px 14px 0;border-right:2px solid var(--b)}.fdo p{align-self:start;padding:14px 0 0 10px;border-left:2px solid var(--b)}.frs .a1{justify-self:start;width:var(--f)}.frs .a2{justify-self:end;width:calc(var(--t) - var(--f) - 6px);margin-right:calc(100% - var(--t))!important;border-color:var(--k)}.frs .a2 b{color:var(--k)}.frs .a3{justify-self:start;width:calc(var(--m) - 14px)}.frs .a4{justify-self:end;width:calc(100% - var(--m))}
.fba{position:relative;height:26px}.fba i{position:absolute;top:0;bottom:0}.fba .z1{left:0;width:var(--m);background:#5E9BA6;border-radius:4px 0 0 4px}.fba .z2{left:var(--m);width:calc(var(--t) - var(--m));background:var(--k)}.fba .z3{left:var(--t);right:0;background:linear-gradient(90deg,rgba(255,107,90,.75),rgba(255,107,90,0))}.frs figcaption,.vo figcaption{margin-top:22px}
.qi dt{display:grid;grid-template-columns:64px 1fr;gap:16px;align-items:center}.qi dt img,.qi dt>i{display:grid;place-items:center;width:100%;height:auto;aspect-ratio:1;border-radius:50%;background:#fff}.qi dt>i{background:var(--p2);box-shadow:inset 0 0 0 2px rgba(163,211,218,.5);font-style:normal;font-size:24px;letter-spacing:-.02em;color:var(--b)}.qi dd{margin-top:14px}.qv .qi dt img{object-fit:cover;object-position:50% 12%}.qv .cpo{margin-top:16px}.cpo a{color:inherit}
.pr ul{margin:0}.pr li{list-style:none;display:grid;grid-template-columns:1fr auto;gap:2px 18px;align-items:baseline;padding:15px 0;border-top:1px solid rgba(163,211,218,.28)}.pr li:last-child{border-bottom:1px solid rgba(163,211,218,.28)}.pr span{font-size:20px;font-weight:700;letter-spacing:-.015em;line-height:1.25}.pr b{font-weight:800;color:var(--k);white-space:nowrap}.pr b.ok{color:#7FE0C3}.pr b.ab{color:var(--j)}.art .pr p{grid-column:1/-1;margin:0;font-size:16px;line-height:1.4;color:var(--b)}
.qd{margin:26px 0 0}.qd>div{padding:20px 0;border-top:1px solid rgba(163,211,218,.28)}.qd>div:last-child{border-bottom:1px solid rgba(163,211,218,.28)}.qd dt{font-size:22px;font-weight:800;letter-spacing:-.025em;line-height:1.2}.qd dt span{display:block;font-size:16px;font-weight:500;letter-spacing:0;color:var(--e);margin-top:3px;line-height:1.35}.qd dd{margin:8px 0 0}
.qd dd b{display:block;font-weight:800;margin-bottom:3px}.qd b.ok{color:#7FE0C3}.qd b.ab{color:var(--j)}.qd b.no{color:var(--k)}
.pa+.pa{margin-top:36px}.art .pa h3{margin:0 0 12px!important;font-size:19px;letter-spacing:-.02em}.bp{display:flex;gap:3px;height:30px}.bp i{border-radius:4px}.pa .zp1{background:var(--k)}.pa .zp2{background:var(--e)}.pa .zp3{background:var(--j)}.pa .zp4{background:#7FE0C3}.pa .zp5{background:#4d7d84}
.pa ul{margin:8px 0 0}.pa li{list-style:none;display:grid;grid-template-columns:14px 1fr auto;gap:12px;align-items:center;padding:9px 0;line-height:1.3;border-bottom:1px solid rgba(163,211,218,.2)}.pa li:last-child{border-bottom:0}.pa li i{width:14px;height:14px;border-radius:4px}.pa li b{font-weight:800;white-space:nowrap}
.da summary{list-style:none;cursor:pointer;display:inline-block;padding:16px 0 12px;font-weight:700;text-decoration:underline var(--k) 2px;text-underline-offset:6px}.da summary::-webkit-details-marker{display:none}.da[open] summary span:first-child,.da:not([open]) summary span+span{display:none}.da .fz{margin-top:6px}
.fz{list-style:none;margin:26px 0 0;padding:0}.fz li{list-style:none;padding:15px 0;border-top:1px solid rgba(163,211,218,.28)}.fz li:last-child{border-bottom:1px solid rgba(163,211,218,.28)}.fz time{display:block;font-size:16px;font-weight:600;color:var(--e);line-height:1.5}.fz .av time{color:var(--k)}.fz b{display:block;font-size:20px;letter-spacing:-.02em;line-height:1.25}.art .fz p{margin:3px 0 0;font-size:17px;line-height:1.45;color:var(--b)}
.ep ol{list-style:none;margin:0;padding:0;counter-reset:e}.ep li{list-style:none;counter-increment:e;display:grid;grid-template-columns:46px 1fr;gap:1px 14px;padding-bottom:22px;align-items:start}.ep li::before{content:counter(e);grid-row:1/3;width:46px;height:46px;border-radius:50%;display:grid;place-items:center;font-weight:800;font-size:20px;box-shadow:inset 0 0 0 2px rgba(163,211,218,.5);color:var(--e)}.ep .ok::before{content:"✓";background:#7FE0C3;color:var(--p);box-shadow:none}.ep .no::before{content:"✕";background:var(--k);color:var(--p);box-shadow:none}.ep b{font-size:20px;line-height:1.22;letter-spacing:-.02em;padding-top:1px}.ep span{font-size:16px;color:var(--b);line-height:1.35}
.vo ul{margin:0}.vo li{list-style:none;display:grid;grid-template-columns:1fr auto;gap:5px 12px;margin-bottom:14px;font-size:17px;line-height:1.25}.vo li b{font-weight:700;white-space:nowrap}.vb{grid-column:1/-1;grid-row:2;display:flex;gap:2px;height:14px}.vb i{border-radius:3px;min-width:3px}.vo .p i,.vb .p{background:#7FE0C3}.vb .c{background:var(--k)}.vb .a{background:#4d7d84}
.art .vt{font-size:20px;margin:4px 0 20px}.vo .ch2{margin:0 0 16px}.art .lg3{display:flex;gap:18px;font-size:15px;font-weight:600;color:var(--b);margin:0 0 8px}.lg3 span::before{content:"";display:inline-block;width:13px;height:13px;border-radius:3px;margin-right:7px;vertical-align:-1px;background:#4d7d84}.lg3 .p::before{background:#7FE0C3}.lg3 .c::before{background:var(--k)}
.js .vo [data-p]{display:none}.js .vo[data-m=se] [data-p=se],.js .vo[data-m=an] [data-p=an],.js .vo:not([data-m]) [data-p=se]{display:block}
.li{margin:0 0 18px}.li li{list-style:none;padding:12px 0;border-top:1px solid rgba(163,211,218,.28);line-height:1.4}.li li:last-child{border-bottom:1px solid rgba(163,211,218,.28)}
.dmd{margin-top:28px}.art .dmn{font-size:21px;line-height:1.3;font-weight:700;letter-spacing:-.015em;margin:0 0 18px}.dmn b{display:block;font-size:112px;line-height:.86;letter-spacing:-.06em;color:#7FE0C3;margin-bottom:12px}
.ilc{position:relative;margin:8px -20px 0}.ilc svg{display:block;width:100%;height:auto}.ilc .t{fill:#195a63}.ilc .v{fill:#7FE0C3}.ilc .k{fill:var(--k)}.art .ilc p{position:absolute;margin:0;font-size:14px;line-height:1.2;color:var(--b)}.ilc b{display:block;font-size:17px;color:#fff;letter-spacing:-.02em}.ilc .ld{white-space:nowrap;text-align:right}.ilc .lm{transform:translateX(-50%);text-align:center;white-space:nowrap}.ilc .lco b{color:var(--k)}
.js [data-ong].qv [data-p]{display:none}.js .qv[data-m=na] [data-p=na],.js .qv[data-m=dr] [data-p=dr],.js .qv[data-m=pa] [data-p=pa],.js .qv:not([data-m]) [data-p=na]{display:block}.qv .ch2{margin:22px 0 0}@media(max-width:480px){.qv .ch2{gap:6px;flex-wrap:nowrap}.qv .ch2 button{padding-left:13px;padding-right:13px;font-size:15px;white-space:nowrap}}.qv .qd{margin-top:20px}
.art .dra h3{margin:26px 0 6px!important}.art .dra .pho{padding-top:34px}
.che{padding-top:64px}.etp{margin:30px 0 0}.etp ol{list-style:none;margin:0;padding:0;counter-reset:e;display:grid;gap:16px}.etp li{list-style:none;counter-increment:e;display:grid;grid-template-columns:124px 1fr;gap:18px;align-items:center}.eim{position:relative}.eim img{display:block;width:100%;height:auto;aspect-ratio:1;object-fit:cover;border-radius:6px;filter:grayscale(1) brightness(.68)}.etp .ok img,.etp .no img{filter:none}
.eim::after{content:counter(e);position:absolute;left:8px;bottom:8px;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;font-weight:800;font-size:17px;background:var(--p);color:#fff}.etp .ok .eim::after{content:"✓";background:#7FE0C3;color:var(--p)}.etp .no .eim::after{content:"✕";background:var(--k);color:var(--p)}
.etp b{display:block;font-size:20px;line-height:1.2;letter-spacing:-.02em}.etp span{display:block;margin-top:5px;font-size:16px;line-height:1.3;color:var(--b)}.etp .ok span{color:#7FE0C3;font-weight:700}.etp .no span{color:var(--k);font-weight:700}.etp figcaption{margin-top:20px}
.art .pho{padding-top:44px}.pho figure{margin:0}.pho img{display:block;width:100%;height:auto;border-radius:6px;background:var(--p2)}.pho figcaption{margin-top:12px;font-size:16px;line-height:1.4;color:#fff}.pho figcaption span{display:block;font-size:14px;color:var(--e)}.duo figure+figure{margin-top:30px}
.sv .te .chapo{margin:0;text-wrap:pretty}
.sv .fs{padding-top:52px;padding-bottom:64px}
@media(max-width:959px){.pho img{width:calc(100% + 40px);max-width:none;margin-left:-20px;border-radius:0}.duo:not(.dup) figure:first-child img{aspect-ratio:1;object-fit:cover;object-position:50% 62%}}
@media(min-width:960px){
#suivi .dq{margin-top:36px}.ds h2{font-size:34px}.sui .dq{margin:52px 0 34px}.eta{font-size:19px}
.jr{display:grid;grid-template-columns:auto 1fr;gap:0 48px;align-items:end;padding-top:88px!important}.jr p{margin:0 0 14px;font-size:36px}
.sv .fri>.fte{grid-area:1/2}.sv .fri>figure{grid-area:2/1/3/3;margin-top:64px}.fte p:first-child{margin-top:4px}.frs p{font-size:19px}.frs b{font-size:28px;margin-bottom:4px}.fup p{padding:0 16px 20px 0}.fdo p{padding:20px 0 0 16px}.fba{height:38px}.frs figcaption{margin-top:34px}
.qi dt{grid-template-columns:96px 1fr;gap:24px;align-items:start}.qi dt>div{padding-top:16px}.qi dt>i{font-size:34px}.qi dd{margin-top:12px}
.pr li{padding:18px 0}.pr span{font-size:23px}.pr b{font-size:20px}.art .pr p{font-size:18px}
.qd>div{display:grid;grid-template-columns:minmax(0,1fr) 640px;gap:0 96px;padding:26px 0}.qd dt{font-size:26px}.qd dt span{font-size:18px}.qd dd{margin:0;padding-top:3px}.sv .hs h2{margin-bottom:10px!important}
.fz{margin:0}.pd .pdr{grid-area:1/2/3/3}.art .pa h3{font-size:22px}.bp{height:36px}.pa li{padding:11px 0}.sv .hs p{max-width:40em}.fz li{display:grid;grid-template-columns:172px minmax(0,1fr);gap:0 24px;padding:18px 0}.fz time{font-size:18px;line-height:1.6}.fz b{font-size:23px}.art .fz p{font-size:18px}
.ep b{font-size:23px;padding-top:0}.ep span{font-size:18px}.ep li{padding-bottom:26px;grid-template-columns:52px 1fr;gap:1px 20px}.ep li::before{width:52px;height:52px;font-size:22px}
.vo li{font-size:18px}.art .vt{font-size:23px}
.sv .hs+.tro{padding-top:22px}.tro{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 64px}.art .tro h3{margin-top:0!important}
.art .pho{padding-top:88px}.pho figcaption{font-size:18px}.pho figcaption span{font-size:15px}.duo{display:grid;grid-template-columns:898fr 1753fr;gap:0 28px}.duo figure+figure{margin-top:0}
.vx.sv .ph img{height:min(48svh,560px)}.sv#dg .ph img{object-position:50% 58%}.art .phc{font-size:15px;padding:60px 28px 14px}.sv#au .ph img{object-position:60% 30%}.sv .te{display:block}.sv .te .chapo{font-size:28px;line-height:1.4;max-width:33em;padding-top:6px}
.sv .bl>figure{align-self:start}.art .dra .pho{padding-top:0;align-self:start}.duo.dup{grid-template-columns:1fr 1fr}.duo.dup img{aspect-ratio:16/9;object-fit:cover}.che{padding-top:96px}.cht h2{max-width:none!important}.cht p{max-width:38em}.etp{margin-top:44px}.etp ol{grid-template-columns:repeat(3,minmax(0,1fr));gap:44px 28px}.etp li{display:block}.eim img{aspect-ratio:3/2}.eim::after{left:14px;bottom:14px;width:46px;height:46px;font-size:22px}.etp b{font-size:23px;margin-top:16px}.etp span{font-size:18px}.dmd{margin-top:0}.art .dmn{font-size:26px}.dmn b{font-size:170px}.ilc{margin:0}.art .ilc p{font-size:16px}.ilc b{font-size:22px}.sv .du h2{font-size:38px}.sv .fs{padding-top:96px;padding-bottom:96px}
}
@media(min-width:960px) and (max-width:1180px){.qd>div{grid-template-columns:minmax(0,1fr) 460px;gap:0 48px}.tro{gap:0 36px}}
'''
