s=open('/home/claude/flash/demain/v.py').read(); exec(s[:s.index('# 1 avalanche')])
import math
D='/home/claude/flash/lamparo/';I0=cv2.imread('/home/claude/rech/res/lamparo/p360/73a30bb3.jpg')
def vue(yaw,f,w,h,cy,cx=None):   # objectif à décentrement, verticales droites
    cx=w/2 if cx is None else cx;H,W=I0.shape[:2];x,y=np.meshgrid((np.arange(w)-cx)/f,(np.arange(h)-cy)/f)
    lon=np.arctan(x)+math.radians(yaw);lat=np.arctan(-y/np.sqrt(1+x*x))
    v=cv2.remap(I0,(((lon/(2*math.pi)+.5)%1)*W).astype(np.float32),((.5-lat/math.pi)*H).astype(np.float32),cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_WRAP).astype(np.float32)
    g=cv2.GaussianBlur(v,(0,0),1.6);v=np.clip(v+.35*(v-g),0,255)/255;return (255*v**.9).astype(np.uint8)
def flou(i,P):   # visages rendus méconnaissables
    g=cv2.GaussianBlur(i,(0,0),11).astype(np.float32);m=np.zeros(i.shape[:2],np.float32)
    for x,y,r in P: cv2.ellipse(m,(x,y),(r,int(r*1.2)),0,0,360,1,-1)
    m=cv2.GaussianBlur(m,(0,0),3)[...,None];return (i*(1-m)+g*m).astype(np.uint8)
cv2.imwrite(D+'twitter-lamparo.jpg',vue(60,1060,1600,900,500),[1,95])
c=vue(55,800,1080,1350,410);g_=np.clip((np.arange(1350)-715)/45,0,1)[:,None,None];c=(c*(1-g_)+np.array([62,68,52])*g_).astype(np.uint8)   # le capot de la voiture disparaît sous le fond
cv2.imwrite(D+'fond.jpg',c,[1,96])
u='data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',c,[1,96])[1]).decode()
b=(f'<img src="{u}" style="position:absolute;left:0;top:0;width:1080px;height:1350px">'
 '<div style="position:absolute;left:0;top:0;width:1080px;height:1350px;background:linear-gradient(0deg,rgb(7,30,34) 0,rgb(7,30,34) 24%,rgba(7,30,34,.97) 37%,rgba(7,30,34,.88) 45%,rgba(7,30,34,.62) 52%,rgba(7,30,34,.24) 60%,rgba(7,30,34,0) 68%)"></div>'
 +f'<div style="position:absolute;right:58px;top:54px;filter:drop-shadow(0 0 8px rgba(0,0,0,.5))">{wm2(40,W)}</div>'
 +T('Samedi 26 décembre 2026',58,672,34,600,'#fff',-.02)
 +T('Ajaccio',54,714,104,800,'#fff',-.045,1)
 +T('La préfecture ordonne<br>la fermeture du Lamparo<br>pour 1 mois',55,832,86,800,K,-.045,1.03)
 +T('Elle invoque un risque persistant de trouble<br>à l’ordre public, après 2 rixes depuis octobre',57,1116,43,700,'#fff',-.028,1.18)
 +T('Les gérants s’engagent à fermer à 22 h 30 chaque soir',58,1228,34,500,'#fff',-.015,1.2,'opacity:.92')
 +T('Sources : Corse-Matin, ICI RCFM. Photo IGN, Panoramax, mars 2025, Licence Ouverte 2.0.',58,1296,20,500,'#fff',0,1.2,'opacity:.8'))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1350}); pg.set_content(doc(N,W,FT+b)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    pg.screenshot(path=D+'facebook-lamparo.jpg',type='jpeg',quality=95); br.close()
