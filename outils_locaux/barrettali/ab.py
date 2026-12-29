s=open('/home/claude/flash/demain/v.py').read(); exec(s[:s.index('# 1 avalanche')])
R='/home/claude/rech/res/barrettali/';D='/home/claude/flash/barrettali/'
def ph(f,fx,x,y,sat):
    a=cv2.imread(R+f);h_=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);h_[...,1]=cv2.convertScaleAbs(h_[...,1],alpha=sat);a=cv2.cvtColor(h_,cv2.COLOR_HSV2BGR)
    c=cv2.resize(a,None,fx=fx,fy=fx,interpolation=cv2.INTER_AREA)[y:y+1000,x:x+1080]
    return 'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',c,[1,96])[1]).decode()
def vis(u,titre,ty,ts,txt,xy):
    return (f'<div style="position:absolute;inset:0;background:#071E22"></div><img src="{u}" style="position:absolute;left:0;top:0">'
     '<div style="position:absolute;left:0;top:0;width:1080px;height:1350px;background:linear-gradient(0deg,rgb(7,30,34) 0,rgb(7,30,34) 27%,rgba(7,30,34,.97) 34%,rgba(7,30,34,.86) 42%,rgba(7,30,34,.58) 49%,rgba(7,30,34,.2) 57%,rgba(7,30,34,0) 65%)"></div>'
     f'<div style="position:absolute;right:58px;top:54px;filter:drop-shadow(0 0 8px rgba(0,0,0,.4))">{wm2(40,W)}</div>'
     +T(titre,54,ty,ts,800,'#fff',-.047,1.0)+T(txt,58,xy,48,700,'#fff',-.028,1.2)
     +T('Lundi 28 décembre 2026. Pompiers de Haute-Corse. Photo d’illustration Gzen92, Wikimedia, CC BY-SA 4.0, recadrée.',58,1298,18,500,'#fff',0,1.2,'opacity:.75'))
q=lambda t:f'<span style="color:{K}">{t}</span>'
V={'a':vis(ph('o9.jpg',.36,200,0,.85),q('2 grimpeurs sont<br>sauvés de nuit<br>à Barrettali'),730,124,'L’un d’eux était suspendu dans le vide.<br>Ils sont indemnes.',1130),
   'b':vis(ph('o26.jpg',.36,30,0,.8),'Une personne<br>'+q('suspendue dans le vide')+'<br>est sauvée de nuit<br>à Barrettali',702,99,'Une 2e personne était bloquée avec elle<br>sur la falaise. Elles sont indemnes.',1130)}
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1350})
    for k,b in V.items():
        pg.set_content(doc(N,W,FT+b)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300); pg.screenshot(path=D+f'facebook-barrettali-{k}.jpg',type='jpeg',quality=95)
    br.close()
cv2.imwrite('/tmp/ab.jpg',np.hstack([cv2.imread(D+f'facebook-barrettali-{k}.jpg') for k in V]))
