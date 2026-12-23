import json,os
os.chdir('/home/claude/capiscu/project')
M='/_blob/e103825fc3d14286cd4b5fb16f21700f'
SO_='/_blob/4f1cb96737690e400ba693fe47584e90'; ME='/_blob/4e78e13d35a0a92527290bb001d8b09b'
PI={'60% 100%':SO_,'20% 60%':ME,'90% 30%':M}
C=open('/home/claude/work/corse.txt').read().strip(); S=open('/home/claude/work/simple.txt').read().strip()
G=json.load(open('/home/claude/work/gares.json'))
N,B,K,W='#0A3439','#CDE7EA','#FF6B5A','#FFFFFF'
def page(f,title,w,h,body):
    open(f+'.dc.html','w',encoding='utf-8').write(f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400..900&display=swap">
<style>
body{{margin:0}}
a{{color:{N}}}a:hover{{color:{K}}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
''')
def root(w,h,bg,fg,extra=''): return f"position: relative; width: {w}px; height: {h}px; box-sizing: border-box; overflow: hidden; background: {bg}; color: {fg}; font-family: Figtree, sans-serif; {extra}"
def som4(soleil,mont,petit):
    if petit: return f'<circle cx="24.5" cy="9.5" r="10" fill="{soleil}"></circle><path d="M0 28 L12 5.5 L19.5 18 L24.5 12.5 L36 28 Z" fill="{mont}"></path>'
    return f'<circle cx="24" cy="10.5" r="9.5" fill="{soleil}"></circle><path d="M0 28 L12.5 6 L20 18 L25 12 L36 28 Z" fill="{mont}"></path>'
def wm(size,color,tag='span'):
    p=size<90; w,h,t=(0.43,0.334,-0.026) if p else (0.36,0.28,0.03)
    return f'<{tag} role="img" aria-label="capiscu" style="display: inline-block; margin: 0; font-size: {size}px; line-height: 1; font-weight: 900; letter-spacing: -0.045em; color: {color}; white-space: nowrap">cap<span style="position: relative; display: inline-block">ı<svg aria-hidden="true" viewBox="0 0 36 28" style="position: absolute; left: 50%; top: {t}em; width: {w}em; height: {h}em; margin-left: -{w/2+0.0225:.4f}em; overflow: visible">{som4(K,color,p)}</svg></span>scu</{tag}>'
def ile(size,fond,terre):
    p=size<120
    return f'<svg role="img" aria-label="Symbole capiscu : un i surmonté d’une montagne et d’un soleil" viewBox="-60 -60 120 120" style="width: {size}px; height: {size}px; display: block; flex: none"><circle cx="0" cy="0" r="60" fill="{fond}"></circle><rect x="-11" y="-3" width="22" height="43" fill="{terre}"></rect><g transform="translate(-23.4 -45) scale(1.3)">{som4(K,terre,p)}</g></svg>'
# identité
page('P-Identite','Capiscu, identité',1440,1080,f'''<div style="{root(1440,1080,N,W,'display: grid; grid-template-rows: 540px 1fr')}">
<div style="padding: 0 72px; display: flex; flex-direction: column; justify-content: center; gap: 30px">
{wm(330,W,'h1')}
<p style="margin: 0; font-size: 48px; line-height: 1.1; font-weight: 700; letter-spacing: -0.02em">L’actualité corse, enfin claire.</p>
</div>
<div style="background: {B}; color: {N}; box-sizing: border-box; padding: 52px 72px 56px; display: grid; grid-template-columns: 400px 1fr 400px; column-gap: 64px">
<div style="display: flex; flex-direction: column; gap: 24px"><h2 style="margin: 0; font-size: 24px; font-weight: 700">Photo de profil</h2><div style="display: flex; align-items: flex-end; gap: 28px">{ile(272,N,W)}{ile(100,W,N)}</div></div>
<div style="display: flex; flex-direction: column; gap: 24px"><h2 style="margin: 0; font-size: 24px; font-weight: 700">Couleurs</h2><div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; font-size: 24px; font-weight: 800; line-height: 1.25"><div style="background: {N}; color: {W}; border-radius: 28px; padding: 22px 24px 78px">Pétrole<br><span style="font-size: 20px; font-weight: 500">{N}</span></div><div style="background: {W}; border-radius: 28px; padding: 22px 24px 78px">Blanc<br><span style="font-size: 20px; font-weight: 500">{W}</span></div><div style="background: #A3D3DA; border-radius: 28px; padding: 22px 24px 78px">Eau<br><span style="font-size: 20px; font-weight: 500">{B} et #A3D3DA</span></div><div style="background: {K}; border-radius: 28px; padding: 22px 24px 78px">Corail<br><span style="font-size: 20px; font-weight: 500">{K}, le soleil</span></div></div></div>
<div style="display: flex; flex-direction: column; gap: 24px"><h2 style="margin: 0; font-size: 24px; font-weight: 700">Typographie : Figtree</h2><p style="margin: 0; font-size: 68px; line-height: 1; font-weight: 900; letter-spacing: -0.04em; white-space: nowrap">On montre,<br>on situe,<br>on explique.</p><p style="margin: 0; font-size: 24px; line-height: 1.4; font-weight: 500">Le soleil corail, c’est le point du i. Sur les cartes, il montre où ça se passe.</p></div>
</div>
</div>''')
# 1 photo
def lieu(txt,c=W,s=36): return f'<span style="display: inline-flex; align-items: center; gap: 16px; font-size: {s}px; line-height: 1.2; font-weight: 700; color: {c}"><span aria-hidden="true" style="width: 26px; height: 26px; border-radius: 50%; background: {K}"></span>{txt}</span>'
page('P-Photo','On montre : la photo',1080,1350,f'''<div style="{root(1080,1350,N,W)}">
<img src="{SO_}" alt="Montagnes dans la brume, image provisoire" style="position: absolute; left: 0; top: 0; width: 1080px; height: 1350px; object-fit: cover">
<div style="position: absolute; left: 60px; top: 56px">{wm(60,W)}</div>
<div style="position: absolute; left: 60px; right: 60px; bottom: 60px; display: flex; flex-direction: column; align-items: flex-start; gap: 26px">
{lieu('Niolu')}
<h1 style="margin: 0; font-size: 118px; line-height: 0.98; font-weight: 800; letter-spacing: -0.04em">Comment vit un berger en hiver ?</h1>
</div>
</div>''')
# 4 carte
T=lambda n:(478+1.14*G[n][0],90+1.14*G[n][1])
def line(ns): return 'M'+' L'.join('%.0f %.0f'%T(n) for n in ns)
def st(n,r=11): return '<circle cx="%.0f" cy="%.0f" r="%d" fill="#0A3439" stroke="#FFFFFF" stroke-width="7"></circle>'%(*T(n),r)
def lab(n,txt,dx,dy,al='left',c='#FFFFFF'):
    x,y=T(n); pos=f'left: {x+dx:.0f}px' if al=='left' else f'right: {1080-x-dx:.0f}px'
    return f'<span style="position: absolute; {pos}; top: {y+dy:.0f}px; font-size: 32px; line-height: 1.1; font-weight: 700; color: {c}; white-space: nowrap">{txt}</span>'
page('P-Carte','On situe : la carte',1080,1350,f'''<div style="{root(1080,1350,'#A3D3DA',N)}">
<svg role="img" aria-label="Carte schématique des lignes de train en Corse" viewBox="0 0 1080 1350" style="position: absolute; left: 0; top: 0; width: 1080px; height: 1350px">
<g transform="translate(478 90) scale(1.14)"><path d="{C}" fill="{N}"></path></g>
<path d="{line(['Bastia','Casamozza','PonteLeccia','Corte','Vizzavona','Bocognano','Mezzana','Ajaccio'])}" fill="none" stroke="{W}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"></path>
<path d="{line(['PonteLeccia','Palasca','IleRousse','Calvi'])}" fill="none" stroke="{W}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"></path>
{st('Bastia')}{st('Corte')}{st('Vizzavona')}{st('Ajaccio')}{st('Calvi')}
<circle cx="{T('PonteLeccia')[0]:.0f}" cy="{T('PonteLeccia')[1]:.0f}" r="24" fill="{K}"></circle>
</svg>
{lab('PonteLeccia','Ponte-Leccia',-34,2,'right')}{lab('Corte','Corte',28,-16)}{lab('Vizzavona','Vizzavona',28,-16)}{lab('Ajaccio','Ajaccio',56,20)}{lab('Calvi','Calvi',8,24)}{lab('Bastia','Bastia',30,-18,'left',N)}
<div style="position: absolute; left: 60px; top: 56px">{wm(60,N)}</div>
<h1 style="position: absolute; left: 60px; top: 176px; margin: 0; font-size: 92px; line-height: 0.97; font-weight: 900; letter-spacing: -0.045em">Les deux<br>lignes se<br>croisent ici</h1>
<div style="position: absolute; left: 60px; bottom: 58px; width: 440px; display: flex; flex-direction: column; gap: 10px"><span style="font-size: 112px; line-height: 0.95; font-weight: 900; letter-spacing: -0.05em">232 km</span><span style="font-size: 32px; line-height: 1.3; font-weight: 600">de voies, deux lignes et<br>une gare au croisement.<br>Source : Collectivité de Corse</span></div>
</div>''')
# expliquer avec des points
sp,D=json.load(open('/home/claude/work/dots.json'))
near=sorted(range(len(D)),key=lambda k:(D[k][0]-271)**2+(D[k][1]-431)**2)[:3]
isl=''.join('<circle cx="%.0f" cy="%.0f" r="%.1f" fill="%s"></circle>'%(540+1.14*x,90+1.14*y,sp*1.14*.39,K if k in near else N) for k,(x,y) in enumerate(D))
page('P-Question','On explique : la question',1080,1350,f'''<div style="{root(1080,1350,B,N)}">
<svg role="img" aria-label="La Corse dessinée avec 366 points, un pour 1 000 habitants, dont 3 en corail" viewBox="0 0 1080 1350" style="position: absolute; left: 0; top: 0; width: 1080px; height: 1350px">{isl}</svg>
<div style="position: absolute; left: 60px; top: 56px">{wm(60,N)}</div>
<h1 style="position: absolute; left: 60px; top: 176px; margin: 0; font-size: 88px; line-height: 0.98; font-weight: 900; letter-spacing: -0.045em">Pourquoi<br>la Corse<br>gagne des<br>habitants ?</h1>
<div style="position: absolute; left: 60px; bottom: 58px; width: 480px; display: flex; flex-direction: column; gap: 14px"><span style="display: flex; align-items: center; gap: 14px"><svg aria-hidden="true" viewBox="0 0 132 36" style="width: 132px; height: 36px"><circle cx="18" cy="18" r="18" fill="{K}"></circle><circle cx="66" cy="18" r="18" fill="{K}"></circle><circle cx="114" cy="18" r="18" fill="{K}"></circle></svg></span><span style="font-size: 50px; line-height: 1.04; font-weight: 900; letter-spacing: -0.035em">Trois points de<br>plus en un an</span><span style="font-size: 30px; line-height: 1.3; font-weight: 600">1 point = 1 000 habitants,<br>sans lien avec leur commune</span></div>
</div>''')
def dots(n,y,fill,ring=False):
    o=''
    for k in range(n):
        x,yy=60+20+(k%18)*54.1,y+20+(k//18)*54
        o+=f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="{17.5 if ring else 20}" fill="{"none" if ring else fill}"'+(f' stroke="{fill}" stroke-width="5"' if ring else '')+'></circle>'
    return o
T2=lambda y,n,t:f'<p style="position: absolute; left: 60px; top: {y}px; margin: 0; font-size: 50px; line-height: 1; font-weight: 900; letter-spacing: -0.035em; white-space: nowrap">{n} <span style="font-weight: 600; letter-spacing: -0.02em">{t}</span></p>'
page('P-Reponse','On explique : la réponse',1080,1350,f'''<div style="{root(1080,1350,B,N)}">
<svg role="img" aria-label="23 points pour les naissances, 35 pour les décès, 46 pour les arrivées nettes" viewBox="0 0 1080 1350" style="position: absolute; left: 0; top: 0; width: 1080px; height: 1350px">{dots(23,240,N)}{dots(35,466,N,True)}{dots(46,692,K)}</svg>
<div style="position: absolute; left: 60px; top: 56px">{wm(60,N)}</div>
<span style="position: absolute; right: 60px; top: 74px; font-size: 30px; line-height: 1.2; font-weight: 600">On zoome : 1 point = 100 personnes</span>
<h1 style="position: absolute; width: 1px; height: 1px; overflow: hidden; margin: 0">D’où viennent les nouveaux habitants</h1>
{T2(172,'2 300','naissances en 2025')}{T2(398,'3 500','décès')}{T2(624,'4 583','arrivées de plus que de départs')}
<div style="position: absolute; left: 60px; top: 930px; display: flex; flex-direction: column; gap: 10px"><span style="margin-left: -16px; font-size: 210px; line-height: 0.92; font-weight: 900; letter-spacing: -0.055em">+3 383</span><span style="font-size: 50px; line-height: 1.1; font-weight: 700; letter-spacing: -0.02em">habitants en un an</span></div>
<span style="position: absolute; left: 60px; bottom: 58px; font-size: 30px; line-height: 1.3; font-weight: 600">Source : Insee Analyses Corse n° 67, chiffres provisoires</span>
</div>''')
# reel
page('P-Reel','Couverture de Reel',1080,1920,f'''<div style="{root(1080,1920,N,W)}">
<img src="{ME}" alt="Montagnes dans la brume, image provisoire" style="position: absolute; left: -240px; top: 0; width: 1536px; height: 1920px; object-fit: cover">
<div style="position: absolute; left: 60px; top: 220px; right: 60px; display: flex; justify-content: space-between; align-items: center">{wm(68,W)}</div>
<div style="position: absolute; left: 60px; right: 60px; bottom: 390px; display: flex; flex-direction: column; align-items: flex-start; gap: 28px">
{lieu('Niolu',W,42)}
<h1 style="margin: 0; font-size: 150px; line-height: 0.96; font-weight: 800; letter-spacing: -0.045em">Comment<br>vit un berger<br>en hiver ?</h1>
<p style="margin: 0; font-size: 46px; line-height: 1.2; font-weight: 600">On est montés le voir.</p>
</div>
</div>''')
# profil
ph=lambda t,pos:f'<div style="position: relative; height: 162px; overflow: hidden; background: {N}"><img src="{PI[pos]}" alt="" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; object-position: {pos}"><span style="position: absolute; left: 10px; right: 6px; bottom: 11px; color: {W}; font-weight: 800"><span aria-hidden="true" style="display: block; width: 9px; height: 9px; border-radius: 50%; background: {K}; margin-bottom: 6px"></span>{t}</span></div>'
ca=lambda t,x,y,bg='#A3D3DA':f'<div style="position: relative; height: 162px; overflow: hidden; background: {bg}"><svg aria-hidden="true" viewBox="0 0 129 162" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%"><g transform="translate(66 8) scale(0.146)"><path d="{S}" fill="{N}"></path><circle cx="{x}" cy="{y}" r="44" fill="{K if bg!=K else W}"></circle></g></svg><span style="position: absolute; left: 10px; top: 11px; white-space: nowrap">{t}</span></div>'
def co(t,n,c):
    d=''.join(f'<circle cx="{5+(k%8)*14}" cy="{5+(k//8)*14}" r="5" fill="{K if k>=n-c else N}"></circle>' for k in range(n))
    return f'<div style="position: relative; height: 162px; overflow: hidden; background: {B}"><svg aria-hidden="true" viewBox="0 0 108 52" style="position: absolute; left: 10px; bottom: 12px; width: 108px; height: 52px">{d}</svg><span style="position: absolute; left: 10px; top: 11px; white-space: nowrap">{t}</span></div>'
page('P-Profil','Aperçu du profil',390,844,f'''<div style="{root(390,844,W,N,'display: flex; flex-direction: column; justify-content: space-between')}">
<div style="padding: 32px 20px 0; display: flex; flex-direction: column; gap: 22px">
<div style="display: flex; align-items: center; gap: 18px">{ile(92,N,W)}<div style="display: flex; flex-direction: column; gap: 6px"><h1 style="margin: 0; font-size: 28px; line-height: 1.1; font-weight: 900; letter-spacing: -0.03em">Capiscu</h1><span style="font-size: 16px; font-weight: 500; color: #456469">@capiscu.corsica</span></div></div>
<p style="margin: 0; font-size: 17px; line-height: 1.42; font-weight: 500">L’actualité corse, enfin claire.<br>On montre, on situe, on explique.</p>
<button type="button" style="height: 46px; border: 0; border-radius: 23px; background: {N}; color: {W}; font-family: Figtree, sans-serif; font-size: 17px; font-weight: 800">Suivre</button>
</div>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 2px; font-size: 16px; line-height: 1.06; font-weight: 900; letter-spacing: -0.025em">
{ph('Un berger en hiver','60% 100%')}{co('Pourquoi la<br>Corse gagne<br>des habitants ?',29,3)}{ca('Les trains<br>se croisent<br>ici',297,335)}
{co('Où vont nos<br>déchets ?',32,12)}{ca('Route<br>coupée<br>ici',264,547,K)}{ph('La nuit au refuge','20% 60%')}
{ca('Vent fort<br>au nord',395,120)}{ph('Premières neiges','90% 30%')}{co('L’autonomie,<br>c’est quoi ?',24,1)}
</div>
</div>''')
