# ===== les 360 communes, une page par commune (mises en ligne le 24 décembre 2026)
import math
from shapely.geometry import Polygon,MultiPolygon,box
from shapely.ops import unary_union
_CJ=json.load(open(R+'src/communes/communes.json',encoding='utf-8')); FC=_CJ['c']; _CO=_CJ['co']; _EP=_CJ['ep']; _PS={x['s']:x for x in FC}
def _geo(d):
    P=[]
    for x,y,r in re.findall(r'M(\d+) (\d+)l([^z]*)z',d):
        x,y=int(x),int(y); q=[(x,y)]; v=[int(k) for k in re.findall(r'-?\d+',r)]
        for a,b in zip(v[::2],v[1::2]): x+=a; y+=b; q.append((x,y))
        if len(q)>2: P.append(Polygon(q).buffer(0))
    return unary_union(P)
for _x in FC: _x['g']=_geo(_x['d'])
def _pd(g,t):   # contour simplifié
    g=g.simplify(t); o=''
    for p in (g.geoms if isinstance(g,MultiPolygon) else [g]):
        if p.is_empty: continue
        q=[(round(a),round(b)) for a,b in p.exterior.coords][:-1]; o+=f'M{q[0][0]} {q[0][1]}l'+' '.join(f'{b[0]-a[0]} {b[1]-a[1]}' for a,b in zip(q,q[1:]))+'z'
    return o
_ILE=_pd(unary_union([x['g'].buffer(6) for x in FC]),16)
n_=lambda n:f'{round(n):,}'.replace(',','\u202f') if False else f'{round(n):,}'.replace(',',' ')
pc=lambda a,b:round(100*a/b) if b else 0
pl=lambda n,s,p=None:f'{n_(n)} {s if n<2 else (p or s+"s")}'
_o=sorted(FC,key=lambda x:-x['pop'][-1]); RG={x['s']:i+1 for i,x in enumerate(_o)}
A_=lambda n:('à ' if not n.startswith('Le ') else 'au ')+(n if not n.startswith('Le ') else n[3:])
D_=lambda n:'d’'+n if n[0] in 'AEIOUÉÈÎ' else 'de '+n
EQ=[('Médecin généraliste','médecin généraliste','médecins généralistes'),('Infirmier','infirmier','infirmiers'),('Chirurgien dentiste','dentiste','dentistes'),('Masseur kinésithérapeute','kinésithérapeute','kinésithérapeutes'),('Pharmacie','pharmacie','pharmacies'),('Boulangerie-pâtisserie','boulangerie','boulangeries'),('*C','épicerie ou supermarché','épiceries et supermarchés'),('Station-service','station-service','stations-service'),('*E','école','écoles'),('Collège','collège','collèges'),('*L','lycée','lycées'),('Bibliothèque','bibliothèque','bibliothèques')]
_G={'*C':('Épicerie','Supérette','Supermarché et magasin multi-commerce','Hypermarché et grand magasin'),'*E':('École maternelle','École primaire','École élémentaire'),'*L':('Lycée d’enseignement général et/ou technologique','Lycée d’enseignement professionnel','Lycée d’enseignement technique et/ou professionnel agricole')}
def _eq(x): return [(s,p,v) for k,s,p in EQ if (v:=sum(x['eq'].get(i,0) for i in _G.get(k,(k,))))]
AN9=[1936,1954,1962,1968,1975,1982,1990,1999,2006,2011,2015,2019,2025]
def _courbe(x):
    P=x['pop']; W,H=360,190; m=max(P); X=lambda a:14+(a-1936)/(2025-1936)*(W-28); Y=lambda v:H-26-(v/m)*(H-64); pt=[(X(a),Y(v)) for a,v in zip(AN9,P)]; i=P.index(m)
    L='L'.join(f'{a:.1f} {b:.1f}' for a,b in pt); et=''
    for j in sorted({0,i,12}):
        a,b=pt[j]; an='start' if j==0 else 'end' if j==12 else 'middle'
        if j==i and j not in (0,12) and (a<72 or a>W-72): an='start' if a<72 else 'end'
        if j==i or abs(b-pt[i][1])>16 or abs(a-pt[i][0])>120: et+=f'<text x="{a:.0f}" y="{b-10:.0f}" text-anchor="{an}" class="{"k" if j==12 else ""}">{n_(P[j])}</text>'
    ax=''.join(f'<text x="{X(a):.0f}" y="{H-6}" text-anchor="{q}" class="x">{a}</text>' for a,q in ((1936,'start'),(1975,'middle'),(2025,'end')))
    return f'<svg class="fcv" viewBox="0 0 {W} {H}" role="img" aria-label="Habitants de 1936 à 2025, de {n_(P[0])} à {n_(P[-1])}"><path d="M{pt[0][0]:.1f} {H-26}L{L}L{pt[-1][0]:.1f} {H-26}z" class="a"/><path d="M{L}" class="l"/>{et}{ax}</svg>'
