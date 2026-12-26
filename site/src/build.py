import re,os,shutil,json,sys,glob
R='/home/claude/site/'; exec(open(R+'src/article.py').read()); exec(open(R+'src/meteo.py').read()); exec(open(R+'src/ordi.py').read()); exec(open(R+'src/pages_meteo.py').read()); exec(open(R+'src/suivi.py').read()); exec(open(R+'src/courses.py').read()); exec(open(R+'src/fetes.py').read()); exec(open(R+'src/accueil.py').read()); exec(open(R+'src/population.py').read()); exec(open(R+'src/vieux.py').read()); exec(open(R+'src/eau.py').read()); exec(open(R+'src/serre.py').read())
DECHETS=bool(os.environ.get('DECHETS')) and os.path.exists(R+'attente/dechets')   # dossier déchets, seulement pour l'aperçu tant qu'il n'est pas validé
v=open(R+'src/maquette-v1.html',encoding='utf-8').read()
styles=re.findall(r'<style>\n?(.*?)</style>',v,re.S)
css='\n'.join(s for s in styles)+CSS_ART+METEO_CSS+'''
.tr{margin-top:34px}.tr iframe{display:block;width:100%;height:min(70vh,520px);border:0;border-radius:18px;margin-top:16px}
.go.b{background:none;color:#fff;box-shadow:inset 0 0 0 2px var(--e)}.bt{display:flex;flex-wrap:wrap;gap:12px}
.vide{font-size:20px;line-height:1.4;font-weight:600;max-width:32em;margin-bottom:20px}
.bi{display:inline-block;font-size:14px;font-weight:700;color:#2c5a60;margin-bottom:4px}
.ml{max-width:680px;margin:0 auto;padding:44px 20px 72px}.ml h1{font-size:clamp(36px,9vw,56px);margin-bottom:10px}.ml h2{font-size:24px;letter-spacing:-.02em;margin:36px 0 8px}.ml p+p{margin-top:10px}.ml .nv{font:inherit;font-weight:700;color:inherit;background:none;border:0;padding:10px 0;text-decoration:underline;text-underline-offset:4px;text-decoration-color:var(--k,#FF6B5A);cursor:pointer}.ml mark{background:var(--j);color:var(--p);border-radius:5px;padding:1px 6px;font-weight:700}
footer .rs{margin-top:14px;gap:4px 22px}footer .rs a{font-size:18px;text-decoration:underline;text-underline-offset:4px;text-decoration-color:var(--k);text-decoration-thickness:2px}
footer nav{flex-wrap:wrap;overflow:visible;justify-content:flex-start}
[hidden]{display:none!important}
'''
css+=ORDI_CSS+CSS_M+CSS_ACC+CSS_POP+CSS_VIEUX+CSS_SUIVI+CSS_COU+CSS_FET+CSS_SERRE+CSS_EAU
exec(open(R+'src/religion.py').read()); css+=CSS_RELI
exec(open(R+'src/communes/communes.py').read()); css+=CSS_COMM
exec(open(R+'src/histoire/histoire.py',encoding='utf-8').read()); css+=CSS_HIST   # l'histoire des villages, validée le 25 décembre 2026
HIST_LOT=sorted(glob.glob(R+'attente/histoire/lot*.py')) if os.environ.get('HISTOIRE') else []   # villages en attente, aperçu seulement
for f_ in sorted(glob.glob(R+'src/histoire/lot*.py'))+HIST_LOT: exec(open(f_,encoding='utf-8').read())
exec(open(R+'src/finances/finances.py').read()); css+=CSS_ARG
TEMPS_OK=bool(os.environ.get('TEMPS')) and os.path.exists(R+'attente/temps/temps.py')   # la Corse à travers le temps, aperçu seulement
if TEMPS_OK: exec(open(R+'attente/temps/temps.py').read())
BALEINES=bool(os.environ.get('BALEINES')) and os.path.exists(R+'attente/baleines/baleines.py')   # décryptage baleines, aperçu seulement tant qu'il n'est pas validé
if BALEINES: _nba=dict(globals()); exec(open(R+'attente/baleines/baleines.py').read(),_nba); BALEI=_nba['BALEI']; css+=_nba['CSS_BALEI']
if DECHETS: exec(open(R+'attente/dechets/dechets.py').read()); css+=CSS_DECH; exec(open(R+'attente/logement/logement.py').read()); css+=CSS_LOGE;
head=v[v.index('<header>'):v.index('</header>')+9]; logo=re.search(r'cap<span>.*?</span>scu',head,re.S).group(0)
def r(s,a,b,c=1): assert s.count(a)==c,(a,s.count(a)); return s.replace(a,b)
head=r(r(r(head,'href="#meteo"','href="@met"'),'href="#routes"','href="@rou"'),'href="#commune">Communes','href="@pop">Population</a><a class="do" href="@eau">Eau</a><a class="do" href="@crs">Sport</a><a class="do" href="@fet">Fêtes').replace('<a href="@rou">','<a href="@sui">Dossiers</a><a href="@rou">',1).replace('href="#','href="@home#').replace('@home#une','@home')
RS=''.join(f'<a href="{u}" rel="me">{n}</a>' for n,u in (('Instagram','https://www.instagram.com/capiscu.corsica/'),('TikTok','https://www.tiktok.com/@capiscu'),('X','https://x.com/Capiscu'),('Facebook','https://www.facebook.com/capiscu.corsica')))
foot=f'''<footer><div class="w"><div><a class="logo" href="@home" style="font-size:44px" aria-label="capiscu, retour à l’accueil">{logo}</a>
<nav class="rs" aria-label="Réseaux sociaux">{RS}</nav></div><nav aria-label="Pied de page"><a href="@sui">Où en est-on ?</a><a href="@eau">L’eau en Corse</a><a href="@crs">Sport 2027</a><a href="@fet">Fêtes catholiques 2027</a><a href="/communes/">Les 360 communes</a><a href="/argent-des-mairies/">L’argent des mairies</a><a href="@tra">Les traditions chrétiennes</a><a href="@vie">On vit plus vieux</a><a href="@art">Le peuple corse</a><a href="@ml">Mentions légales</a></nav></div></footer>'''
# nom du compte GoatCounter ; vide = aucune mesure sur le site
MESURE=os.environ.get('MESURE','capiscu')
ML='''<div class="ml"><h1>Mentions légales</h1>
<h2>Qui publie ce site</h2><p>Capiscu est un média consacré à la Corse, publié à titre non professionnel.</p>
<p>La personne qui publie ce site reste anonyme, comme la loi le permet aux éditeurs non professionnels.</p><p>Contact : par message sur Instagram, <a href="https://www.instagram.com/capiscu.corsica/">@capiscu.corsica</a></p>
<h2>Hébergement</h2><p>GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis. Le site est hébergé par le service GitHub Pages.</p>
<h2>Corriger une erreur ou répondre</h2><p>Toute personne citée peut demander une correction ou un droit de réponse par ce même moyen. Les corrections importantes sont indiquées dans l’article.</p>
<h2>Tes données</h2><p>Capiscu ne dépose pas de cookie publicitaire et n’utilise pas d’outil de mesure d’audience. La dernière commune que tu cherches et la dernière météo sont gardées uniquement dans ton navigateur. Si tu appuies sur « Autour de moi », ta position sert à trouver la commune la plus proche et reste sur ton appareil.</p>
<p>La météo et la vigilance sont lues sur GitHub, où une copie est refaite toutes les heures. Si cette copie manque, la météo est demandée directement à Open-Meteo. Les températures mesurées dans les aéroports sont lues auprès de l’université d’État de l’Iowa, aux États-Unis. Le débit des fleuves est lu auprès de Hub’Eau, le service public des données sur l’eau. Le temps de trajet vers une messe ou une fête est calculé par l’IGN entre le centre de deux villages. La vignette de vigilance vient de Météo-France. La carte du trafic vient de Waze et ne se charge que si tu appuies sur le bouton. Comme pour toute page web, ces services et l’hébergeur reçoivent ton adresse IP.</p>
<h2>Photos et chiffres</h2><p>Photos aériennes et contours des communes : IGN. Position des villages : API Découpage administratif, Etalab. Populations, logements, revenus et équipements : Insee. Prix des logements : demandes de valeurs foncières (DVF), Direction générale des finances publiques, calcul Capiscu. Locations de vacances : Agence d’urbanisme de la Corse. Comptes des communes : Observatoire des finances et de la gestion publique locales (OFGL) et Direction générale des finances publiques. Noms corses des communes : Wikidata et contributeurs d’OpenStreetMap. Prévisions météo : Météo-France, fournies par Open-Meteo, licence CC BY 4.0. Vigilance : Météo-France, transmise par MeteoAlarm (EUMETNET), avec un retard possible. Risque d’avalanche : Météo-France, diffusé par l’EAWS. Températures mesurées : messages météo des aéroports, diffusés par la NOAA et l’Iowa Environmental Mesonet. Débits et nappes : DREAL Corse, EDF et BRGM, par Hub’Eau. Restrictions d’eau : VigiEau. Vigilance crues : Vigicrues. Tracé des fleuves : BD TOPO, IGN. Relief : Mapzen et Copernicus. Bonifacio en août 1975 : Buonasera / Hic et nunc, Wikimedia Commons, CC BY-SA 3.0, photo recadrée. U Catenacciu en 2009 : Tiresa, Wikimedia Commons, domaine public, passée en noir et blanc. La croix du Catenacciu : Isiwal, Wikimedia Commons, CC BY-SA 3.0, photo recadrée. Les fresques de Sermanu : Cosudibastia, Wikimedia Commons, CC BY-SA 4.0, photo recadrée. Zilia au début du XXe siècle : carte postale Lévy, domaine public. Le couvent d’Orezza : Pierre Bona, Wikimedia Commons, CC BY-SA 3.0, photo recadrée et passée en noir et blanc. La Cerca à Calvi en 2011 : Pierre Bona, Wikimedia Commons, CC BY-SA 3.0, photo recadrée.</p>
<p>Les textes et les visuels de Capiscu peuvent être cités avec un lien vers le site.</p></div>'''
if MESURE:
    a_=' et n’utilise pas d’outil de mesure d’audience. La dernière'; assert ML.count(a_)==1; ML=ML.replace(a_,'. La dernière')
    a_='<h2>Photos et chiffres</h2>'; assert ML.count(a_)==1
    ML=ML.replace(a_,'<h2 id="visites">Compter les visites</h2><p>Capiscu compte les visites pour savoir quelles pages sont lues. L’outil s’appelle GoatCounter et ses serveurs sont en Allemagne et en Finlande. Il ne dépose pas de cookie et ne te suit pas d’un site à l’autre.</p><p>Il retient la page lue, le site d’où tu viens, le navigateur, le système, la langue, la taille de l’écran et le pays. Ton adresse IP sert à ne pas te compter 2 fois. Elle reste 8 heures au plus en mémoire et n’est pas enregistrée.</p><p><button type="button" id="nv" class="nv">Ne plus compter mes visites</button></p><script>(function(){var b=document.getElementById("nv"),k="skipgc",l=function(){try{return localStorage.getItem(k)==="t"}catch(e){return false}},m=function(){b.textContent=l()?"Compter à nouveau mes visites":"Ne plus compter mes visites"};b.onclick=function(){try{l()?localStorage.removeItem(k):localStorage.setItem(k,"t")}catch(e){}m()};m()})()</script>'+a_)
