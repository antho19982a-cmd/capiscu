import sys,json,math
sys.path[:0]=['/home/claude/peuple','/home/claude/villages']
from data import *
g6=open('/home/claude/posts/gen6.py',encoding='utf-8').read(); exec(g6[:g6.index('p2=doc(')].replace('it=lambda','_it=lambda'))
gi=open('/home/claude/villages/img.py',encoding='utf-8').read(); exec(gi[gi.index("g=json.load"):gi.index('def ctr')].replace('T=lambda p:','PT=lambda p:').replace('T(p)','PT(p)'))
from pop25 import P
Q19={v[2]:v[1] for v in json.load(open('/home/claude/villages/data.json')).values()}
G='#1D5661'; E='#A3D3DA'
top=lambda c,k=None:f'<div class="a" style="left:72px;top:72px">{wm2(56,c,k) if k else wm2(56,c)}</div>'
HH=lambda t,y,s,c:f'<h1 class="a" style="left:72px;top:{y}px;font-size:{s}px;line-height:1.02;font-weight:700;letter-spacing:-.04em;color:{c};white-space:nowrap">{t}</h1>'
QQ=lambda t,y,s,w,c,x=76:f'<p class="a" style="left:{x}px;top:{y}px;font-size:{s}px;line-height:1.28;font-weight:{w};letter-spacing:-.012em;color:{c};white-space:nowrap">{t}</p>'
SO=lambda t,c:f'<p class="a" style="left:76px;bottom:62px;font-size:26px;line-height:1.35;font-weight:500;color:{c}">{t}</p>'
def tx(x,y,t,s=30,w=500,c=W,a='start'): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{s}" font-weight="{w}" fill="{c}" text-anchor="{a}" letter-spacing="-.01em">{t}</text>'
pl=lambda pts:'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)
dot=lambda x,y,c,s=N,r=13:f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{s}" stroke-width="5"/>'
svg=lambda x:f'<svg class="a" style="left:0;top:0" width="1080" height="1350" viewBox="0 0 1080 1350" font-family="Figtree">{x}</svg>'
# 1 couverture
import base64
B64=lambda n:'data:image/jpeg;base64,'+base64.b64encode(open('/home/claude/photos/'+n,'rb').read()).decode()
PIL_=lambda t,y:f'<span class="a" style="left:40px;top:{y}px;background:#fff;color:{N};font-size:34px;line-height:1;font-weight:700;letter-spacing:-.015em;padding:13px 20px 15px;border-radius:12px">{t}</span>'
SP=lambda t,c:SO(t,c).replace('bottom:62px','bottom:34px').replace('font-size:26px','font-size:24px')
p1=doc(N,W,f'<img class="a" src="{B64("mariage.jpg")}" style="left:0;top:664px;width:1080px;height:621px;object-fit:cover;filter:contrast(1.08) brightness(.94)">'+top(W)+HH('Le peuple<br>corse peut-il<br>disparaître ?',172,152,W)+PIL_('Mariage corse, début du XXe siècle',1202)+SP('Carte postale LL, domaine public. Wikimedia Commons.',E).replace('bottom:34px','bottom:17px'))
# 2 naissances / deces
X=lambda a:186+(a-1975)/50*700; Y=lambda v:1130-(v-2000)/2000*620
ax=''.join(f'<line x1="186" x2="886" y1="{Y(v):.0f}" y2="{Y(v):.0f}" stroke="{G}" stroke-width="2"/>'+tx(162,Y(v)+10,f'{v:,}'.replace(',',' '),28,500,E,'end') for v in (2000,2500,3000,3500))+''.join(tx(X(a),1176,a,28,500,E,'start' if a==1975 else 'middle') for a in (1975,1985,1995,2005,2013,2025))
n=[(X(1975+i),Y(v)) for i,v in enumerate(N75)]; d=[(X(1975+i),Y(v)) for i,v in enumerate(D75)]
ar=pl(d[38:]+n[38:][::-1])+'Z'
p2=doc(N,W,top(W)+HH('Depuis 2013, plus de<br>décès que de naissances',172,88,W)+svg(ax+f'<path d="{ar}" fill="{E}" fill-opacity=".14"/><line x1="{X(2013):.0f}" x2="{X(2013):.0f}" y1="{Y(3650):.0f}" y2="1130" stroke="{E}" stroke-width="3" stroke-dasharray="10 8"/><path d="{pl(d)}" fill="none" stroke="{E}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="{pl(n)}" fill="none" stroke="{K}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'+dot(*d[-1],E)+dot(*n[-1],K)+tx(908,d[-1][1]-2,'3 500',38,700)+tx(908,d[-1][1]+34,'décès',30)+tx(908,n[-1][1]-2,'2 300',38,700)+tx(908,n[-1][1]+34,'naissances',28))+SO('Corse, par an, de 1975 à 2025 (2025 provisoire).<br>L’échelle commence à 2 000. Source : Insee.',E))
# 3 population
X=lambda a:206+(a-1975)/95*670; Y=lambda v:1120-v/500000*620
ax=''.join(f'<line x1="206" x2="876" y1="{Y(v):.0f}" y2="{Y(v):.0f}" stroke="{G}" stroke-width="2"/>'+tx(182,Y(v)+10,f'{v:,}'.replace(',',' ') if v else '0',28,500,E,'end') for v in (0,100000,200000,300000,400000,500000))+''.join(tx(X(a),1166,a,28,500,E,'start' if a==1975 else 'middle') for a in (1975,2000,2025,2050,2070))
o=[(X(1975+i),Y(v)) for i,v in enumerate(OBS)]+[(X(2023),Y(355484))]
S_=lambda m:[(X(a),Y(v)) for a,v in m.items()]
p3=doc(N,W,top(W)+HH('En 2070 :<br>410 000 habitants ?',172,104,W)+svg(ax+f'<path d="{pl(S_(HAU)+S_(BAS)[::-1])}Z" fill="{E}" fill-opacity=".16"/><path d="{pl(o)}" fill="none" stroke="{W}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/><path d="{pl(S_(CEN))}" fill="none" stroke="{K}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="2 15"/>'+dot(X(1975),Y(226991),W)+dot(X(2023),Y(355484),W)+dot(X(2070),Y(410003),K)+tx(X(1975)-4,Y(226991)-52,'227 000',34,700)+tx(X(2023)-14,Y(355484)-60,'355 000',34,700,W,'end')+tx(X(2023)-14,Y(355484)-26,'en 2023',26,500,W,'end')+tx(898,Y(410003)+12,'410 000',36,700)+tx(898,Y(485343)+10,'485 000',27,500,E)+tx(898,Y(340927)+10,'341 000',27,500,E))+SO('Habitants, puis projections (scénario central, haut et bas).<br>Cette hausse ne tient qu’aux arrivées. Source : Insee, novembre 2026.',E))
# 4 carte
up=sum(P[c]>Q19[c] for c in P); dn=sum(P[c]<Q19[c] for c in P); eq=360-up-dn; print(up,dn,eq)
m,z=carte(960,lambda c:K if P[c]<Q19[c] else ('#2F6F7A' if P[c]>Q19[c] else '#55757A'),N,2)
mx=1080-60-W0*z; my=330
def cc(c):
    a=max(F[c],key=len); return mx+(sum(p[0] for p in a)/len(a)-x0)*z+2,my+(sum(p[1] for p in a)/len(a)-y0)*z+2
