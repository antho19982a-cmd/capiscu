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
- `site/src/suivi.py` : les dossiers « Où en est-on ? » (place du Diamant, autonomie). `DATES([...])` = les dates, dernier chiffre 1 si la date est à venir. `FINP([...])` = les sources. `MAJ` = la date de mise à jour.
- `site/src/build.py` assemble tout. Les fichiers `src/*.py` partagent le même espace de noms : ne pas laisser de variable de boucle qui traîne, et chercher si une classe CSS existe déjà avant d'en créer une.

## Règles d'écriture
Phrases simples et complètes, avec des chiffres vérifiés à la source. Chiffres en chiffres (6 ans, 2 vols), « 18 h 30 » avec des espaces. Pas de deux-points dans les titres, pas de slogan, pas d'info répétée. Neutralité politique, présomption d'innocence, « selon » pour les accusations. Ne jamais prendre le portrait d'une personnalité sur le web. Chaque ajout a sa source en bas de page.

## Alerte vigilance et zones
`outils/zones.json` (dans le dépôt, pas dans l'atelier, jamais écrasé) contient les zones de Météo-France relevées par la tâche « Alerte vigilance » avec `outils/zones.py`, à partir d'un gros plan de la carte par phénomène de https://vigilance.meteofrance.fr/fr. `alerte.html` les utilise seulement si elles vont avec la vigilance du département (même phénomène, même jour, même niveau le plus élevé). Sinon, la carte colore les départements et l'écrit en bas.