def _carte(x):
    a,b,c,d=x['g'].bounds; r=max(c-a,d-b,420)*.92; u,v=(a+c)/2,(b+d)/2; X0,Y0,S=u-r,v-r,2*r; F=box(X0,Y0,X0+S,Y0+S); o=''; e=''; t=S/360; tx=[]
    nm=[x]+[_PS[s] for _,s in x['v']]
    for y in FC:
        if y is x or not y['g'].intersects(F): continue
        o+=f'<a href="/communes/{y["s"]}/" aria-label="{y["n"]}"><path d="{_pd(y["g"].intersection(F),t*1.1)}"/></a>'
    pris=[]
    for y in nm:
        g=y['g'].intersection(F)
        if g.is_empty: continue
        p=g.representative_point() if y is not x else y['g'].representative_point(); L=len(y['n'])*(8.6 if y is x else 7)*t; w=(p.x-L/2,p.y-9*t,p.x+L/2,p.y+9*t)
        if y is not x and (w[0]<X0+3*t or w[2]>X0+S-3*t or w[1]<Y0+4*t or w[3]>Y0+S-4*t or (w[2]>X0+S-84*t and w[3]>Y0+S-140*t) or any(w[0]<q[2] and w[2]>q[0] and w[1]<q[3] and w[3]>q[1] for q in pris)): continue
        pris.append(w); tx.append(f'<text x="{p.x:.0f}" y="{p.y+5*t:.0f}" font-size="{(16 if y is x else 13)*t:.0f}" class="{"moi" if y is x else ""}">{y["n"]}</text>')
    return f'<div class="fcm"><svg viewBox="{X0:.0f} {Y0:.0f} {S:.0f} {S:.0f}" role="group" aria-label="Carte {D_(x["n"])} et des communes voisines" style="--t:{t:.2f}">{o}<path class="moi" d="{_pd(x["g"],t*.6)}"/>{"".join(tx)}</svg><svg class="ici" viewBox="-60 -60 4603 10120" aria-hidden="true"><path d="{_ILE}"/><path class="moi" d="{_pd(x["g"],30)}"/></svg></div>'
def _pop(x):
    P=x['pop']; a,z=P[0],P[-1]; q=z/a if a else 0; t=[]
    if q>=2: t.append(f'La commune comptait {pl(a,"habitant")} en 1936. Sa population a été multipliée par {f"{q:.1f}".replace(".0","").replace(".",",")} depuis.')
    elif q>1.03: t.append(f'La commune comptait {pl(a,"habitant")} en 1936. Elle en a gagné {pc(z-a,a)} % depuis.')
    elif q<.97: t.append(f'La commune comptait {pl(a,"habitant")} en 1936. Elle en a perdu {pc(a-z,a)} % depuis.')
    else: t.append(f'La commune comptait {pl(a,"habitant")} en 1936, presque autant qu’aujourd’hui.')
    d=z-P[10]
    t.append(f'Depuis 2015, elle {"gagne" if d>0 else "perd"} {pl(abs(d),"habitant")}.' if abs(d)>=max(2,.01*P[10]) else 'Depuis 2015, elle est stable.')
    n,m=x['nd']; e='l’Insee n’y a compté ni naissance ni décès' if not n and not m else 'l’Insee y a compté '+(f'{pl(n,"naissance")} et {pl(m,"décès","décès")}' if n and m else f'{pl(m,"décès","décès")} et aucune naissance' if m else f'{pl(n,"naissance")} et aucun décès')
    return f'<p>{t[0]} {t[1]}</p><p>De 2016 à 2025, {e}.</p>'
