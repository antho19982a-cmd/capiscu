s=open('/home/claude/peuple/img.py',encoding='utf-8').read(); exec(s[:s.index('from playwright.sync_api')])
import shutil
# page 3 : grandit, mais pas partout
K2='#2F6F7A'
m,z=carte(880,lambda c:K if P[c]<Q19[c] else (K2 if P[c]>Q19[c] else '#8FA9AD'),N,2)
mx=1080-50-W0*z; my=404
def vv(c,t,dx,dy,a):
    q=max(F[c],key=len); x=mx+(sum(p[0] for p in q)/len(q)-x0)*z+2; y=my+(sum(p[1] for p in q)/len(q)-y0)*z+2
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="{W}" stroke="{N}" stroke-width="5"/><text x="{x+dx:.0f}" y="{y+dy:.0f}" font-size="32" font-weight="700" fill="{W}" stroke="{N}" stroke-width="8" paint-order="stroke" text-anchor="{a}">{t}</text>'
sq=lambda c,n,t:f'<div style="display:flex;gap:18px;align-items:baseline;margin-bottom:16px"><span style="flex:none;width:32px;height:32px;border-radius:9px;background:{c};align-self:center"></span><span style="font-size:36px;font-weight:600"><b style="font-size:52px;font-weight:700;letter-spacing:-.03em">{n}</b> {t}</span></div>'
a3=doc(N,W,f'<div class="a" style="left:{mx:.0f}px;top:{my}px">{m}</div>'+top(W)+HH('La Corse grandit,<br>mais pas partout',172,104,W)+QQ('+21 000 habitants en six ans.<br>Mais 149 communes sur 360 en perdent.',404,40,500,B)+svg(vv('2B096','Corte',18,11,'start')+vv('2B033','Bastia',-20,10,'end')+vv('2A004','Ajaccio',-20,12,'end'))+f'<div class="a" style="left:76px;top:560px">{sq(K,149,"en baisse")}{sq(K2,206,"en hausse")}{sq("#8FA9AD",5,"stables")}</div>'+QQ('Là où ça se vide<br>le plus souvent :',842,38,700,W)+QQ('Centre Corse :<br>7 communes sur 10<br>Cap Corse :<br>12 communes sur 18',952,38,500,W)+SO('Entre 2019 et 2025. Centre Corse et Cap Corse :<br>communautés de communes. Source : Insee.',E))
# page 6 : langue
a6=p6.replace('Et les jeunes<br>parlent moins corse','Et la langue corse<br>est « en danger »').replace('Parmi ceux qui parlent corse,<br>combien le parlent presque tous les jours ?','C’est l’Unesco qui le dit. Parmi ceux qui parlent<br>corse, combien le font presque chaque jour ?').replace('Enquête auprès de 1 500 adultes, 2021. Collectivité et Université de Corse.','Unesco, Atlas des langues en danger. Enquête 2021, Collectivité et Université de Corse.')
assert a6!=p6; a6=a6.replace(B64('panneau.jpg'),B64('panneau-net.jpg'))
# page 8
a8=doc(K,N,top(N,W)+HH('Alors ?',182,170,N)+QQ('La Corse ne se vide pas.<br>Ce qui recule : les naissances,<br>des villages et la langue.',400,56,700,N)+QQ('Et le « peuple corse », personne<br>ne le compte, même pas l’Insee.',658,48,500,N)+QQ('Pour toi,<br>c’est quoi, être corse ?',876,82,700,N)+QQ('Dis-le en commentaire.',1112,46,500,N))
from playwright.sync_api import sync_playwright
from PIL import Image
o=Image.new('RGB',(3300,1350),'#888')
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1350})
    for k,(i,h) in enumerate(((3,a3),(6,a6),(8,a8))):
        q=f'/home/claude/court/d{i}.html'; open(q,'w',encoding='utf-8').write(h); pg.goto('file://'+q); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(250)
        f=f'/home/claude/court/disparaitre-{i}.png'; pg.screenshot(path=f); o.paste(Image.open(f).convert('RGB'),(k*1110,0))
    br.close()
o.resize((1980,810)).save('/home/claude/court-v.png')
