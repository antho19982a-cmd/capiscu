#!/bin/bash
# Mise en ligne. breves.json appartient au dépôt (la veille y écrit) : on ne l'écrase jamais.
set -e; cd /home/claude/capiscu-repo; git pull -q --rebase --autostash origin main
(cd /home/claude/site/src && python3 build.py | cut -c1-60); rm -f /home/claude/site/dist/breves.json; cp -r /home/claude/site/dist/. .; cp breves.json /home/claude/site/dist/
node -e 'JSON.parse(require("fs").readFileSync("breves.json"))'; for f in *.js outils/*.mjs; do node --check $f; done
git add -A; git -c user.name="Capiscu" -c user.email="antho19982a-cmd@users.noreply.github.com" commit -qm "$1"; git push origin main 2>&1 | tail -1
bash /home/claude/site/sauver.sh "$1" || echo "atelier non sauvegardé"
