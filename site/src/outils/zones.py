#!/usr/bin/env python3
"""Lit les zones de vigilance de la Corse sur un gros plan de la carte « par phénomène » de Météo-France
(https://vigilance.meteofrance.fr/fr) et les écrit pour la carte de l'alerte.
  python3 -I outils/zones.py plan.png "le vent" 2026-12-24 2026-12-24T06:00 outils/zones.json
  plan.png = capture PNG où l'on voit la Corse entière et rien d'autre de coloré, le phénomène comme dans vigilance.json,
  le jour que montre la carte, l'heure de la mise à jour de Météo-France (heure de Paris)."""
import sys, json, re
from collections import Counter
from PIL import Image
CO = {'v': (49, 170, 53), 'j': (255, 246, 0), 'o': (255, 184, 42), 'r': (204, 0, 0)}
L, H = 46, 101  # la grille
def lire(chemin):
    im = Image.open(chemin).convert('RGB'); w, h = im.size; px = im.load()
    def lettre(p):
        if max(p) < 70: return '#'            # un trait
        if max(p) - min(p) < 60: return ' '    # le fond, blanc ou gris
        # une couleur franche, ou un fondu entre deux niveaux voisins ; le reste est un mélange avec un trait
        for a, b in ('vj', 'jo', 'or'):
            A, B = CO[a], CO[b]; n = sum((q - r) ** 2 for q, r in zip(B, A)); t = max(0, min(1, sum((x - q) * (r - q) for x, q, r in zip(p, A, B)) / n))
            if sum((x - q - t * (r - q)) ** 2 for x, q, r in zip(p, A, B)) < 500: return a if t < .5 else b
        return '?'
    M = [[lettre(px[x, y]) for x in range(w)] for y in range(h)]
    # la plus grande tache colorée est la Corse
    vu = [[False] * w for _ in range(h)]; best = []
    for y in range(h):
        for x in range(w):
            if vu[y][x] or M[y][x] == ' ': continue
            P = [(x, y)]; vu[y][x] = True; t = []
            while P:
                a, b = P.pop(); t.append((a, b))
                for c, d in ((a+1, b), (a-1, b), (a, b+1), (a, b-1)):
                    if 0 <= c < w and 0 <= d < h and not vu[d][c] and M[d][c] != ' ': vu[d][c] = True; P.append((c, d))
            if len(t) > len(best): best = t
    x0, x1 = min(a for a, _ in best), max(a for a, _ in best); y0, y1 = min(b for _, b in best), max(b for _, b in best)
    if x0 == 0 or y0 == 0 or x1 == w - 1 or y1 == h - 1: sys.exit('ERREUR : la Corse est coupée au bord de la capture')
    r = (y1 - y0) / (x1 - x0)
    if not 2.0 < r < 2.4: sys.exit(f'ERREUR : la forme ne ressemble pas à la Corse (hauteur / largeur = {r:.2f})')
    if x1 - x0 < 80: sys.exit('ERREUR : capture trop petite, agrandis')
    S = set(best); G = [[None] * L for _ in range(H)]
    for j in range(H):
        for i in range(L):
            C = Counter()
            for y in range(round(y0 + j * (y1 - y0) / H), round(y0 + (j + 1) * (y1 - y0) / H) + 1):
                for x in range(round(x0 + i * (x1 - x0) / L), round(x0 + (i + 1) * (x1 - x0) / L) + 1):
                    if (x, y) in S and M[y][x] in CO and all(M[y + d][x + c] in CO for c, d in ((1, 0), (-1, 0), (0, 1), (0, -1))): C[M[y][x]] += 1
            if C: G[j][i] = C.most_common(1)[0][0]
    plein = [(i, j) for j in range(H) for i in range(L) if G[j][i]]
    if len(plein) < 1500: sys.exit('ERREUR : trop peu de points colorés')
    def pres(i, j): q = min(plein, key=lambda p: (p[0] - i) ** 2 + (p[1] - j) ** 2); return G[q[1]][q[0]]
    return ''.join(G[j][i] or pres(i, j) for j in range(H) for i in range(L)), Counter(G[j][i] for i, j in plein)
if __name__ == '__main__':
    _, src, p, jour, emise, out = sys.argv
    if not re.fullmatch(r'\d{4}-\d\d-\d\d', jour) or not re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d', emise): sys.exit('ERREUR : date ou heure mal écrite')
    g, n = lire(src); t = sum(n.values())
    # une zone par phénomène et par jour ; les jours passés s'effacent
    try: Z = [z for z in json.load(open(out, encoding='utf-8')) if z['jour'] >= emise[:10] and (z['p'], z['jour']) != (p, jour)]
    except (FileNotFoundError, ValueError): Z = []
    json.dump(Z + [{'p': p, 'jour': jour, 'emise': emise, 'g': g}], open(out, 'w', encoding='utf-8'), ensure_ascii=False)
    print('zones lues :', ', '.join(f"{ {'v':'vert','j':'jaune','o':'orange','r':'rouge'}[k]} {100*v/t:.0f} %" for k, v in n.most_common()))
