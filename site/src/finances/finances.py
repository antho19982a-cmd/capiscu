# ===== l'argent des mairies (aperçu seulement, avec FINANCES=1, tant qu'Anthony n'a pas validé)
import statistics as _st
_AF=json.load(open(R+'src/finances/finances.json')); _AY=list(range(2018,2026))
_pf=lambda x,k,i=7:(_AF[x['c']][k][i] or 0)/_AF[x['c']]['h'][i]
_md={k:_st.median(_pf(x,k) for x in FC) for k in('dep','det')}; _tf=lambda x,y='2025':_AF[x['c']].get('tfb',{}).get(y)
_mt=_st.median(_tf(x) for x in FC if _tf(x))
def _eu(v):   # une somme lisible
    a=abs(v)
    if a>=1e6: return f'{v/1e6:.1f}'.replace('.0','').replace('.',',')+(' million d’euros' if a<2e6 else ' millions d’euros')
    return n_(round(v,-3) if a>=1e4 else v)+' €'
def _dette(x):   # courbe de la dette
    P=[v or 0 for v in _AF[x['c']]['det']]; W,H=360,180; m=max(P); X=lambda i:14+i/7*(W-28); Y=lambda v:H-26-(v/m)*(H-66); pt=[(X(i),Y(v)) for i,v in enumerate(P)]
    L='L'.join(f'{a:.1f} {b:.1f}' for a,b in pt); k=(lambda v:f'{v/1e6:.1f}'.replace('.0','').replace('.',',')+' M€') if m>=1e6 else (lambda v:n_(round(v,-3))+' €'); et=''
    for j,an in((0,'start'),(7,'end')): et+=f'<text x="{pt[j][0]:.0f}" y="{pt[j][1]-(10 if j or P[1]<=P[0]*1.02 else 17):.0f}" text-anchor="{an}" class="{"k" if j else ""}">{k(P[j])}</text>'
    ax=''.join(f'<text x="{X(i):.0f}" y="{H-6}" text-anchor="{q}" class="x">{2018+i}</text>' for i,q in((0,'start'),(7,'end')))
    return f'<h3 class="arh">La dette</h3><svg class="fcv" viewBox="0 0 {W} {H}" role="img" aria-label="Dette de 2018 à 2025, de {k(P[0])} à {k(P[-1])}"><path d="M{pt[0][0]:.1f} {H-26}L{L}L{pt[-1][0]:.1f} {H-26}z" class="a"/><path d="M{L}" class="l"/>{et}{ax}</svg>'
def _argent(x):
    f=_AF[x['c']]; g=lambda k,i=7:f[k][i] or 0; h=f['h'][7]; d=_pf(x,'dep'); D=g('det'); D0=g('det',0); t=[]
    t.append(f'<p>En 2025, elle a dépensé {_eu(g("dep"))}, travaux compris. La moitié des mairies corses dépense moins de {n_(_md["dep"])} € par habitant.</p>')
    if d>_md['dep']*1.3 and h<250: t.append('<p>Dans un petit village, un seul chantier suffit à faire grimper ce chiffre.</p>')
    elif d>_md['dep']*1.1 and _ps(x)>45: t.append('<p>Ce chiffre est calculé avec les habitants à l’année. La mairie entretient aussi les routes et les réseaux pour les vacanciers.</p>')
    if D<1000: t.append('<p>Elle n’a pas de dette.</p>' if D0<1000 else f'<p>Elle n’a plus de dette. Elle devait {_eu(D0)} fin 2018.</p>')
    else:
        q=D/D0 if D0>1000 else 0
        e=('C’est une dette récente, elle n’en avait pas en 2018.' if not q else f'Cette dette a été multipliée par {f"{q:.1f}".replace(".0","").replace(".",",")} depuis 2018.' if q>=2 else f'C’est {pc(D-D0,D0)} % de plus qu’en 2018.' if q>1.03 else f'C’est {pc(D0-D,D0)} % de moins qu’en 2018.' if q<.97 else 'C’est presque autant qu’en 2018.')
        t.append(f'<p>Elle doit {_eu(D)}, soit {n_(D/h)} € par habitant. {e}</p>')
    if _tf(x): t.append(f'<p>La taxe foncière sur les logements y est de {f"{_tf(x):.1f}".replace(".0","").replace(".",",")} %, avec la part de l’intercommunalité. {"C’est juste au milieu du classement corse." if abs(_tf(x)-_mt)<.1 else f"Dans la moitié des communes corses, elle est sous {_mt:.1f} %.".replace(".1 %",",1 %")}</p>')
    P=[('Les salaires',g('per'),'zp4'),('Les travaux et les achats de matériel',g('equ'),'zp1'),('Le quotidien, énergie, entretien, fournitures',g('ach'),'zp2'),('Les aides et les participations',g('itv'),'zp3'),('Le remboursement des emprunts',g('ann'),'zp5')]
    r=g('dep')-sum(v for _,v,_ in P); P=[p for p in P if p[1]/h>=1]
    if r/h>=1: P.append(('Le reste',r,'zpr'))
    P.sort(key=lambda p:(p[0]=='Le reste',-p[1]))
    return f'<div class="tx bl" id="argent"><div class="ba"><h2>La mairie dépense {n_(d)} € par habitant</h2>{"".join(t)}</div><figure>{PARTS("Où va l’argent, par habitant",[(n,n_(v/h)+" €",v,c) for n,v,c in P])}{_dette(x) if max(v or 0 for v in f["det"])>1000 else ""}<figcaption>Comptes de 2025, budget principal et budgets annexes, comme l’eau ou les ports. OFGL et Direction générale des finances publiques, calcul Capiscu.</figcaption></figure></div>'