sw=lambda c,n,t:f'<div style="display:flex;gap:20px;margin-bottom:26px"><span style="flex:none;width:34px;height:34px;border-radius:9px;background:{c};margin-top:14px"></span><p style="font-size:34px;line-height:1.2;font-weight:500"><b style="display:block;font-size:62px;line-height:1;font-weight:700;letter-spacing:-.03em">{n}</b>{t}</p></div>'
p4=doc(N,W,f'<div class="a" style="left:{mx:.0f}px;top:{my}px">{m}</div>'+top(W)+HH('Mais quatre communes<br>sur dix perdent des habitants',172,72,W)+f'<div class="a" style="left:76px;top:590px;width:330px">{sw(K,dn,"communes<br>en baisse")}{sw("#2F6F7A",up,"communes<br>en hausse")}{sw("#55757A",eq,"stables")}</div>'+SO('Entre 2019 et 2025.<br>Source : Insee.',E))
# 5 nes ailleurs
bar=lambda n,v,c,b:f'<div style="margin-top:22px"><div style="display:flex;justify-content:space-between;font-size:36px;line-height:1.2;font-weight:{b}"><span>{n}</span><b style="font-weight:700">{v} %</b></div><div style="height:24px;margin-top:8px;background:#fff;border-radius:0 6px 6px 0"><div style="height:24px;width:{v}%;background:{c};border-radius:0 6px 6px 0"></div></div></div>'
p5=doc(B,N,top(N)+HH('45 % des habitants<br>sont nés ailleurs',172,102,N)+QQ('Sept sur dix viennent d’une autre région française.<br>En dix ans, cette part a pris 0,9 point.',414,40,500,N)+f'<div class="a" style="left:76px;right:76px;top:548px">{bar("Provence-Alpes-Côte d’Azur",48,"#5F9DA8",500)}{bar("Corse",45,K,700)}{bar("Occitanie",45,"#5F9DA8",500)}{bar("Île-de-France",44,"#5F9DA8",500)}</div>'+QQ('Et un natif de Corse sur cinq<br>vit ailleurs en France.',1030,52,700,N)+SO('Part des habitants nés hors de leur région, 2023. Source : Insee.',N))
# 6 langue
col=lambda x,v,c,l:f'<rect x="{x}" y="{1080-v*5.2:.0f}" width="250" height="{v*5.2:.0f}" fill="{c}"/>'+tx(x+125,1080-v*5.2-26,f'{v} %',92,700,W,'middle')+tx(x+125,1134,l,38,600,W,'middle')
import base64
B64=lambda n:'data:image/jpeg;base64,'+base64.b64encode(open('/home/claude/photos/'+n,'rb').read()).decode()
PIL_=lambda t,y:f'<span class="a" style="left:40px;top:{y}px;background:#fff;color:{N};font-size:34px;line-height:1;font-weight:700;letter-spacing:-.015em;padding:13px 20px 15px;border-radius:12px">{t}</span>'
SP=lambda t,c:SO(t,c).replace('bottom:62px','bottom:34px').replace('font-size:26px','font-size:24px')
bar2=lambda n,v,c:f'<div style="margin-top:24px"><div style="display:flex;justify-content:space-between;align-items:baseline;font-size:42px;line-height:1.1;font-weight:600"><span>{n}</span><b style="font-size:58px;font-weight:700;letter-spacing:-.03em">{v} %</b></div><div style="height:26px;margin-top:8px;background:{G};border-radius:0 6px 6px 0"><div style="height:26px;width:{v}%;background:{c};border-radius:0 6px 6px 0"></div></div></div>'
p6=doc(N,W,f'<img class="a" src="{B64("panneau.jpg")}" style="left:0;top:34px;width:1080px;height:563px;object-fit:cover">'+f'<div class="a" style="left:0;top:0;width:1080px;height:220px;background:linear-gradient(180deg,rgba(10,52,57,1) 16%,rgba(10,52,57,0))"></div>'+top(W)+PIL_('Cap Corse, 2004 : les noms français barrés',504)+HH('Et les jeunes<br>parlent moins corse',632,92,W)+QQ('Parmi ceux qui parlent corse,<br>combien le parlent presque tous les jours ?',834,40,500,B)+f'<div class="a" style="left:76px;right:76px;top:934px">{bar2("Plus de 50 ans",77,"#5F9DA8")}{bar2("Moins de 25 ans",40,K)}</div>'+SP('Enquête auprès de 1 500 adultes, 2021. Collectivité et Université de Corse.<br>Photo recadrée : FDominec, Wikimedia Commons, CC BY-SA 3.0.',E))
# 7 reponse
p7=doc(K,N,top(N,W)+HH('Alors ?',182,170,N)+QQ('La Corse ne se vide pas.<br>Mais sans arrivées, elle perdrait<br>des habitants chaque année.',400,54,700,N)+QQ('Et le « peuple corse », personne<br>ne le compte, même pas l’Insee.',650,50,500,N)+QQ('Pour toi,<br>c’est quoi, être corse ?',876,82,700,N)+QQ('Dis-le en commentaire.',1112,46,500,N))