def _prix(x):
    v=x['dv']; c=_CO['dv']; o=''; r=[]
    N={'m':('Maison','maisons'),'a':('Appartement','appartements')}
    for k in 'ma':
        if k in v: r.append((N[k][0],v[k],c[k]))
    if r:
        M=max(max(p[0],q[0]) for _,p,q in r); f='<div class="dl"><ul>'+''.join(f'<li class="on"><span>{n} {A_(x["n"])}</span><i><em style="width:{p[0]/M*100:.0f}%"></em></i><b>{n_(p[0])} €</b></li><li><span>{n} en Corse</span><i><em style="width:{q[0]/M*100:.0f}%"></em></i><b>{n_(q[0])} €</b></li>' for n,p,q in r)+'</ul></div>'
        t=' '.join(f'{"Une maison" if n=="Maison" else "Un appartement"} s’y vend {n_(p[1])} €.' for n,p,_ in r)
        return f'<p>{t} La moitié des ventes se fait au-dessus de ce prix, la moitié en dessous, hors frais.</p>'+('' if len(r)==2 else f'<p>Il y a trop peu de ventes {"d’appartements" if r[0][0]=="Maison" else "de maisons"} pour donner un prix.</p>'),f+f'<figcaption>Prix médian au mètre carré, ventes de 2021 à 2025, d’après {" et ".join(pl(p[2],"vente")+(" de maisons" if n=="Maison" else " d’appartements") for n,p,_ in r)}. Données DVF, calcul Capiscu.</figcaption>'
    e=_EP[x['ep']]['dv']; g=[(N[k][0],e[k],c[k]) for k in 'ma' if k in e]
    t='Il n’y a eu aucune vente simple' if not x['nbv'] else f'Il n’y a eu que {pl(x["nbv"],"vente")}'
    if not g: return f'<p>{t} entre 2021 et 2025, trop peu pour donner un prix.</p>',''
    M=max(max(p[0],q[0]) for _,p,q in g)
    return f'<p>{t} de maison ou d’appartement entre 2021 et 2025. C’est trop peu pour donner un prix fiable dans la commune.</p><p>Voici ceux de l’intercommunalité {x["ep"]}.</p>','<div class="dl"><ul>'+''.join(f'<li class="on"><span>{n}, {x["ep"]}</span><i><em style="width:{p[0]/M*100:.0f}%"></em></i><b>{n_(p[0])} €</b></li><li><span>{n} en Corse</span><i><em style="width:{q[0]/M*100:.0f}%"></em></i><b>{n_(q[0])} €</b></li>' for n,p,q in g)+'</ul></div><figcaption>Prix médian au mètre carré, ventes de 2021 à 2025. Données DVF, calcul Capiscu.</figcaption>'
_SP={}
for _i,_x in enumerate(COU):
    if _x['c']: _SP.setdefault(_x['c'],[]).append((_i,_x))
def _sport(x):   # les compétitions de 2027 dans la commune
    L=_SP.get(x['s'],[])
    if not L: return ''
    return f'<div class="tx fcs"><h2>Le sport {A_(x["n"])} en 2027</h2><ul>'+''.join(f'<li><a href="/sport/#co{i}"><b>{c["n"]}</b><span>{c["q"][0].upper()+c["q"][1:]}{"" if c["ok"] else ", date à confirmer"}</span></a></li>' for i,c in L[:5])+'</ul>'+(f'<p class="s"><a href="/sport/" style="color:inherit">Voir les {len(L)} compétitions sur la carte</a></p>' if len(L)>5 else '')+'</div>'
_FC={}
for _i,_x in enumerate(FT_):
    if _x['c']: _FC.setdefault(_x['c'],[]).append((_i,_x))
def _fetes(x):   # les fêtes catholiques de 2027 dans la commune
    L=_FC.get(x['s'],[])
    if not L: return ''
    return f'<div class="tx fcs"><h2>Les fêtes catholiques {A_(x["n"])} en 2027</h2><ul>'+''.join(f'<li><a href="/fetes-catholiques/#co{i}"><b>{c["n"]}</b><span>{c["q"][0].upper()+c["q"][1:]}{"" if c["ok"] else ", à confirmer"}</span></a></li>' for i,c in L[:5])+'</ul>'+(f'<p class="s"><a href="/fetes-catholiques/" style="color:inherit">Voir les {len(L)} fêtes sur la carte</a></p>' if len(L)>5 else '')+'</div>'
def _rang(r):
    a,m=(r,'plus') if r<=250 else (361-r,'moins')
    return f'Commune la {m} peuplée de Corse' if a==1 else f'{a}e commune la {m} peuplée de Corse sur 360'
