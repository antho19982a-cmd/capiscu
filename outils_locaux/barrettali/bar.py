s=open('/home/claude/flash/demain/v.py').read(); exec(s[:s.index('# 1 avalanche')])
D='/home/claude/flash/barrettali/';a=cv2.imread('/home/claude/rech/res/barrettali/o26.jpg')
h_=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);h_[...,1]=cv2.convertScaleAbs(h_[...,1],alpha=.8);a=cv2.cvtColor(h_,cv2.COLOR_HSV2BGR)
cv2.imwrite(D+'twitter-barrettali.jpg',cv2.resize(a[140:140+2160],(1920,1080),interpolation=cv2.INTER_AREA),[1,95])
c=cv2.resize(a,None,fx=.36,fy=.36,interpolation=cv2.INTER_AREA);c=c[:,30:1110]
u='data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',c,[1,96])[1]).decode()
b=(f'<div style="position:absolute;inset:0;background:#071E22"></div><img src="{u}" style="position:absolute;left:0;top:0">'
 +'<div style="position:absolute;left:0;top:0;width:1080px;height:1350px;background:linear-gradient(0deg,rgb(7,30,34) 0,rgb(7,30,34) 29%,rgba(7,30,34,.97) 38%,rgba(7,30,34,.92) 45%,rgba(7,30,34,.72) 52%,rgba(7,30,34,.35) 58%,rgba(7,30,34,0) 68%)"></div>'
 +f'<div style="position:absolute;right:58px;top:54px;filter:drop-shadow(0 0 8px rgba(0,0,0,.4))">{wm2(40,W)}</div>'
 +T('À Barrettali, une personne',58,612,60,700,'#fff',-.03)
 +T('suspendue<br>dans le vide',50,680,184,800,K,-.055,.95)
 +T('est secourue de nuit',58,1044,60,700,'#fff',-.03)
 +T('Lundi 28 décembre, 2 personnes étaient bloquées<br>sur une falaise. Elles sont indemnes.',58,1158,40,600,'#fff',-.02,1.22,'opacity:.95')
 +T('Pompiers de Haute-Corse. Photo d’illustration à Barrettali, Gzen92, Wikimedia, CC BY-SA 4.0, recadrée.',58,1296,20,500,'#fff',0,1.2,'opacity:.75'))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1350}); pg.set_content(doc(N,W,FT+b)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    pg.screenshot(path=D+'facebook-barrettali.jpg',type='jpeg',quality=95); br.close()
t="🔴🚁 FLASH - 2 personnes bloquées sur une falaise à Barrettali ont été secourues de nuit par hélicoptère, lundi 28 décembre. L’une était suspendue dans le vide. Elles sont indemnes. (Pompiers de Haute-Corse, photo d’illustration Gzen92, CC BY-SA 4.0)"
print(len(t)+2)
