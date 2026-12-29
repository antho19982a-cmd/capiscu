s=open('/home/claude/flash/demain/v.py').read(); exec(s[:s.index('# 1 avalanche')])
R='/home/claude/rech/res/barrettali/';D='/home/claude/flash/barrettali/'
def ph(f,x,sat,fx=.47,y=0):
    a=cv2.imread(R+f);h_=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);h_[...,1]=cv2.convertScaleAbs(h_[...,1],alpha=sat);a=cv2.cvtColor(h_,cv2.COLOR_HSV2BGR)
    c=cv2.resize(a,None,fx=fx,fy=fx,interpolation=cv2.INTER_AREA)[y:y+1350,x:x+1080];assert c.shape[:2]==(1350,1080),c.shape
    return 'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',c,[1,96])[1]).decode()
def vis(u,g):
    return (f'<img src="{u}" style="position:absolute;left:0;top:0">'
     f'<div style="position:absolute;inset:0;background:linear-gradient(0deg,rgba(5,16,20,{g}) 0,rgba(5,16,20,{g*.93}) 22%,rgba(5,16,20,{g*.62}) 36%,rgba(5,16,20,{g*.25}) 48%,rgba(5,16,20,0) 60%)"></div>'
     f'<div style="position:absolute;right:58px;top:54px;filter:drop-shadow(0 0 8px rgba(0,0,0,.45))">{wm2(44,W)}</div>'
     +T('Un grimpeur suspendu<br>dans le vide est secouru<br>de nuit à Barrettali',56,902,91,800,'#fff',-.045,1.07,'text-shadow:0 2px 22px rgba(0,0,0,.35)')
     +T('Lundi 28 décembre. Pompiers de Haute-Corse. Photo d’illustration Gzen92, Wikimedia, CC BY-SA 4.0, recadrée.',58,1288,19,500,'#fff',0,1.2,'opacity:.8'))
V={'c':vis(ph('o26.jpg',285,.8),.72),'d':vis(ph('o9.jpg',640,.85),.86)}
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1350})
    for k,b in V.items():
        pg.set_content(doc(N,W,FT+b)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300); pg.screenshot(path=D+f'facebook-barrettali-{k}.jpg',type='jpeg',quality=95)
    br.close()
cv2.imwrite('/tmp/cd.jpg',np.hstack([cv2.imread(D+f'facebook-barrettali-{k}.jpg') for k in V]))
