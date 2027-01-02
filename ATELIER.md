# L'atelier de capiscu.fr

Cette branche contient ce qui fabrique le site. La branche `main` contient le site fini, `donnees` la météo refaite toutes les heures.

## Remettre l'atelier en place dans une session neuve
1. Cloner la branche `main` dans `/home/claude/capiscu-repo`, puis la branche `atelier` dans `/home/claude/atelier` (`git clone -b atelier …`).
2. `bash /home/claude/atelier/installer.sh` (installe les fichiers dans `/home/claude/site` et fabrique le site dans `/home/claude/site/dist`).
3. Avant de mettre en ligne, vérifier que l'atelier est à jour : après la fabrication, `diff -rq /home/claude/site/dist /home/claude/capiscu-repo -x .git -x breves.json -x images-archives` ne doit montrer que ce qui dépend de la date du jour, ou ce qu’on vient de changer, plus quelques anciennes images présentes seulement dans le dépôt. Sinon, s'arrêter et le dire.

## Mettre en ligne
`bash /home/claude/site/deploy.sh "message"` : fabrique, vérifie, envoie sur `main`, puis sauvegarde l'atelier dans `atelier`. Attendre 110 secondes et vérifier la page avec `?n=1` à la fin de l'adresse.

## Où modifier
- `site/src/courses_data.py` : les compétitions de sport. `OFF` = dates officielles, `EST` = dates estimées d'après 2026, puis les autres sports. Une date confirmée se déplace de `EST` à `OFF`. Les nombres affichés (167, 71) se recalculent tout seuls.
- `site/src/fetes_data.py` : les fêtes catholiques (page /fetes-catholiques/). Une ligne par fête, avec 1 si le jour est connu et 0 s'il est à confirmer. `fetes.py` fabrique la page et réutilise le script de la carte du sport (`js/courses.js`). Une nouvelle fête apparaît aussi sur la page de sa commune.
- `site/src/suivi.py` : les dossiers « Où en est-on ? » (place du Diamant, autonomie). `DATES([...])` = les dates, dernier chiffre 1 si la date est à venir. `FINP([...])` = les sources. `MAJ` = la date de mise à jour.
- `site/src/build.py` assemble tout. Les fichiers `src/*.py` partagent le même espace de noms : ne pas laisser de variable de boucle qui traîne, et chercher si une classe CSS existe déjà avant d'en créer une.

## Règles d'écriture
Phrases simples et complètes, avec des chiffres vérifiés à la source. Chiffres en chiffres (6 ans, 2 vols), « 18 h 30 » avec des espaces. Pas de deux-points dans les titres, pas de slogan, pas d'info répétée. Neutralité politique, présomption d'innocence, « selon » pour les accusations. Ne jamais prendre le portrait d'une personnalité sur le web. Chaque ajout a sa source en bas de page.

