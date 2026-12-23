import re
src=open('/home/claude/posts/gen.py',encoding='utf-8').read(); exec(src[:src.index('# 1. le nom')])
b5=open('/home/claude/logos/b5.svg',encoding='utf-8').read()
D={k:re.search(r'<path d="([^"]+)" fill="url\(#%s\)"'%k,b5).group(1) for k in ('n','k','dr','ga','ep','co')}
D['av']=re.search(r'<path d="([^"]+)" fill="#0A3439"',b5).group(1)
z=1.72; vw=1080/z; vh=1350/z
def scene(sky,cols,mer,sun,xf=.6,base=1130):
    x0=969-vw*xf; y0=430-base/z
    g=lambda i,a,b,y1,y2:f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="{y1}" x2="0" y2="{y2}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
    Y={'n':(180,345),'k':(205,360),'dr':(180,400),'ga':(150,410),'ep':(210,420),'co':(290,420)}
    d=g('s',*sky,y0,300)+g('m',*mer,430,430+(1350-base)/z)+''.join(g('g'+k,*cols[k],*Y[k]) for k in Y)
    sx,sy,sr,sc,halo=sun
    d+=f'<radialGradient id="h"><stop offset=".22" stop-color="{halo}" stop-opacity=".6"/><stop offset="1" stop-color="{halo}" stop-opacity="0"/></radialGradient>'
    refl=''.join(f'<ellipse cx="{sx+((i*37)%17-8)*(.5+i*.12):.1f}" cy="{436+i*5.6:.1f}" rx="{9+((i*23)%13)+i*1.1:.1f}" ry="1.1" fill="{sc}" fill-opacity="{.6-i*.02:.2f}"/>' for i in range(21))
    p=''.join(f'<path d="{D[k]}" fill="url(#g{k})"/>' for k in ('n','k','dr','ga','ep','co'))
    return f'<svg class="a" style="left:0;top:0" width="1080" height="1350" viewBox="{x0:.1f} {y0:.1f} {vw:.1f} {vh:.1f}"><defs>{d}</defs><rect x="0" y="-400" width="1500" height="1000" fill="url(#s)"/><circle cx="{sx}" cy="{sy}" r="{sr*3.1}" fill="url(#h)"/><circle cx="{sx}" cy="{sy}" r="{sr}" fill="{sc}"/>{p}<path d="{D["av"]}" fill="{N}"/><rect y="430" width="1500" height="400" fill="url(#m)"/>{refl}</svg>'
jour=dict(n=('#8DBFC8','#D3E7E9'),k=('#5F9DA8','#B9D8DC'),dr=('#3A7A86','#8FC0C8'),ga=('#2B6975','#7FB2BB'),ep=('#1C5560','#4A8894'),co=('#2B6975','#4A8894'))
soir=dict(n=('#C9605A','#F0907F'),k=('#9C5358','#D9776C'),dr=('#5B454F','#A4605F'),ga=('#4A404B','#8F5859'),ep=('#2C3C44','#5B474F'),co=('#2F3E46','#56464E'))
nuit=dict(n=('#2F6F7A','#1D5661'),k=('#1D5661','#164A54'),dr=('#184E58','#124049'),ga=('#164A54','#124049'),ep=('#124049','#0E3A42'),co=('#124049','#0E3A42'))
T=lambda t,top,s,c:f'<h1 class="a" style="left:72px;top:{top}px;font-size:{s}px;line-height:1;font-weight:700;letter-spacing:-.042em;white-space:nowrap;color:{c}">{t}</h1>'
S=lambda t,top,c:f'<p class="a" style="left:76px;top:{top}px;font-size:48px;line-height:1.26;font-weight:600;letter-spacing:-.012em;color:{c}">{t}</p>'
lg=lambda c,k=None:f'<div class="a" style="left:72px;bottom:60px">{wm2(64,c,k) if k else wm2(64,c)}</div>'
it=lambda a,b:f'<div style="display:flex;gap:26px;margin-top:30px"><span style="flex:none;width:24px;height:24px;margin-top:17px;border-radius:50%;background:{K}"></span><div><p style="font-size:50px;line-height:1.14;font-weight:700;letter-spacing:-.025em">{a}</p><p style="margin-top:4px;font-size:38px;line-height:1.24;font-weight:500">{b}</p></div></div>'
p2=doc(B,N,scene(('#B4DCE1','#F6F1EA'),jour,('#6BA9B3','#1D5661'),(1128,104,50,K,'#FFD9CF'),base=1150)+T('L’actu corse,<br>décryptée.',84,150,N)+S('Ce qui se passe sur l’île,<br>et ce qu’il y a derrière.',424,N).replace('font-size:48px','font-size:54px')+lg(W))
p3=doc(K,N,scene(('#FF6B5A','#FFC2AE'),soir,('#B9635E','#0E3A42'),(1072,196,62,W,'#FFFFFF'),base=1196)+T('Tout ce qui<br>fait la Corse.',84,142,N)+S('Société, économie, politique,<br>environnement, transports, culture,<br>patrimoine, sport et vie quotidienne.',396,N).replace('font-weight:600','font-weight:500')+S('Des grandes villes<br>aux plus petits villages.',598,N).replace('font-weight:600','font-weight:700')+lg(W))
p4=doc(N,W,scene(('#072A2E','#134852'),nuit,('#164A54','#072A2E'),(969,193,62,K,'#FF6B5A'))+T('C’est parti.<br>Abonne-toi !',84,158,W)+S('Une info, une question ?<br>Écris-nous en message.',432,W)+lg(W))
from playwright.sync_api import sync_playwright
from PIL import Image
o=Image.new('RGB',(2240,690),'white')
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1350})
    ims=['/home/claude/posts/presentation-1-bienvenue.png']
    for k,h in (('2-decryptee',p2),('3-toute-la-corse',p3),('4-abonne-toi',p4)):
        f=f'/home/claude/posts/v{k[0]}.html'; open(f,'w',encoding='utf-8').write(h); pg.goto('file://'+f); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
        n=f'/home/claude/posts/presentation-{k}.png'; pg.screenshot(path=n); ims.append(n)
    br.close()
for i,n in enumerate(ims): o.paste(Image.open(n).convert('RGB').resize((540,675)),(i*560+10,8))
o.save('/home/claude/posts/v.png')