BG=lambda t,y,s,c,x=64:f'<div class="a" style="left:{x}px;top:{y}px;font-size:{s}px;line-height:.95;font-weight:700;letter-spacing:-.05em;color:{c};white-space:nowrap">{t}</div>'
# avenir : equation
f1=doc(N,W,top(W)+HH('D’ici 2070, l’île grandirait<br>seulement grâce aux arrivées',172,74,W)+BG('−130 000',396,158,E)+QQ('habitants : plus de décès que de naissances',558,42,500,W)+BG('+185 000',664,158,W)+QQ('habitants : plus d’arrivées que de départs',826,42,500,W)+f'<div class="a" style="left:76px;right:76px;top:916px;height:4px;background:{E}"></div>'+BG('= +55 000',954,158,K)+QQ('Les décès passeraient de 3 600 à 6 000 par an.',1128,40,600,W)+SO('Entre 2023 et 2070, scénario central.<br>Source : Insee, novembre 2026.',E))
# avenir : ages
h_=lambda v:v/160000*560
def grp(x,an,a,b):
    t=lambda v:f'{v:,}'.replace(',',' ')
    y0=1060
    return f'<rect x="{x}" y="{y0-h_(a):.0f}" width="150" height="{h_(a):.0f}" fill="#5F9DA8"/><rect x="{x+160}" y="{y0-h_(b):.0f}" width="150" height="{h_(b):.0f}" fill="{K}"/>'+tx(x+75,y0-h_(a)-20,t(a),38,700,W,'middle')+tx(x+235,y0-h_(b)-20,t(b),38,700,W,'middle')+tx(x+155,y0+58,an,44,700,W,'middle')
