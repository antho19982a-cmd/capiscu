import json,sys,math
sys.path.insert(0,'/home/claude/villages')
from pop25 import P
src=open('/home/claude/posts/gen.py',encoding='utf-8').read(); exec(src[:src.index('# 1. le nom')])
g=json.load(open('/home/claude/villages/communes.geojson'))
k=math.cos(math.radians(42.2)); T=lambda p:(p[0]*k,-p[1])
F={}
for f in g['features']:
    q=f['geometry']; F[f['properties']['code']]=[[T(p) for p in r] for poly in (q['coordinates'] if q['type']=='MultiPolygon' else [q['coordinates']]) for r in poly]
X=[p[0] for r in F.values() for a in r for p in a]; Y=[p[1] for r in F.values() for a in r for p in a]
x0,y0=min(X),min(Y); W0,H0=max(X)-x0,max(Y)-y0
def carte(h,col,st,sw=1.6):
    z=h/H0
    d=lambda r:''.join('M'+'L'.join(f'{(p[0]-x0)*z:.1f} {(p[1]-y0)*z:.1f}' for p in a)+'Z' for a in r)
    return f'<svg width="{W0*z+4:.0f}" height="{h+4}" viewBox="-2 -2 {W0*z+4:.0f} {h+4}">'+''.join(f'<path d="{d(r)}" fill="{col(c)}" stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"/>' for c,r in F.items())+'</svg>',z
def ctr(c,z):
    a=max(F[c],key=len); return (sum(p[0] for p in a)/len(a)-x0)*z,(sum(p[1] for p in a)/len(a)-y0)*z
top=lambda c:f'<div class="a" style="left:72px;top:72px">{wm2(56,c)}</div>'
H=lambda t,y,s,c:f'<h1 class="a" style="left:72px;top:{y}px;font-size:{s}px;line-height:1;font-weight:700;letter-spacing:-.042em;color:{c};white-space:nowrap">{t}</h1>'
Q=lambda t,y,s,w,c,l=76:f'<p class="a" style="left:{l}px;top:{y}px;font-size:{s}px;line-height:1.25;font-weight:{w};letter-spacing:-.012em;color:{c};white-space:nowrap">{t}</p>'
v1=doc(N,W,top(W)+f'<div class="a" style="right:-40px;bottom:-262px;font-size:1130px;line-height:1;font-weight:800;color:{K};letter-spacing:-.05em">6</div>'+H('Le plus petit<br>village de Corse<br>a 6 habitants.',182,124,W)+Q('Tu sais<br>lequel ?',1150,62,700,W))
m,z=carte(1010,lambda c:K if c=='2B106' else '#FFFFFF','#A3D3DA')
mx,my=1080-72-W0*z,250; ex,ey=ctr('2B106',z)
rows=''.join(f'<div style="display:flex;justify-content:space-between;gap:20px;border-top:3px solid rgba(10,52,57,.18);padding:15px 0"><span>{n}</span><b style="font-weight:700">{p}</b></div>' for n,p in (('Parata',14),('Tarrano',16),('Campi',19),('Piazzali',19)))
v2=doc(B,N,top(N)+f'<div class="a" style="left:{mx:.0f}px;top:{my}px">{m}</div><span class="a" style="left:{mx+ex-46:.0f}px;top:{my+ey-46:.0f}px;width:92px;height:92px;border-radius:50%;border:9px solid {K}"></span>'+H('C’est Érone.',176,150,N)+Q('En Haute-Corse,<br>au nord-est<br>de Corte.',370,46,500,N)+f'<p class="a" style="left:76px;top:862px;font-size:36px;font-weight:700">Juste derrière</p><div class="a" style="left:76px;top:922px;width:330px;font-size:38px;line-height:1.2;font-weight:500">{rows}</div>')
m3,z3=carte(1010,lambda c:K if P[c]<100 else '#1D5661',N)
v3=doc(N,W,f'<div class="a" style="right:64px;top:300px">{m3}</div>'+top(W)+H('Une commune sur<br>trois a moins de<br>100 habitants.',172,100,W)+f'<div class="a" style="left:72px;bottom:70px"><div style="font-size:150px;line-height:.95;font-weight:700;letter-spacing:-.045em;color:{K}">120</div><p style="margin-top:10px;font-size:42px;line-height:1.25;font-weight:500">communes<br>sur 360</p></div>')
v4=doc(K,N,f'<div class="a" style="left:72px;top:72px">{wm2(56,N,W)}</div>'+H('Et chez toi,<br>vous êtes<br>combien ?',182,160,N)+Q('Écris le nom de ton village<br>en commentaire.',742,56,700,N)+Q('On te donne le chiffre.',902,56,500,N)+Q('Insee, populations officielles au 1er janvier 2025,<br>publiées le 17 décembre 2026.',1206,29,500,N))
from playwright.sync_api import sync_playwright
from PIL import Image
o=Image.new('RGB',(2200,2720),'#888')
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1350})
    for i,h in enumerate((v1,v2,v3,v4)):
        f=f'/home/claude/villages/v{i+1}.html'; open(f,'w',encoding='utf-8').write(h); pg.goto('file://'+f); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
        n=f'/home/claude/villages/capiscu-villages-{i+1}.png'; pg.screenshot(path=n); o.paste(Image.open(n).convert('RGB'),((i%2)*1110,(i//2)*1370))
    br.close()
o.resize((1100,1360)).save('/home/claude/villages/v.png')