ML=re.sub(r' (?=[:?»])|(?<=«) ','\u00a0',ML); NB=lambda t:re.sub(r'(?<=[a-zé]) (?=\?)|(?<=\d) (?=%)','\u00a0',t)
JS=lambda n:open(R+'src/js/'+n+'.js',encoding='utf-8').read()
_c=open(R+'communes.js',encoding='utf-8').read(); POP=sorted(([c[0],c[1][-1]] for c in json.loads('['+_c.split('COMMUNES=[')[1].rsplit('];',1)[0].strip()+']')),key=lambda c:-c[1]); assert len(POP)==360
COLS_JS=rempl(JS('cols'),COLS=open(R+'src/cols.json').read()); code=lambda *x:'(()=>{'+''.join(x)+'})();'
SITES={'eau.js':code(OUTILS,TEMPS,EAU_JS),'courses.js':code(OUTILS,TEMPS,rempl(JS('courses'),C=js_(CJ))),'fetes.js':code(OUTILS,TEMPS,JS('cherche'),rempl(FJS(),C=js_(FJ)),rempl(JS('fetes-village'),VIL=js_(VILF),NOE=js_(NOE),POP=js_(POP))),'suivi.js':open(R+'src/js/suivi.js',encoding='utf-8').read(),'site.js':code(OUTILS,TEMPS,COLS_JS,JS('cherche'),JS('compteur'),rempl(JS('accueil'),V=js_(VI),POP=js_(POP))),'routes.js':code(OUTILS,TEMPS,COLS_JS,JS('routes')),'peuple.js':code(OUTILS,JS('cherche'),PEUPLE_JS),'vieux.js':code(OUTILS,VIEUX_JS),'population.js':code(OUTILS,JS('cherche'),JS('compteur'),JS('population'))}
if BALEINES: SITES['baleines.js']=code(OUTILS,open(R+'attente/baleines/baleines.js',encoding='utf-8').read())
if DECHETS: SITES['dechets.js']=code(OUTILS,JS('cherche'),rempl(open(R+'attente/dechets/dechets.js',encoding='utf-8').read(),E=js_(_DE),POP=js_(POP))); SITES['logement.js']=code(OUTILS,JS('cherche'),rempl(open(R+'attente/logement/logement.js',encoding='utf-8').read(),E=js_(_LE),Q=open(R+'attente/logement/prix2025.json').read(),POP=js_(POP)))
SITES['fiches.js']=code(OUTILS,JS('cherche'),rempl(open(R+'src/communes/communes.js',encoding='utf-8').read(),POP=js_(POP)))
def grand(css):   # le même style, agrandi pour les écrans d'au moins 1 800 px (chaque taille en px est multipliée par --z)
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S); o=[]; i=0
    px=lambda b:''.join(q if q.startswith('url(') or q[:1]=='"' else re.sub(r'(?<![\w#.])(-?\d*\.?\d+)px',lambda m:m[0] if abs(float(m[1]))<=2 else f'calc({m[0]}*var(--z))',q) for q in re.split(r'(url\([^)]*\)|"[^"]*")',b))
    while True:
        a=css.find('{',i)
        if a<0: break
        d=1; e=a+1
        while d: d+={'{':1,'}':-1}.get(css[e],0); e+=1
        tete=css[i:a].strip(); corps=css[a+1:e-1]; i=e
        if tete.startswith(('@font-face','@keyframes','@-webkit-keyframes')) or 'max-width' in tete: continue
        o.append(f'{tete}{{{px(corps)}}}')
    return ':root{--z:1.15}@media(min-width:2200px){:root{--z:1.32}}@media(min-width:3000px){:root{--z:1.6}}\n'+'\n'.join(o)