def _hist(x): return ''   # l'histoire du village, remplacée par attente/histoire/histoire.py quand elle est activée
def FICHE(x):
    P=x['pop']; m,s,v=x['log']; T=m+s+v; ag=x['age']; ta=sum(ag); q=_eq(x); pr=_prix(x)
    ages='' if P[-1]<100 or ta<100 else PARTS('L’âge des habitants',[('Moins de 25 ans',f'{pc(ag[0],ta)} %',ag[0],'zp4'),('De 25 à 64 ans',f'{pc(ag[1],ta)} %',ag[1],'zp2'),('65 ans et plus',f'{pc(ag[2],ta)} %',ag[2],'zp1')])+f'<figcaption>En Corse, 24 % des habitants ont moins de 25 ans et 25 % ont 65 ans ou plus. Insee, 2023.</figcaption>'
    lo=PARTS('Les logements',[(n,n_(k),k,c) for n,k,c in (('Habités à l’année',m,'zp4'),('Résidences secondaires',s,'zp1'),('Vides',v,'zp5')) if k])+'<figcaption>Insee, recensement de 2023. Les chiffres des petites communes sont arrondis.</figcaption>'
    rv=f'<p>La moitié des habitants vit avec moins de {n_(x["rev"])} € par an, contre {n_(_CO["rev"])} € en Corse.'+(f' Le taux de pauvreté est de {x["pv"]:.0f} %, contre {_CO["pv"]:.0f} % dans l’île.' if x['pv'] else '')+'</p>' if x['rev'] else '<p>L’Insee ne publie pas le revenu médian de cette commune, trop peu peuplée.</p>'
    eq_=f'<ul class="fce">{"".join(f"<li><b>{n_(k)}</b>{a if k<2 else b}</li>" for a,b,k in q)}</ul><p class="s">Insee, équipements recensés en 2025.</p>' if q else '<p>L’Insee n’y recense ni commerce alimentaire, ni école, ni professionnel de santé.</p>'
    ps=pc(s,T); cmp_='plus que la moyenne corse' if ps>38 else 'moins que la moyenne corse' if ps<35 else 'comme la moyenne corse'
    return fr(f'''<article class="art vx sv fc"><div class="tx te fct"><div><a class="ret" href="/communes/">Les 360 communes</a><h1>{x["n"]}</h1>{f'<p class="fcc">{x["co"]} en corse</p>' if x["co"] else ''}
<p class="fcn"><b>{n_(P[-1])}</b>habitants en 2025</p><p class="chapo">{_rang(RG[x["s"]])}, dans l’intercommunalité {x["ep"]}. Sa surface est de {str(x["km"]).replace(".",",").replace(",0","")} km².</p></div>{_carte(x)}</div>{_hist(x)}
<div class="tx bl"><div class="ba"><h2>La population depuis 1936</h2>{_pop(x)}</div><figure>{_courbe(x)}{ages}</figure></div>
<div class="tx bl"><div class="ba"><h2>{ps} % de résidences secondaires</h2><p>C’est {cmp_}, qui est de 37 %. En 1968, l’Insee {"en comptait "+n_(x["l68"]) if x["l68"] else "n’en comptait aucune"}, et {n_(s)} aujourd’hui.</p>
<p>Dans l’intercommunalité {x["ep"]}, {str(x["mt"]).replace(".",",")} % des logements ont été proposés en location de vacances en 2025.</p></div><figure>{lo}</figure></div>
<div class="tx bl"><div class="ba"><h2>Le prix des logements</h2>{pr[0]}</div><figure>{pr[1]}</figure></div>
{_argent(x)}
<div class="tx du"><div><h2>Les revenus</h2>{rv}</div><div><h2>Sur place</h2>{eq_}</div></div>
{_sport(x)}
{_fetes(x)}
<div class="tx fcf"><h2>Autour {D_(x["n"]) if not x["n"].startswith("Le ") else "du "+x["n"][3:]}</h2><p class="lv">{" ".join(f'<a href="/communes/{b}/">{a}</a>' for a,b in x["v"])}</p>
<p class="bt" style="margin-top:28px"><a class="go" href="/meteo/{x["s"]}/">La météo {A_(x["n"])}</a><a class="go b" href="/communes/">Une autre commune</a></p>
<p class="s" style="margin-top:28px">Insee, données DVF de la Direction générale des finances publiques, Agence d’urbanisme de la Corse, IGN. Comptes de la mairie, OFGL.{" Nom corse, Wikidata et OpenStreetMap." if x["co"] else ""} Données récupérées le 23 décembre 2026. Une erreur ? Écris à <a href="https://www.instagram.com/capiscu.corsica/">Capiscu sur Instagram</a>.</p></div></article>''')
_RAM=['#1C5C66','#2E7F8C','#5FAFBC','#B9DDE3','#FF9C8F','#FF6B5A']; _SE=[15,30,45,60,75]
_ps=lambda x:100*x['log'][1]/max(1,sum(x['log'])); _cl=lambda v:next((i for i,s in enumerate(_SE) if v<s),5)
_AZ={}
for _x in sorted(FC,key=lambda x:_sl(x['n'])): _AZ.setdefault(_sl(_x['n'])[0].upper(),[]).append(_x)
HUB=fr(f'''<section class="pg fch"><div class="w"><div class="fcx"><div><h1>Les 360 communes de Corse</h1><p class="ac">Choisis ton village. Sa population depuis 1936, ses maisons, leurs prix, ses revenus, ses commerces et les comptes de sa mairie.</p>
<p><a href="/argent-des-mairies/" style="color:inherit">Voir l’argent des 360 mairies</a></p>
<div class="ch">{CHAMP%' aria-label="Cherche ta commune"'}</div>
<h2 class="vh">Les plus peuplées</h2><p class="lv">{" ".join(f'<a href="/communes/{x["s"]}/">{x["n"]}</a>' for x in _o[:14])}</p>
<h2 class="vh">Les plus petites</h2><p class="lv">{" ".join(f'<a href="/communes/{x["s"]}/">{x["n"]}</a>' for x in _o[:-9:-1])}</p></div>
<figure class="fcg"><h2>La part de résidences secondaires</h2><svg viewBox="-40 -40 4563 10080" role="group" aria-label="Carte des 360 communes, chacune est un lien">{"".join(f'<a href="/communes/{x["s"]}/"><title>{x["n"]}, {_ps(x):.0f} %</title><path d="{_pd(x["g"],14)}" fill="{_RAM[_cl(_ps(x))]}"/></a>' for x in FC)}</svg>
<p class="fcl">{"".join(f'<span><i style="background:{c}"></i>{t}</span>' for c,t in zip(_RAM,("moins de 15 %","15 à 30 %","30 à 45 %","45 à 60 %","60 à 75 %","plus de 75 %")))}</p><figcaption>Insee, recensement de 2023. Contours IGN. Touche une commune pour l’ouvrir.</figcaption></figure></div>
<details class="faq"><summary>La liste de A à Z</summary><div class="faz">{"".join(f'<div><b>{l}</b><p>{" ".join(f"""<a href="/communes/{x["s"]}/">{x["n"]}</a>""" for x in L)}</p></div>' for l,L in _AZ.items())}</div></details></div></section>''')
CSS_COMM='''
.fcs{margin-top:60px}.fcs ul{margin:6px 0 0;padding:0}.fcs li{list-style:none;border-top:1px solid rgba(163,211,218,.28)}.fcs li:last-child{border-bottom:1px solid rgba(163,211,218,.28)}.fcs li a{display:grid;gap:2px;padding:13px 0;color:#fff;text-decoration:none}.fcs b{font-size:19px;font-weight:700;letter-spacing:-.02em}.fcs span{color:var(--b);font-size:16px}.fcs a:hover b{text-decoration:underline;text-underline-offset:4px}.fcs .s{margin-top:14px}.faq{margin-top:52px}.faq summary{font-size:clamp(25px,6.6vw,32px);font-weight:800;letter-spacing:-.03em;cursor:pointer}
.fc .te{padding-top:26px}.fc .ret,.fcf .lv a{color:#fff}.fcc{margin-top:6px!important;color:var(--b);font-weight:600;font-size:20px}.fcn{margin-top:20px!important;font-weight:700;font-size:20px}.fcn b{display:block;font-size:clamp(64px,19vw,112px);line-height:.95;letter-spacing:-.06em;font-weight:800;color:var(--k);font-variant-numeric:tabular-nums}.fc .chapo{margin-top:14px!important}
.fcm{position:relative;margin-top:28px}.fcm svg{display:block;width:100%;height:auto;border-radius:8px}.fcm>svg:first-child path{fill:#195a63;stroke:#0A3439;stroke-width:calc(var(--t)*1.6px)}.fcm>svg:first-child a:hover path,.fcm>svg:first-child a:focus path{fill:#2E7F8C}.fcm>svg:first-child path.moi{fill:var(--k);pointer-events:none}.fcm text{fill:#CDE7EA;font-weight:600;text-anchor:middle;pointer-events:none;paint-order:stroke;stroke:#0A3439;stroke-width:calc(var(--t)*3px);stroke-linejoin:round}.fcm text.moi{fill:#fff;font-weight:800}
.fcm .ici{position:absolute;right:10px;bottom:10px;width:54px;border-radius:0;filter:drop-shadow(0 0 5px #0A3439)}.ici path{fill:#CDE7EA}.ici path.moi{fill:var(--k);stroke:var(--k);stroke-width:190}
.fcv{display:block;width:100%;height:auto;margin-bottom:30px;overflow:visible}.fcv .a{fill:rgba(163,211,218,.2)}.fcv .l{fill:none;stroke:var(--k);stroke-width:3;stroke-linejoin:round;stroke-linecap:round}.fcv text{fill:#fff;font-size:17px;font-weight:700}.fcv .k{fill:var(--k)}.fcv .x{font-size:14px;font-weight:500;fill:var(--e)}
.fce{margin:6px 0 14px;padding:0}.fce li{list-style:none;display:flex;gap:12px;align-items:baseline;padding:9px 0;border-top:1px solid rgba(163,211,218,.28)}.fce li:last-child{border-bottom:1px solid rgba(163,211,218,.28)}.fce b{min-width:2.4em;font-weight:800;font-size:20px;color:var(--k)}
.fcf{padding-bottom:64px}.fc .lv,.fch .lv{line-height:2.1}.fch .lv a,.fc .lv a{margin-right:14px;white-space:nowrap}.fch .ch{margin:26px 0 34px}.fch .vh{margin:26px 0 8px}.fcg{margin:44px 0 0}.fcg h2{font-size:26px}.fcg svg{display:block;width:100%;max-width:430px;margin:14px auto 0}.fcg path{stroke:#0A3439;stroke-width:9}.fcg a:hover path,.fcg a:focus path{stroke:#fff;stroke-width:34}
.fcl{display:flex;flex-wrap:wrap;gap:8px 18px;margin-top:20px;font-size:15px}.fcl i{display:inline-block;width:14px;height:14px;border-radius:4px;margin-right:7px;vertical-align:-1px}.fcg figcaption{margin-top:12px;font-size:14px;color:var(--e)}
.faz{margin-top:20px}.faz>div{display:grid;grid-template-columns:44px 1fr;padding:14px 0;border-top:1px solid rgba(163,211,218,.28)}.faz b{font-size:26px;font-weight:800;color:var(--k);line-height:1.3}.faz p{line-height:2.1}.faz a{color:#fff;margin-right:16px;white-space:nowrap;text-underline-offset:5px;text-decoration-color:rgba(163,211,218,.5)}
.fch .ac{margin-top:14px}@media(min-width:960px){footer .w{display:flex!important;align-items:flex-end;justify-content:space-between;gap:0 70px}footer .w>div{flex:0 0 auto}footer .w>div .rs{flex-wrap:nowrap;width:max-content}footer .w>nav{flex:0 1 auto;min-width:0;flex-wrap:wrap;justify-content:flex-end}.fc .bl .dl li{grid-template-columns:minmax(0,300px) 1fr 76px!important}.fcs ul{display:grid;grid-template-columns:1fr 1fr;gap:0 80px}.fcs li:last-child{border-bottom:0}.fct{display:grid!important;grid-template-columns:minmax(0,1fr) 470px;gap:0 90px;align-items:start}.fcm{margin-top:8px}.fcm .ici{width:74px;right:14px;bottom:14px}.fcv{max-width:640px}.fcv text{font-size:13px}.fcv .x{font-size:10.500px}.fcx{display:grid;grid-template-columns:minmax(0,1fr) 420px;gap:0 90px;align-items:start}.fcg{margin:0}.fcg svg{max-width:none;width:min(100%,calc((100vh - 330px)*.4527));min-width:250px}.fcn b{font-size:104px}}
'''