# --- la page d'ensemble
_S=lambda k,i=7:sum(_AF[x['c']][k][i] or 0 for x in FC); _PV=next(x for x in FC if x['s']=='porto-vecchio')
_hd=_S('det')-_S('det',0); _part=(_AF[_PV['c']]['det'][7]-_AF[_PV['c']]['det'][0])/_hd
_AR={'dep':([1500,2000,2800,4000,6000],'moins de 1 500 €|1 500 à 2 000 €|2 000 à 2 800 €|2 800 à 4 000 €|4 000 à 6 000 €|plus de 6 000 €'),'det':([1,400,1000,2000,5000],'aucune dette|moins de 400 €|400 à 1 000 €|1 000 à 2 000 €|2 000 à 5 000 €|plus de 5 000 €'),'tfb':([21,24,27,31,37],'moins de 21 %|21 à 24 %|24 à 27 %|27 à 31 %|31 à 37 %|plus de 37 %')}
_vl=lambda x,k:_tf(x) or 0 if k=='tfb' else _pf(x,k); _cq=lambda x,k:next((i for i,s in enumerate(_AR[k][0]) if _vl(x,k)<s),5)
_tx=lambda x,k:f'{_vl(x,k):.1f}'.replace('.',',')+' %' if k=='tfb' else n_(_vl(x,k))+' €'
def _cl10(k,sens=-1,mini=1000):
    L=sorted((x for x in FC if _AF[x['c']]['h'][7]>=mini),key=lambda x:sens*_vl(x,k))[:8]; M=max(_vl(x,k) for x in L)
    return '<div class="dl"><ul>'+''.join(f'<li class="on"><span><a href="/communes/{x["s"]}/#argent">{x["n"]}</a></span><i><em style="width:{_vl(x,k)/M*100:.0f}%"></em></i><b>{_tx(x,k)}</b></li>' for x in L)+'</ul></div>'
