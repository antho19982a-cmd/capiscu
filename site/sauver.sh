#!/bin/bash
# Copie l'atelier (ce qui fabrique le site) dans la branche « atelier » du dépôt. Lancé par deploy.sh après chaque mise en ligne.
set -e; A=/home/claude/atelier; S=/home/claude/site; cd $A
rm -rf site dehors; mkdir -p site dehors
cp -r $S/src $S/img $S/communes.js $S/deploy.sh $S/sauver.sh site/; find site -name __pycache__ -prune -exec rm -rf {} +
while read -r f; do [ -f "/home/claude/$f" ] && mkdir -p "dehors/$(dirname "$f")" && cp "/home/claude/$f" "dehors/$f"; done < $S/src/dehors.txt
cp $S/src/ATELIER.md $S/src/installer.sh .
git add -A; git diff --cached --quiet && exit 0
git -c user.name="Capiscu" -c user.email="antho19982a-cmd@users.noreply.github.com" commit -qm "${1:-Atelier}"; git push -q origin atelier 2>&1 | tail -1