lg_=lambda x,c,t:f'<rect x="{x}" y="396" width="30" height="30" rx="8" fill="{c}"/>'+tx(x+46,421,t,36,600)
f2=doc(N,W,top(W)+HH('En 2070, 2,5 fois plus<br>de seniors que de jeunes',172,84,W)+svg(lg_(78,'#5F9DA8','Moins de 20 ans')+lg_(430,K,'65 ans et plus')+f'<line x1="84" x2="996" y1="1060" y2="1060" stroke="{E}" stroke-width="3"/>'+grp(130,'2023',70500,90000)+grp(620,'2070',62000,154000))+QQ('Âge moyen : 45 ans en 2023, 52 ans en 2070.',1158,42,700,W)+SO('Projections, scénario central. Source : Insee, novembre 2026.',E))
# avenir : nord / sud
m2,z2=carte(890,lambda c:K if c[:2]=='2A' else '#5F9DA8',N,2)
mx2=1080-60-W0*z2
f3=doc(N,W,f'<div class="a" style="left:{mx2:.0f}px;top:392px">{m2}</div>'+top(W)+HH('Le Sud grandirait,<br>le Nord beaucoup moins',172,88,W)+QQ('Haute-Corse',482,44,700,W)+BG('+3 %',540,150,E,68)+QQ('+6 400 habitants.<br>Elle en perdrait<br>après 2049.',696,38,500,W)+QQ('Corse-du-Sud',886,44,700,W)+BG('+29 %',944,150,K,68)+QQ('+48 200 habitants.',1100,38,500,W)+SO('Entre 2023 et 2070, scénario central. Source : Insee.',E))
from playwright.sync_api import sync_playwright
from PIL import Image
o=Image.new('RGB',(5540,2720),'#888')
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1350})
    for i,h in enumerate((p1,p2,p5,p6,p3,f1,f2,f3,p7)):
        q=f'/home/claude/peuple/p{i+1}.html'; open(q,'w',encoding='utf-8').write(h); pg.goto('file://'+q); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
        n=f'/home/claude/peuple/final/capiscu-peuple-{i+1}.png'; pg.screenshot(path=n); o.paste(Image.open(n).convert('RGB'),((i%5)*1110,(i//5)*1370))
    br.close()
o.resize((1939,952)).save('/home/claude/peuple/v.png')