def lien(s,m):
    for k,x in m.items(): s=s.replace(k,x)
    return s
head_ex='<p class="ex" style="margin:10px 0 0">Exemples, avec les infos préparées pour aujourd’hui</p>\n'
S_MENU=os.path.dirname(os.path.abspath(__file__))+'/'
MENU=True   # menu à 4 entrées et accueil, en ligne depuis le 25 déc. 2026
exec(open(S_MENU+'menu.py',encoding='utf-8').read())
# ---------- 1. vrai site
O=R+'dist/'; shutil.rmtree(O,ignore_errors=True); os.makedirs(O+'fonts')
shutil.copytree(R+'img',O+'img'); shutil.copy(R+'communes.js',O); shutil.copy(R+'src/infos.js',O); shutil.copy('/home/claude/logos/capiscu-photo-de-profil.svg',O+'favicon.svg')
ff=''
for w in (500,600,700,800):
    shutil.copy(f'/home/claude/logos/node_modules/@fontsource/figtree/files/figtree-latin-{w}-normal.woff2',O+f'fonts/figtree-{w}.woff2'); ff+=f'@font-face{{font-family:Figtree;font-weight:{w};font-display:swap;src:url(/fonts/figtree-{w}.woff2) format("woff2")}}\n'
open(O+'style.css','w').write(ff+css); open(O+'grand.css','w').write(grand(css)); [open(O+n,'w',encoding='utf-8').write(t) for n,t in SITES.items()]
M={'@met':'/meteo/','@rou':'/routes/','@home#commune':'/population/','@pop':'/population/','@home#':'/#','@home':'/','@art':'/peuple-corse/','@vie':'/esperance-de-vie/','@tra':'/traditions-chretiennes/','@sui':'/ou-en-est-on/','@crs':'/sport/','@fet':'/fetes-catholiques/','@eau':'/eau/','@dia':'/ou-en-est-on/place-du-diamant/','@aut':'/ou-en-est-on/autonomie/','@ml':'/mentions-legales/','@img/':'/img/','@exbr':''}
VIS=f'<script data-goatcounter="https://{MESURE}.goatcounter.com/count" async src="/visites.js"></script>' if MESURE else ''
if MESURE: shutil.copy(R+'src/js/visites.js',O+'visites.js')
def page(ch,ti,de,co,sc,extra='',corps='',img='partage'):
    u='https://capiscu.fr'+ch
    h=f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<title>{ti}</title>