## Alerte vigilance et zones
`outils/zones.json` (dans le dépôt, pas dans l'atelier, jamais écrasé) contient les zones de Météo-France relevées par la tâche « Alerte vigilance » avec `outils/zones.py`, à partir d'un gros plan de la carte par phénomène de https://vigilance.meteofrance.fr/fr. `alerte.html` les utilise seulement si elles vont avec la vigilance du département (même phénomène, même jour, même niveau le plus élevé). Sinon, la carte colore les départements et l'écrit en bas.

## Modèle des visuels (Facebook, Instagram, TikTok)
Anthony a validé `site/src/modele/exemple-valide.jpg` le 24 décembre 2026 comme exemple à suivre pour les prochains visuels. `python3 /home/claude/site/src/modele/visuel.py demande.json sortie.jpg` refait la même mise en page (mode d'emploi en haut du fichier). Regarder l'image avant de l'envoyer.
- Petit logo en haut à gauche, titre en très gros sur 2 ou 3 lignes, la dernière en corail avec le lieu ou le mot fort.
- Une vraie photo du lieu, reconnaissable tout de suite comme la Corse, qui se fond dans le vert foncé. Le sujet peut être détouré par-dessus, et « Montage » est alors écrit dans la source.
- Fondu entre la photo et le fond toujours long et progressif, jamais de coupure nette (demande du 24 décembre).
- Titre et texte du bas rapprochés de la photo, sans grand vide au milieu (demande du 24 décembre).
- 1 ou 2 lignes de texte en bas, sources et crédits photo en tout petit. Sigles peu connus évités en gros.
- Formats : Facebook 1080 × 1350, Instagram 1080 × 1440 (3:4), TikTok 1080 × 1920. Sur X, la photo part sans texte ni logo.
- Carrousel : chaque image commence par une petite phrase qui enchaîne avec la précédente, et on alterne photos et infographies.
- Jamais de photo de presse ni de portrait d'une personnalité pris sur le web. Seulement ses photos, ou des photos libres de droits avec leur crédit.

## Fêtes catholiques, recherche par village (24 décembre 2026)
- `fetes_plus.py` : messes de Noël 2026 (`NOE_`), processions du 15 août, saints des églises (`SAI`, seulement les cas sûrs), agenda `fetes.ics`. `js/fetes-village.js` : recherche autour d'un village.
- Les messes disparaissent seules après leur début. Après le 25 décembre 2026, la page passe seule aux fêtes de 2027. Pour Pâques et Noël 2027, remplacer `NOE_` par les horaires publiés par les paroisses et adapter `inst()`, `jr()` et les titres.
- Pratique (24 décembre) : temps en voiture par l'API itinéraire de l'IGN (data.geopf.fr, sans clé, 5 appels par seconde au plus), météo à l'heure de la messe, tri, agenda, partage. Pas de bouton « Itinéraire », Anthony n'en veut pas. Un lien `/fetes-catholiques/?v=corte` ouvre directement le village.
- Dégradés des visuels (24 décembre) : jamais de bande noire qui arrive d'un coup. Utiliser un assombrissement continu sur toute la moitié basse, comme `doux()` dans `/home/claude/noel/fb2.py` (exp(-2,35·u^2,1) à partir de 44 % de la hauteur), et vérifier en éclaircissant l'image qu'aucune ligne n'apparaît.

## Règle météo (24 décembre 2026)
Les prévisions brutes sont trop chaudes la nuit et au petit matin (en moyenne +4,6° à l'aéroport d'Ajaccio, +3,4° à Figari, 10° annoncés contre 4° chez Météo-France à Corte). Le jour, l'écart moyen reste autour de 1°. Donc aucun post ni aucune carte ne donne une température avant 11 h ou après 17 h, sauf si elle a été mesurée. Toute nouvelle publication compare d'abord ses chiffres aux pages de meteofrance.com.

## Idées de côté (24 décembre 2026)
- « Au même endroit » : refaire aujourd'hui, au même endroit, la photo d'une carte postale ancienne, avec un curseur pour passer d'une époque à l'autre. Anthony aime l'idée, pas urgent, 1 lieu par semaine au plus. À vérifier avant : les droits des cartes postales et si quelqu'un l'a déjà fait en Corse.
- « La langue corse » (idée d'Anthony, 26 décembre 2026) : un post sur l'historique de la langue corse et les raisons de son recul progressif. Rien de construit. Pistes : frise des grandes dates, puis les causes une par une (école, administration, exode, transmission dans les familles), puis où on en est aujourd'hui. Vérifier avant d'écrire : nombre de locuteurs (enquêtes de la Collectivité de Corse), dates à la source. Dire « recul » tant que « disparition » n'est pas démontré.
- « Le téléporté Angelo » (idée d'Anthony, 25 décembre 2026) : dossier possible dans « Où en est-on ? », coût, recettes, fréquentation. Rien de construit, proposition faite, attendre son oui. À vérifier : les 600 000 € de recettes (Corse-Matin, 8 août 2026, lu seulement via Wikipédia), un comptage officiel 2026 de la CAPA.
- Refusées : « Les lumières de la Corse » (logements occupés hiver et été), « La Corse répond » (question du jour et carte des votes). Ne pas les reproposer.

## Correction des températures (24 décembre 2026, PAS en ligne, en attente de l'accord d'Anthony)
- Dossier `site/src/correction-meteo/`. Mesures : Météo-France, base horaire, fichier H_20_latest (56 stations en Corse). Prévisions de la veille : previous-runs-api d'Open-Meteo, 12 modèles, 90 jours (25 septembre au 24 décembre).
- Méthode : moyenne de 3 modèles (Météo-France, ICON-2I italien, ICON) puis régression heure par heure avec le relief, les nuages et le vent (`correction.json`, coefficients et relief des 368 pages). Testée sur des stations et des périodes jamais vues : erreurs de plus de 3° la nuit 14 % -> 6 %, nuits claires et calmes 23 % -> 9 %, jour 6 % -> 5 %.
- Limite : Corte reste trop chaud (7° à 8 h le 25 décembre contre 4° chez Météo-France). Garder la règle « pas de température de nuit non mesurée dans les posts ». Refaire le calcul à chaque saison, il n'a appris que l'automne et le début de l'hiver.

## L'argent des mairies (en ligne depuis le 24 décembre 2026)
- `src/finances/` : `finances.json` (comptes 2018 à 2025 des 360 communes, OFGL, budgets consolidés, et taux de taxe foncière DGFiP), `finances.py` (section « La mairie dépense » des pages de communes et page /argent-des-mairies/). Collecte dans la branche « recherche » (`collecte_finances.py`).
- L'OFGL met ses comptes à jour chaque été : relancer la collecte puis refaire `finances.json`.
- Ensuite : la barre « Pose une question » (réponses fabriquées avec nos chiffres, sans IA payante), puis « Le radar des décisions publiques », à voir plus tard avec lui.

## La Corse à travers le temps (aperçu, PAS EN LIGNE tant qu'Anthony n'a pas dit oui)
- Aperçu : `TEMPS=1 python3 build.py`, page `/corse-dans-le-temps/`. Un `python3 build.py` normal l'enlève. Fichiers dans `site/attente/temps/` (`temps.py` = page et style, `prep.py` = données, `observations.json` = ce qu'on voit sur 12 zones d'Ajaccio, `dossier.html` et `methode.html` = produits par `dossier.py`).
- Code de la carte : `/home/claude/temps/app.js`, assemblé par `npx esbuild app.js --bundle --minify --target=es2020 --outfile=temps.js`, puis copié dans `attente/temps/`.
- Photos IGN lues en direct (WMTS, sans clé, licence ouverte). 11 époques, de 1951 à 2024. Les vraies dates de prise de vue sont dans `donnees/dates.json`.
- Bâtiments : BD TOPO. 63 % n'ont pas de date au cadastre, donc toujours écrire la part inconnue. Autour d'Ajaccio, lecture automatique des photos (branche `recherche`, `detecte_temps.py`), jugée sur des quartiers jamais vus (`qualite.json`).
- Ordre pour refaire : `prep.py`, `zones.py` (mesures), `dossier.py`, build. Ne jamais taper un chiffre à la main dans le dossier.
- À faire plus tard : assistant qui répond aux questions, dossiers Bastia, Porto-Vecchio, Balagne, plaine orientale.
- Lecture des photos affinée le 25 décembre (`affine.py` → `lecture.npz`, `fiabilite.json`) : 95, 92, 89 et 93 % de bonnes réponses. Bâtiments de plus de 2 000 m² relus à l'œil (`relecture.json`), sinon sans date. Vérifier la citadelle et la vieille ville avec `vieille.py` après chaque recalcul. Pas testé : photos IGN en direct dans la page, recherche de lieux-dits, partage depuis un iPhone.
- 25 décembre : page de test EN LIGNE à https://capiscu.fr/corse-dans-le-temps/ (Anthony a dit oui pour un test seulement). Sans lien, sans plan du site, `noindex`. Envoi : `TEMPS=1 bash deploy.sh "message"`. Son style est à part (`temps.css`) pour ne rien changer ailleurs. Ne pas l'ajouter au menu ni l'annoncer sans son accord.

## Idée « Tes ancêtres ici » (25 décembre, rien de construit)
- But : sur chaque page de commune, dire quels registres existent, les années qui manquent, le lien direct et à qui écrire. Pas d'arbres, pas de carte des noms (Geneanet le fait déjà).
- Source : archives.isula.corsica, état civil, rangé par commune et par hameau. Recherche `Recherche/FrmRechDOCCritere.asp?MOD=4`, puis liste `Recherche/FrmRechListeHaut.asp?RechDoc=1&page=1&numTri=2&triOrder=ASC&imprimer=`. Lien direct d'un registre : `FrmLotDocFrame.asp?idlot=THOTDESC_199406&idfic=386577&ref=199406&appliCindoc=THOTDESC&init=1`.
- Test : Bastelica 68 documents dès 1622 ; Corte 165 dès 1802 ; Centuri 14, sans aucun registre d'actes entre 1800 et 1880 (seulement des tables décennales).
- Autres rubriques du site des archives : recensements, registres matricules, inscrits maritimes, Corsica christiana (paroisses, pas encore regardé).
- Conditions de réutilisation propres à la Corse : pas trouvées. Demander aux Archives avant de tout récupérer.

## Histoire des villages (en ligne)
`src/histoire/histoire.py` (textes et style) et `src/histoire/img/`. En ligne depuis le 25 décembre 2026 : Bastelica, Centuri, Asco. Les villages suivants se préparent dans `attente/` et se montrent à Anthony avant la mise en ligne.
Sources brutes sur la branche recherche, `res/histoire/` : monuments de toute la Corse (`merimee-corse.json`, `palissy-corse.json`), populations de 1800 à 1931 (`population-wiki.json`, 245 communes sur 360, reprises de Wikipédia qui cite l'EHESS), tableau officiel des communes (`tableau.txt`).
Ne jamais citer les recensements de 1901 à 1954 tels quels : ils étaient gonflés, et le 1936 de l'Insee est corrigé (divisé par 1,45). La vraie date des photos anciennes est dans `attente/temps/donnees/dates.json` (Centuri, c'est 1948).
Lot 1 en ligne le 25 décembre 2026 : `src/histoire/lot1.py`. Un lot en attente se met dans `attente/histoire/lotN.py` et `attente/histoire/img/`. Après le oui d'Anthony, déplacer les deux dans `src/histoire/`.
Lot 2 en ligne le 25 décembre 2026 : `src/histoire/lot2.py`. Anthony veut la suite par lots de 50.

Lot 3 (50 villages) en ligne le 25 décembre 2026 : `src/histoire/lot3.py`. `sans=1` dans une fiche retire la photo ancienne (Muracciole, assemblage IGN décalé). Il reste 287 communes. Le lot 4 (50 villages) se prépare dans `attente/histoire/`, en attente du oui d'Anthony.

- Lots 4 et 5 (100 villages, dont Ajaccio, Bastia, Propriano, Biguglia) EN LIGNE depuis le 25 décembre 2026. 173 communes ont leur histoire, il en reste 187. Lot 6 en préparation dans attente/histoire/. Outils sur la branche recherche (dossier, lit, pop, verif, hist3, apercu).

- 25 décembre, midi : lot 6 écrit, relu et testé, dans `attente/histoire/lot6.py`. EN ATTENTE du oui d’Anthony. Relu face aux fiches Palissy et à l’Inventaire, une quinzaine de phrases adoucies. Après ce lot, il reste 137 communes.

- 25 décembre : `outils/veille.mjs` lit les flux RSS de 6 médias corses toutes les 30 minutes et écrit `titres.json` dans la branche `donnees` (titre, date, lien, jamais le texte). La tâche « Veille actu » s’en sert toutes les 2 heures.

- Modèle de visuel flash pour Facebook, choisi par Anthony le 25 décembre (1080 × 1350, photo ou vue aérienne pleine page, dégradé sombre en bas) : date seule en petit (jamais le secteur en plus du lieu), lieu en grand blanc, ce qui s'est passé en grand rouge corail, victimes en blanc gras, un détail en dessous, sources en tout petit. Script : /home/claude/flash/pietracorbara/fb.py.

- Histoire des villages, 25 décembre au soir : le lot 6 est en ligne (223 communes ont leur histoire). Le lot 7 (50 villages) est prêt dans attente/histoire/lot7.py et attend le oui d'Anthony. Copie des textes sur la branche recherche, res/histoire/attente-lot7/. Il restera 87 communes ensuite.

- Lot 8, 25 décembre au soir : les 87 dernières communes sont prêtes dans attente/histoire/lot8.py (fabriqué par rech/res/histoire/attente-lot8/ecrit8.py) et attendent le oui d'Anthony, comme le lot 7. Avec les 2 lots, les 360 communes ont leur histoire. Piège à vérifier à chaque fois : une notice citée dans l'article Wikipédia d'une commune peut concerner la commune voisine. Lire la ligne « Localisation » de la notice (Serravalle est à Prato-di-Giovellina, la chapelle Saint-Jean à Altiani).

- 25 décembre, 16 h 40 : oui d'Anthony, les lots 7 et 8 (137 villages) sont mis en ligne. Les 360 communes ont leur histoire.

## Menu à 5 entrées (en ligne depuis le 25 déc. 2026)
Ton village, Météo, Décryptages, Sport, Fêtes catholiques. Anthony trouvait « Villages » et « Agenda » pas assez parlants, et veut « Fêtes catholiques » en entier. Sur téléphone le menu est sur 2 lignes et le logo s'efface quand on descend. Pied de page `_PIED`. Tout est dans `src/menu.py` (menu, sous-menus `_RUB`, accueil, page `/decryptages/`, pied de page), photos dans `src/menu_img/`. Un nouveau décryptage s'ajoute dans `_li`, une nouvelle rubrique dans `_RUB`. La page test `/corse-dans-le-temps/` n'y figure pas. Piège : la classe `.vb` existe déjà (hauteur 14 px), utiliser `.vbt`.
Photo de une sur ordinateur (25 déc. 2026) : pleine largeur avec voile léger (`img/catenacciu-grand.webp`, tirée de Catenacciu1.JPG sur Wikimedia Commons). Anthony ne veut ni gros dégradé, ni photo coupée net à droite. Garder ce modèle pour les prochaines unes.

## Carrousels : photos en tirages scotchés (26 déc. 2026)
Anthony trouve les photos plein cadre mal insérées quand elles sont trop agrandies. Il veut des photos plus petites, avec un cadre blanc, un peu inclinées et tenues par un bout de scotch. Modèle dans `/home/claude/flash/cetaces/car.py` (fonctions `tirage` et `scotch`, rendu en double taille puis réduit). Attendre son avis avant d'en faire la règle partout.

## Méthode des décryptages (demande d'Anthony, 26 décembre 2026)
Toujours peser le pour et le contre. Dans l'ordre : le problème, l'intérêt du projet, ce que propose l'autre partie, mesure par mesure, avec ce qui est faisable techniquement et sa limite, puis seulement la mesure qui est prouvée, avec sa source. Ne pas partir sur une solution extrême (interdire). Ne pas donner notre avis, laisser parler les sources.
- Pas de point dans les gros titres ni dans la petite phrase au-dessus (26 décembre 2026). Les textes du bas gardent le leur.
- Ne plus envoyer la version TikTok à Anthony, sauf s’il la demande (26 décembre 2026). Envoyer Instagram, Facebook et X.
- Slides de mesures ou de listes : pictogrammes et très peu de texte, jamais un tableau de phrases (26 décembre 2026).
- Une slide = 2 idées au plus. Si une slide devient dense, la couper en 2 et agrandir les dessins (26 décembre 2026).
- Carrousels : viser 8 slides au plus, la photo la plus forte dès la 2e. Les détails vont dans le texte (26 décembre 2026).

## Page baleines, en ligne depuis le 26 déc. 2026
- Validée par Anthony. Tout est dans `src/baleines/` (texte, script, formes, images). Première dans « Les décryptages » et sur l’accueil (menu.py, `_li`). Copies de travail : `supprimées.

## Toujours tester avec Safari (26 déc. 2026)
- Anthony lit sur iPhone. Sur Safari, un modèle de dessin placé dans un `<svg width="0" height="0">` s'affiche en géant et en noir s'il n'est pas dans `<defs>`. Toujours mettre les modèles dans `<defs>`.
- Avant d'annoncer une nouvelle page, lancer `src/outils_local/test_safari.py` : le copier en `une.py` dans la branche recherche, pousser, lire `res/safari/`.

## Photos de rue libres (26 déc. 2026)
- Pour un flash sur un lieu précis, chercher d'abord sur Panoramax (api.panoramax.xyz, équivalent libre de Street View). L'IGN a fait Ajaccio à 360° en mars 2025, Licence Ouverte 2.0, à créditer « Photo IGN, Panoramax ». Jamais de capture de Street View. Modèle : /home/claude/flash/lamparo/rue.py (recadrage à 360°, visages floutés). Passer par le serveur de la branche recherche.
- Texte des visuels flash (26 déc. 2026) : ton de presse. Dire qui décide et ce qui est décidé (« La préfecture ordonne la fermeture du Lamparo pour 1 mois »), puis le motif officiel, puis la suite. Pas de mots parlés comme « bagarre » ou « est fermé ».
- Flash : citer un seul média, celui qui a sorti l'info (demande d'Anthony, 26 déc. 2026), plus le crédit photo s'il est obligatoire.
- 26 déc. 2026 : Anthony a publié le flash Lamparo avec 🔴 seul, sans 2e emoji. Pour un sujet grave, proposer 🔴 seul.

- Météo du matin (27 déc. 2026) : à la demande d’Anthony, publication vers 7 h 05 au lieu de 8 h 05, avec les températures mesurées à 7 h. Réglages : la tâche programmée et le passage de 6 h 25 dans outils/meteo.yml.
- Visuel flash, nouvelle mise en page (28 déc. 2026, demande d'Anthony) : le lieu entre dans le titre, plus de lieu en gros tout seul. Date en petit, puis une seule phrase en 95 px, le lieu au début (« Au Monte d’Oru, »), tout le titre en corail, une seule couleur, puis le motif et le détail. Modèle : outils_locaux/oru/oru.py (branche recherche).

## Audit croisières à Ajaccio (28 déc. 2026), idée de décryptage
- Série 2000-2026 et notes de méthode : `outils_locaux/croisieres/donnees.json` (branche recherche).
- Piège : l'Insee compte chaque croisiériste 2 fois (entrée et sortie). Diviser par 2. Les « rotations » du port aussi.
- Manquent : escales d'Ajaccio de 2005 à 2021, liste des navires par année (longueur, tonnage), à demander à la CCI.
- Carrousel fait le 28 déc. 2026 : `outils_locaux/croisieres/car.py`, photos dans `res/croisiere/` (branche recherche). Pas encore publié, pas encore de page sur le site.
- Air : Qualitair, port 19,6 et Canetto environ 15 µg/m³ de dioxyde d'azote (août à décembre 2023). Aucune étude ne sépare ferries et croisières. Terra : 321 000 particules/cm³, 1er oct. 2023, un seul après-midi.
- Branchement à quai en 2030 : exception pour les îles non reliées au réseau du continent (règlement 2023/1804, article 9). Statut d'Ajaccio non trouvé.
- Wikimedia limite les téléchargements : demander les tailles 1280, 1920 ou 3840 et attendre 15 s entre chaque photo.
- Visuel flash (29 déc. 2026), validé par Anthony (« C bien la non? », publié) : photo plein cadre jusqu'en bas avec dégradé long, titre d'une seule phrase et d'une seule taille (102 px, 4 lignes), blanc avec seulement le fait fort en corail sur une ligne entière, puis une explication en 41 px avec la date, puis le crédit. Refusés : 4 niveaux de texte, fait fort en énorme, phrase blanche seule sans rien d'autre (« Rien d'autres et pas de couleurs ? »). Modèle : outils_locaux/barrettali/e.py.

- Centre de gestion de Corse-du-Sud (29 déc. 2026) : visuel dans outils_locaux/cdg/cdg.py. Ne pas nommer l'ex-directrice ni son fils, toujours dire qu'elle conteste. C'est la directrice générale, pas la présidente. 241 411 € brut concerne 2024, pas 2025. Les vues Panoramax de l'avenue de Paris montrent le commissariat : ne pas les utiliser.
- Flash rapide (1er janv. 2027) : outils_locaux/modele/flash.py avec un conf.json, visuel prêt en quelques secondes. Envoyer vite, ne pas chercher une photo plus de 90 secondes (Anthony, 29 déc. : « T'es trop long là pour la photo »).
- Vigilance, panne du 2 janvier 2027 : l'orange pluie-inondation n'apparaissait nulle part. Deux causes dans outils/meteo.mjs : seuls les bulletins de 6 h et 16 h étaient acceptés (celui-là est sorti à 8 h), et la vigilance jaune « crues » (Flooding) écrasait l'orange « pluie-inondation » (Rain-flood). Maintenant, on prend le dernier bulletin national quelle que soit l'heure, les crues sont un phénomène à part, et le niveau le plus fort gagne toujours. Les vagues (Coastalevent) n'ont pas de code de département dans le flux, on lit le titre.
- Carte du jour : depuis le 2 janvier 2027, les icônes et le titre résument la journée de 8 h à 18 h, plus seulement 13 h. Les températures restent celles de 13 h. Le vent de la carte est celui de la plus forte rafale, comme dans le texte.
- Alerte orange ou rouge sur le site (2 janvier 2027) : bandeau en haut de l'accueil, de /meteo/ et des pages météo des communes (htmlV et bandeauV dans js/temps.js), et « Où aller aujourd'hui » disparaît ce jour-là. Dans meteo.yml, la vigilance et la carte partent avant le relevé des rivières. La veille lit la vigilance officielle à chaque passage.
