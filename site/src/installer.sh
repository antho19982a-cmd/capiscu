#!/bin/bash
# Remet l'atelier en place dans une session neuve. À lancer depuis un clone de la branche « atelier ».
# Il faut aussi un clone de la branche main dans /home/claude/capiscu-repo (voir ATELIER.md).
set -eo pipefail; ICI="$(cd "$(dirname "$0")" && pwd)"; mkdir -p /home/claude
[ -d /home/claude/capiscu-repo/.git ] || { echo "Clone d'abord la branche main dans /home/claude/capiscu-repo"; exit 1; }
[ "$ICI" = /home/claude/atelier ] || { rm -rf /home/claude/atelier; cp -r "$ICI" /home/claude/atelier; }
mkdir -p /home/claude/capiscu/project; cp -r /home/claude/atelier/dehors/. /home/claude/; mkdir -p /home/claude/site; cp -r /home/claude/atelier/site/. /home/claude/site/
python3 -c "import numpy,cv2,shapely,PIL" 2>/dev/null || pip install -q --break-system-packages numpy opencv-python-headless shapely pillow
cd /home/claude/site/src && python3 build.py | tail -1 | cut -c1-20
echo "Atelier prêt. Rien n'est en ligne tant que deploy.sh n'est pas lancé."