_n1000=sum(_AF[x['c']]['h'][7]>=1000 for x in FC); _sans=sum((_AF[x['c']]['det'][7] or 0)<1000 for x in FC)
_ENS={'c':'ENS'}; _AF['ENS']={'det':[_S('det',i) for i in range(8)]}
ARGENT=fr(f'''<section class="pg fch arg"><div class="w"><div class="fcx"><div><h1>L’argent des mairies corses</h1><p class="ac">En 2025, les 360 mairies ont dépensé {n_(_S("dep")/1e6)} millions d’euros. Regarde ce que fait la tienne.</p>
<div class="ch">{CHAMP%' aria-label="Cherche ta commune"'}</div>
<h2 class="vh">Porto-Vecchio porte la moitié de la hausse de la dette</h2><p>Ensemble, les mairies devaient {n_(_S("det",0)/1e6)} millions d’euros fin 2018. Elles en doivent {n_(_S("det")/1e6)} fin 2025, soit {pc(_hd,_S("det",0))} % de plus.</p><p>Sur ces {n_(_hd/1e6)} millions de hausse, {n_((_AF[_PV["c"]]["det"][7]-_AF[_PV["c"]]["det"][0])/1e6)} viennent de Porto-Vecchio. Sa dette est passée de 21 à {n_(_AF[_PV["c"]]["det"][7]/1e6)} millions d’euros. En 2025, la commune a mis {n_(_AF[_PV["c"]]["equ"][7]/1e6)} millions dans ses travaux et ses équipements.</p>{_dette(_ENS).replace("La dette","La dette des 360 mairies")}</div>
<figure class="fcg"><div class="arb" role="group" aria-label="Choisir la carte"><button type="button" data-k="0" aria-pressed="true">Les dépenses</button><button type="button" data-k="1" aria-pressed="false">La dette</button><button type="button" data-k="2" aria-pressed="false">La taxe foncière</button></div>
<svg id="arc" viewBox="-40 -40 4563 10080" role="group" aria-label="Carte des 360 communes, chacune est un lien">{"".join(f'<a href="/communes/{x["s"]}/#argent" data-t="{x["n"]}|{_tx(x,"dep")}|{_tx(x,"det")}|{_tx(x,"tfb")}"><title>{x["n"]}</title><path d="{_pd(x["g"],14)}" data-c="{_cq(x,"dep")}{_cq(x,"det")}{_cq(x,"tfb")}" fill="{_RAM[_cq(x,"dep")]}"/></a>' for x in FC)}</svg>
<p class="fcl" id="arl">{"".join(f'<span><i style="background:{c}"></i><em>{t}</em></span>' for c,t in zip(_RAM,_AR["dep"][1].split("|")))}</p><figcaption id="arf">Dépenses de 2025 par habitant, travaux compris. Touche une commune pour l’ouvrir.</figcaption></figure></div>
<div class="tx bl arz"><div class="ba"><h2>Les plus endettées</h2><p>Le classement ne garde que les {_n1000} communes de plus de 1 000 habitants. Dans un village de 20 habitants, un petit emprunt suffit à donner un chiffre énorme.</p><p>À l’inverse, {_sans} mairies n’ont aucune dette.</p></div><figure>{_cl10("det")}<figcaption>Dette par habitant, fin 2025.</figcaption></figure></div>
<div class="tx bl arz"><div class="ba"><h2>La taxe foncière la plus forte</h2><p>C’est le taux payé par les propriétaires de logements, avec la part de l’intercommunalité. L’impôt dépend aussi de la valeur du logement fixée par l’État.</p></div><figure>{_cl10("tfb")}<figcaption>Taux de 2025, communes de plus de 1 000 habitants.</figcaption></figure></div>
<p class="s" style="margin:44px 0 64px">Comptes des communes 2018 à 2025, budgets principaux et annexes, Observatoire des finances et de la gestion publique locales (OFGL), d’après la Direction générale des finances publiques. Taux de taxe foncière, Direction générale des finances publiques. Calculs Capiscu, données récupérées le 24 décembre 2026.</p></div></section>''')
ARGJS="(()=>{const L="+json.dumps([_AR[k][1].split('|') for k in('dep','det','tfb')],ensure_ascii=False)+",C="+json.dumps(_RAM)+",F=['Dépenses de 2025 par habitant, travaux compris.','Dette par habitant, fin 2025.','Taux de taxe foncière de 2025, part de l’intercommunalité comprise.'],B=[...document.querySelectorAll('.arb button')],f=document.getElementById('arf');B.forEach(b=>b.addEventListener('click',()=>{const k=+b.dataset.k;B.forEach(x=>x.setAttribute('aria-pressed',x===b));document.querySelectorAll('#arc a').forEach(a=>{const p=a.querySelector('path'),t=a.dataset.t.split('|');p.setAttribute('fill',C[p.dataset.c[k]]);a.querySelector('title').textContent=t[0]+', '+t[k+1]});document.querySelectorAll('#arl em').forEach((e,i)=>e.textContent=L[k][i]);f.textContent=F[k]+' Touche une commune pour l’ouvrir.'}))})();"
CSS_ARG='''
.arh{font-size:20px;margin:34px 0 6px}.bp .zpr,.pa li .zpr{background:#F3EDE0}.arg .vh{font-size:clamp(25px,6.6vw,32px)!important;letter-spacing:-.03em;margin:34px 0 10px!important}.arg .vh+p{margin-bottom:10px}.arb{display:flex;flex-wrap:wrap;gap:4px 22px}.arb button{font:inherit;font-weight:700;font-size:18px;color:var(--b);background:none;border:0;border-bottom:3px solid transparent;padding:8px 0;cursor:pointer}.arb button[aria-pressed=true]{color:#fff;border-color:var(--k)}.fcl em{font-style:normal}.arz{padding-left:0!important;padding-right:0!important;margin-top:64px!important}.arz .ba h2{margin-bottom:12px}.arz .ba p+p{margin-top:12px}#argent{scroll-margin-top:90px}@media(max-width:959px){.arb{gap:4px 16px}.arb button{font-size:16px}}.arg .dl a{color:#fff}
'''