<meta name="description" content="{de}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="canonical" href="{u}"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/grand.css" media="(min-width:1800px)">
<meta name="theme-color" content="#0A3439"><meta property="og:site_name" content="Capiscu"><meta property="og:type" content="{'article' if ch in ('/traditions-chretiennes/','/peuple-corse/','/esperance-de-vie/','/ou-en-est-on/place-du-diamant/','/ou-en-est-on/autonomie/') else 'website'}"><meta property="og:title" content="{ti}"><meta property="og:description" content="{de}"><meta property="og:url" content="{u}"><meta property="og:image" content="https://capiscu.fr/img/{img}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="fr_FR"><meta name="twitter:card" content="summary_large_image">{extra}
</head><body{corps}>
{lien(head_menu(ch) if MENU else head,M)}
<main>{sous_menu(ch) if MENU else ''}{lien(co,M)}</main>
{lien(foot,M)}
{sc}{VIS}</body></html>'''
    d=O+ch.strip('/'); os.makedirs(d,exist_ok=True); open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(h)
S='<script src="/infos.js"></script><script src="/site.js"></script>'
if MENU:
    [shutil.copy(f_,O+'img') for f_ in glob.glob(S_MENU+'menu_img/*.webp')]
    page('/decryptages/','Les décryptages de Capiscu','Tous les décryptages et les grands dossiers corses suivis dans la durée.',DECRYPT,'')
page('/','Capiscu, la Corse décryptée','Décryptages, routes, météo et chiffres des 360 communes de Corse.',NB(ACCUEIL),S)
page('/routes/','Routes de Corse, gel et neige sur les cols','Le gel, le verglas et la neige prévus sur les grands cols de Corse, et le trafic en direct.',ROUTES,'<script src="/infos.js"></script><script src="/routes.js"></script>')
page('/population/','La population de la Corse, commune par commune','Le nombre d’habitants de la Corse en direct, la carte des 360 communes et leur évolution depuis 1936.',NB(POPULATION),'<script src="/communes.js"></script><script src="/population.js"></script>')
page('/peuple-corse/','Le peuple corse peut-il disparaître ?','La population de la Corse augmente, mais les naissances sont au plus bas depuis 50 ans. Ce que disent les chiffres, et ce qu’ils ne disent pas.',ART,'<script src="/communes.js"></script><script src="/peuple.js"></script>','\n<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":"Le peuple corse peut-il disparaître ?","datePublished":"2026-12-23","inLanguage":"fr","image":"https://capiscu.fr/img/partage.jpg","author":{"@type":"Organization","name":"Capiscu"},"publisher":{"@type":"Organization","name":"Capiscu"}},ensure_ascii=False)+'</script>')
page('/esperance-de-vie/','En Corse, on vit plus vieux malgré la pauvreté','L’espérance de vie atteint 84 ans en Corse, la 2e de métropole, alors que l’île est la région la plus pauvre. Le soleil, la famille, l’alimentation, on a vérifié chaque piste.',VIEUX,'<script src="/vieux.js"></script>','\n<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":"En Corse, on vit plus vieux malgré la pauvreté","datePublished":"2026-12-23","inLanguage":"fr","image":"https://capiscu.fr/img/partage-vieux.jpg","author":{"@type":"Organization","name":"Capiscu"},"publisher":{"@type":"Organization","name":"Capiscu"}},ensure_ascii=False)+'</script>',img='partage-vieux')
SU='<script src="/suivi.js"></script>'
page('/ou-en-est-on/','Où en est-on ? Les grands dossiers corses','Les grands dossiers corses suivis dans la durée. Ce qui a été promis, ce qui a été fait, et la prochaine date.',SUIVI,'',img='partage-diamant')
page('/ou-en-est-on/place-du-diamant/','La place du Diamant est en retard, et la mairie ne donne plus de date','Dates annoncées, coût, conflit avec l’entreprise, commerçants. Où en est le chantier de la place du Diamant à Ajaccio.',DIAMANT,SU,img='partage-diamant')
page('/ou-en-est-on/autonomie/','L’autonomie a été rejetée au Sénat, un nouveau vote est visé en janvier','Où en est l’autonomie de la Corse. Les étapes qui restent, le détail des votes, ce que dit le texte et la position de chacun.',AUTO,SU,img='partage-autonomie')
if BALEINES: shutil.copytree(R+'attente/baleines/img',O+'img',dirs_exist_ok=True); page('/baleines/','Le bateau rapide qui inquiète pour les baleines','Un bateau à 65 km/h doit relier Bastia à l’Italie, au cœur du sanctuaire Pelagos. Les arguments des 2 côtés, les mesures de la compagnie et ce qui marche vraiment.',BALEI,'<script src="/baleines.js"></script>','\n<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":"Le bateau rapide qui inquiète pour les baleines","datePublished":"2026-12-26","inLanguage":"fr","image":"https://capiscu.fr/img/partage-baleines.jpg","author":{"@type":"Organization","name":"Capiscu"},"publisher":{"@type":"Organization","name":"Capiscu"}},ensure_ascii=False)+'</script>',img='partage-baleines')
if DECHETS: page('/logement/','En Corse, 2 maisons sur 3 sont trop chères pour un couple au revenu médian','Prix, résidences secondaires, locations de vacances, successions, HLM. Pourquoi il est si dur de se loger en Corse, chiffres vérifiés, avec un calcul selon ton revenu.',LOGE,SU+'<script src="/logement.js"></script>')
page('/traditions-chretiennes/','Pourquoi la Corse reste si attachée aux traditions chrétiennes','Processions, confréries, crèches, baptêmes. Pourquoi la Corse reste plus attachée aux traditions chrétiennes que le continent, avec les chercheurs et les chiffres.',RELI,SU,'\n<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":"Pourquoi la Corse reste si attachée aux traditions chrétiennes","datePublished":"2026-12-24","inLanguage":"fr","image":"https://capiscu.fr/img/partage-traditions.jpg","author":{"@type":"Organization","name":"Capiscu"},"publisher":{"@type":"Organization","name":"Capiscu"}},ensure_ascii=False)+'</script>',img='partage-traditions')
if DECHETS: page('/ou-en-est-on/dechets/','La Corse enterre près de 6 déchets sur 10, et son plan a été annulé','Où en sont les déchets en Corse. L’enfouissement, le plan annulé par la justice, les centres de tri de Monte et de Mezzana, et le coût dans ta commune.',DECH,SU+'<script src="/dechets.js"></script>')
page('/sport/','Le sport en Corse en 2027, la carte et les dates',f'La carte des {NC} compétitions de 2027 en Corse. Trail, course à pied, vélo, triathlon, rallye, voile, tennis, pétanque et courses de chevaux, avec les dates et les liens d’inscription.',COURSES,'<script type="application/ld+json">'+LDJ+'</script><script src="/courses.js"></script>',img='partage-courses')
page('/fetes-catholiques/','Les fêtes catholiques en Corse, messes de Noël et calendrier 2027',f'Les messes de Noël et les fêtes les plus proches de ton village. {NF} processions, pèlerinages et fêtes patronales de 2027 en Corse, commune par commune. Catenacciu, Madunnuccia, Santa di u Niolu, Christ noir de Bastia, avec les dates et le déroulé.',FETES,'<script type="application/ld+json">'+LDF+'</script><script src="/fetes.js"></script>',img='partage-traditions')
page('/eau/','L’eau en Corse, fleuves, nappes et barrages','Le débit des fleuves de Corse en direct, le niveau des nappes phréatiques et le remplissage des 15 barrages.',NB(EAU),'<script src="/eau.js"></script>',img='partage-eau')
SM='<script src="/communes-meteo.js"></script><script src="/infos.js"></script><script src="/meteo.js"></script>'
open(O+'fetes-catholiques/fetes.ics','w',encoding='utf-8',newline='').write(ICSF(FT_)); open(O+'communes-meteo.js','w').write('const CI='+js_([[n,s,la,lo] for n,s,la,lo in PAGES])+';')
open(O+'meteo.js','w').write('(()=>{'+OUTILS+TEMPS+METEO_PAGE_JS+'})();')
page('/meteo/','La météo en Corse, heure par heure','La météo des 360 communes de Corse, le vent en direct sur la carte et les meilleurs coins du jour.',CARTE+LISTE,SM)
for p_ in PAGES: page(f'/meteo/{p_[1]}/',f'Météo à {p_[0]}, heure par heure sur 4 jours',f'Température, pluie et vent à {p_[0]} heure par heure sur 4 jours, avec les prévisions de Météo-France calculées pour le village.',commune(p_),SM,corps=' data-c="'+js_([p_[0],p_[2],p_[3]]).replace('"','&quot;')+'"')
open(O+'argent.js','w').write(ARGJS); t_=SITES['fiches.js']; assert t_.count("+'/'})")==1; open(O+'argent-cherche.js','w',encoding='utf-8').write(t_.replace("+'/'})","+'/#argent'})")); page('/argent-des-mairies/','L’argent des mairies corses, commune par commune','Ce que dépense chaque mairie de Corse, sa dette et sa taxe foncière en 2025, pour les 360 communes.',ARGENT,'<script src="/argent-cherche.js"></script><script src="/argent.js"></script>')
if TEMPS_OK:
    import hashlib; VT=hashlib.md5(open(R+'attente/temps/temps.js','rb').read()+CSS_TEMPS.encode()).hexdigest()[:7]
    shutil.copytree(R+'attente/temps/donnees',O+'temps'); shutil.copy(R+'attente/temps/temps.js',O+'temps.js'); page('/corse-dans-le-temps/','La Corse à travers le temps, photos aériennes de 1951 à 2024','Compare ton village en 1951 et aujourd’hui sur les photos aériennes de l’IGN, et mesure ce qui a été construit depuis.',TEMPS_.replace('@DOSSIER@',DOS_TEMPS).replace('@METHODE@',MET_TEMPS),f'<script src="/temps.js?v={VT}"></script>',f'\n<meta name="robots" content="noindex,nofollow"><link rel="stylesheet" href="/temps.css?v={VT}">'); open(O+'temps.css','w').write(CSS_TEMPS)   # page de test : ni menu, ni plan du site, ni Google
page('/mentions-legales/','Mentions légales de Capiscu','Qui publie Capiscu, comment nous écrire et comment tes données sont utilisées.',ML,'','<meta name="robots" content="noindex">')
os.makedirs(O+'courses'); open(O+'courses/index.html','w').write('<!DOCTYPE html><html lang="fr"><meta charset="utf-8"><title>Le sport en Corse en 2027</title><link rel="canonical" href="https://capiscu.fr/sport/"><meta http-equiv="refresh" content="0;url=/sport/"><a href="/sport/">Le sport en Corse en 2027</a></html>')
if 1:
    shutil.copytree(R+'src/histoire/img',O+'communes/histoire'); [shutil.copy(f_,O+'communes/histoire') for f_ in (glob.glob(R+'attente/histoire/img/*.webp') if HIST_LOT else [])]
    page('/communes/','Les 360 communes de Corse, une page par village','La population depuis 1936, les résidences secondaires, le prix des maisons, les revenus et les commerces des 360 communes de Corse.',HUB,'<script>if(location.hash)location.replace("/population/"+location.hash)</script><script src="/fiches.js"></script>')
    for x_ in FC: page('/communes/'+x_['s']+'/',f"{x_['n']}, {'histoire, population et prix des maisons' if MENU else 'population, prix des maisons et résidences secondaires'}",f"{'L’histoire et les photos d’hier '+A_(x_['n'])+'. ' if MENU else ''}{n_(x_['pop'][-1])} habitants {A_(x_['n'])}. La population depuis 1936, l’âge, les résidences secondaires, le prix des logements, les revenus et les commerces.",FICHE(x_),'')
open(O+'CNAME','w').write('capiscu.fr\n'); open(O+'.nojekyll','w').close(); shutil.copy('/home/claude/capiscu-repo/breves.json',O); open(O+'README.md','w').write('# capiscu.fr\n\nLe site de Capiscu, le média pour mieux comprendre l’actualité en Corse.\n\n- `infos.js` contient les infos saisies à la main : bandeau d’alerte, vigilance de secours, état des cols.\n- `breves.json` contient les brèves de l’accueil. On les modifie avec `node outils/breves.mjs`.\n- `communes.js` contient la population des 360 communes de 1936 à 2025 (Insee) et leurs contours (IGN).\n')
open(O+'robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: https://capiscu.fr/sitemap.xml\n')
open(O+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://capiscu.fr/</loc></url><url><loc>https://capiscu.fr/decryptages/</loc></url><url><loc>https://capiscu.fr/ou-en-est-on/</loc></url><url><loc>https://capiscu.fr/argent-des-mairies/</loc></url><url><loc>https://capiscu.fr/sport/</loc></url><url><loc>https://capiscu.fr/fetes-catholiques/</loc></url><url><loc>https://capiscu.fr/ou-en-est-on/place-du-diamant/</loc></url><url><loc>https://capiscu.fr/ou-en-est-on/autonomie/</loc></url><url><loc>https://capiscu.fr/traditions-chretiennes/</loc></url><url><loc>https://capiscu.fr/esperance-de-vie/</loc></url><url><loc>https://capiscu.fr/peuple-corse/</loc></url><url><loc>https://capiscu.fr/meteo/</loc></url><url><loc>https://capiscu.fr/routes/</loc></url><url><loc>https://capiscu.fr/eau/</loc></url><url><loc>https://capiscu.fr/population/</loc></url><url><loc>https://capiscu.fr/communes/</loc></url>'+''.join(f'<url><loc>https://capiscu.fr/communes/{x_["s"]}/</loc></url>' for x_ in FC)+''.join(f'<url><loc>https://capiscu.fr/meteo/{p_[1]}/</loc></url>' for p_ in PAGES)+'</urlset>')
import cv2
import hashlib,glob
vv={n:hashlib.md5(open(O+n,'rb').read()).hexdigest()[:7] for n in ('style.css','grand.css','site.js','infos.js','communes.js','meteo.js','communes-meteo.js','routes.js','population.js','peuple.js','vieux.js','suivi.js','courses.js','fetes.js','eau.js','argent.js','argent-cherche.js')}
for f in set(glob.glob(O+'**/index.html',recursive=True)):
    t_=open(f,encoding='utf-8').read()
    for n,h_ in vv.items(): t_=re.sub('"/'+re.escape(n)+r'(\?v=\w+)?"',f'"/{n}?v={h_}"',t_)
    open(f,'w',encoding='utf-8').write(t_)
# ---------- tache automatique : meteo et vigilance copiees toutes les heures dans la branche « donnees »
os.makedirs(O+'outils'); os.makedirs(O+'.github/workflows'); shutil.copy(R+'src/outils/meteo.yml',O+'.github/workflows/meteo.yml')
for n in ('meteo.mjs','eau.mjs','carte.mjs','breves.mjs','veille.mjs','zones.py'): shutil.copy(R+'src/outils/'+n,O+'outils/')
j_=lambda L:','.join(str(x) for x in L); MF_='&timezone=Europe%2FParis&models=meteofrance_seamless'; OM='https://api.open-meteo.com/v1/forecast?'; CO_=json.load(open(R+'src/cols.json'))
pos=lambda L,a=2,b=3:f'latitude={j_(x[a] for x in L)}&longitude={j_(x[b] for x in L)}'
json.dump({'cartes':{'accueil':OM+pos(VI)+'&hourly=temperature_2m,weather_code,is_day,sunshine_duration&forecast_days=2'+MF_,
 'cols':OM+pos(CO_)+'&elevation='+j_(c[7] for c in CO_)+'&hourly=temperature_2m,snowfall&forecast_days=3'+MF_,
 'carte':OM+pos(LIEUX)+'&hourly=temperature_2m,weather_code,wind_speed_10m,wind_direction_10m,wind_gusts_10m,is_day,sunshine_duration,precipitation&daily=sunrise,sunset&forecast_days=4'+MF_,
 'mer':'https://marine-api.open-meteo.com/v1/marine?latitude=41.79,42.70&longitude=8.37,9.71&daily=wave_height_max,wave_direction_dominant&current=sea_surface_temperature&timezone=Europe%2FParis&forecast_days=4',
 'vent':OM+pos([(0,0,f'{41.2+a*.33:.2f}',f'{8.25+b*.4:.2f}') for a in range(7) for b in range(5)])+'&hourly=wind_speed_10m,wind_direction_10m&forecast_days=4'+MF_},
 'vigilance':'https://feeds.meteoalarm.org/feeds/meteoalarm-legacy-atom-france',
 'avalanches':'https://static.avalanche.report/eaws_bulletins/JOUR/JOUR-FR.json',
 'releves':'https://aviationweather.gov/api/data/metar?ids=LFKJ,LFKB,LFKC,LFKF,LFKS&format=raw&hours=2',
 'commune':OM+'latitude=LAT&longitude=LON&hourly=temperature_2m,apparent_temperature,precipitation,snowfall,weather_code,wind_speed_10m,wind_direction_10m,wind_gusts_10m,is_day,sunshine_duration&minutely_15=precipitation&daily=sunrise,sunset&forecast_days=4'+MF_,
 'communes':[[s,la,lo] for _,s,la,lo in PAGES]},open(O+'outils/sources.json','w'),separators=(',',':'))
open(O+'outils/carte.html','w',encoding='utf-8').write(rempl(open(R+'src/outils/carte.html',encoding='utf-8').read(),OUTILS=OUTILS,TEMPS=TEMPS,V=js_(VI),LOGO=logo))
open(O+'outils/alerte.html','w',encoding='utf-8').write(rempl(open(R+'src/outils/alerte.html',encoding='utf-8').read(),OUTILS=OUTILS,TEMPS=TEMPS,LOGO=logo))
shutil.copy(R+'src/baignades.json',O+'outils/')
b=cv2.imread('/home/claude/photos/boules.jpg'); H,W_=b.shape[:2]; h=int(W_*630/1200); y=min(H-h,int(H*.36)); cv2.imwrite(O+'img/partage.jpg',cv2.resize(b[y:y+h],(1200,630),interpolation=cv2.INTER_AREA),[1,84])
for f in glob.glob(O+'**/index.html',recursive=True): assert not re.search(r'@(home|art|vie|ml|img|exbr|met|rou|pop|sui|dia|aut|crs|fet|eau)',open(f).read()),f
print('ok',len(glob.glob(O+'meteo/*/index.html')),{x:os.path.getsize(O+x) for x in ('index.html','style.css','site.js','meteo.js','communes-meteo.js','meteo/index.html','meteo/corte/index.html')})
