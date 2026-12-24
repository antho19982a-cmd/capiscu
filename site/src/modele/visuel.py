#!/usr/bin/env python3
"""Modèle de visuel validé par Anthony le 24 décembre 2026 (voir exemple-valide.jpg).
Usage : python3 visuel.py demande.json sortie.jpg
demande.json : {"format":"facebook|instagram|tiktok","titre":["ligne 1","ligne 2"],"corail":"dernière ligne, en corail","texte":["1 ou 2 lignes"],
 "source":"Source : …","photo":"/chemin/paysage.jpg","sujet":"/chemin/detoure.png (facultatif)","cadre":0.5 (partie de la photo à garder, 0 gauche, 1 droite)}"""
import sys,json,base64,re
from PIL import Image
R='/home/claude/'; src=open(R+'court/build.py',encoding='utf-8').read(); exec(src[:src.index('a3=doc(')])
D='7,30,34'; K_='#FF6B5A'; CR='#FFF6EA'; OM='text-shadow:0 2px 16px rgba(4,20,23,.6),0 0 3px rgba(4,20,23,.45)'
d=json.load(open(sys.argv[1])); W_,H=1080,{'facebook':1350,'instagram':1440,'tiktok':1920}[d.get('format','facebook')]; tk=H==1920
u=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(f,'rb').read()).decode()
FT='<style>'+''.join(f"@font-face{{font-family:Figtree;font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(R+f'logos/node_modules/@fontsource/figtree/files/figtree-latin-{w}-normal.woff2','rb').read()).decode()}) format('woff2')}}" for w in (500,600,700,800))+'*{font-family:Figtree!important}</style>'
L=d['titre']+[f'<span style="color:{K_}">{d["corail"]}</span>']; tx=d['texte']; ts=112; ty=324 if tk else 190; by=452 if tk else 138; bs=60 if tk else 62   # textes rapprochés : ne pas laisser de grand vide au milieu
def fondu(a,b,c,d_):   # fondu très progressif (demande du 24 décembre : jamais de coupure nette)
    q=lambda t:t*t*t*(t*(6*t-15)+10); c=max(c,b); L=[f'rgb({D}) 0',f'rgb({D}) {a:.0f}px']+[f'rgba({D},{1-q(i/16):.4f}) {a+(b-a)*i/16:.1f}px' for i in range(1,17)]+[f'rgba({D},{q(i/16):.4f}) {c+(d_-c)*i/16:.1f}px' for i in range(17)]
    return 'linear-gradient(180deg,'+','.join(L)+f',rgb({D}) 100%)'
def prolonge(f):   # ciel prolongé vers le haut par un miroir flouté, pour que le fondu passe derrière le titre
    import numpy as np,cv2
    i=cv2.cvtColor(np.asarray(Image.open(f).convert('RGB')),cv2.COLOR_RGB2BGR); h,w=i.shape[:2]; k=min(1,2400/w); i=cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); h,w=i.shape[:2]; p=int(h*.55)
    o=np.vstack([i[:p][::-1],i]).astype(np.float32); y=(p-np.arange(h+p)[:,None,None])/p; s=lambda t:(lambda v:v*v*(3-2*v))(np.clip(t,0,1))
    a=s((y+.12)/.3); o2=o*(1-a)+cv2.GaussianBlur(o,(0,0),w*.012)*a; a=s((y-.1)/.4); o2=o2*(1-a)+cv2.GaussianBlur(o,(0,0),w*.05)*a
    return 'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',np.clip(o2,0,255).astype(np.uint8),[1,94])[1]).decode(),p/h
PH,PF=prolonge(d['photo'])
def html(ts,bs):
    fin=ty+len(L)*ts*1.02; bas=H-by-len(tx)*bs*1.22; w,h=Image.open(d['photo']).size
    haut=fin-12; bloc=(H-haut) if not tk else (bas-fin+520); sc=max(bloc/h,W_/w); iw,ih=w*sc,h*sc; X=min(0,max(W_-iw,540-d.get('cadre',.5)*iw)); z=min(haut+ih,H)
    o=f'<div style="position:absolute;inset:0;background:rgb({D})"></div><img src="{PH}" style="position:absolute;left:{X:.0f}px;top:{haut-PF*ih:.0f}px;width:{iw:.0f}px">'
    o+=f'<div style="position:absolute;inset:0;background:{fondu(ty+60,fin+300,bas-290,min(z-4,bas+(260 if tk else 250)))}"></div>'
    if d.get('sujet'):
        a,b=Image.open(d['sujet']).size; sh=bas-fin-40; sw=min(960 if tk else 880,sh*a/b); sh=sw*b/a
        o+=f'<img src="{u(d["sujet"])}" style="position:absolute;left:{(W_-sw)/2:.0f}px;top:{fin+(bas-fin-sh)/2:.0f}px;width:{sw:.0f}px;filter:drop-shadow(0 18px 26px rgba(2,24,27,.5))">'
    o+=f'<div style="position:absolute;left:72px;top:{196 if tk else 76}px">{wm2(38,CR)}</div>'
    o+=f'<div class="t" style="position:absolute;left:70px;top:{ty}px;font-size:{ts}px;line-height:1.02;font-weight:800;letter-spacing:-.045em;color:{CR};white-space:nowrap;{OM}">{"<br>".join(L)}</div>'
    o+=f'<div class="t" style="position:absolute;left:72px;top:{bas:.0f}px;font-size:{bs}px;line-height:1.22;font-weight:700;letter-spacing:-.025em;color:{CR};white-space:nowrap;{OM}">{"<br>".join(tx)}</div>'
    o+=f'<div class="s" style="position:absolute;left:72px;bottom:{408 if tk else 90}px;font-size:14px;font-weight:500;color:{CR};opacity:.72;white-space:nowrap;text-shadow:0 0 5px #000">{d["source"]}</div>'
    return doc('#071E22',W,FT+o).replace('1350px',f'{H}px')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':W_,'height':H})
    while True:                                   # réduit le texte tant qu'il dépasse
        pg.set_content(html(ts,bs)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
        a,b=pg.evaluate("[...document.querySelectorAll('.t')].map(e=>e.getBoundingClientRect().right)")
        if a<=1010 and b<=1010: break
        if a>1010: ts-=4
        if b>1010: bs-=2
        if ts<72 or bs<44: sys.exit('Texte trop long : raccourcir les lignes du titre (22 lettres au plus) ou du texte (34 au plus).')
    if pg.evaluate("document.querySelector('.s').getBoundingClientRect().right")>1060: print('Attention, la source est trop longue et dépasse.')
    pg.screenshot(path=sys.argv[2],type='jpeg',quality=95); br.close(); print('ok',sys.argv[2],'titre',ts,'texte',bs)
