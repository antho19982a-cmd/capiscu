s=open('/home/claude/flash/demain/v.py').read(); exec(s[:s.index('# 1 avalanche')])
D='/home/claude/flash/barrettali/';a=cv2.imread('/home/claude/rech/res/barrettali/o26.jpg')
h_=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);h_[...,1]=cv2.convertScaleAbs(h_[...,1],alpha=.8);a=cv2.cvtColor(h_,cv2.COLOR_HSV2BGR)
cv2.imwrite(D+'twitter-barrettali.jpg',cv2.resize(a[140:140+2160],(1920,1080),interpolation=cv2.INTER_AREA),[1,95])
c=cv2.resize(a,None,fx=.39,fy=.39,interpolation=cv2.INTER_AREA);c=c[:,110:1190]
u='data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',c,[1,96])[1]).decode()
b=(f'<div style="position:absolute;inset:0;background:#071E22"></div><img src="{u}" style="position:absolute;left:0;top:0">'
 +'<div style="position:absolute;left:0;top:0;width:1080px;height:1350px;background:linear-gradient(0deg,rgb(7,30,34) 0,rgb(7,30,34) 29%,rgba(7,30,34,.97) 38%,rgba(7,30,34,.88) 45%,rgba(7,30,34,.6) 52%,rgba(7,30,34,.2) 58%,rgba(7,30,34,0) 65%)"></div>'
 +f'<div style="position:absolute;right:58px;top:54px;filter:drop-shadow(0 0 8px rgba(0,0,0,.4))">{wm2(40,W)}</div>'
 +T('Lundi 28 décembre 2026',58,668,34,600,'#fff',-.02)
 +T('À Barrettali,<br>2 personnes bloquées<br>sur une falaise sont<br>secourues de nuit',54,714,95,800,K,-.047,1.02)
 +T('L’une était suspendue dans le vide. Elles sont<br>indemnes, selon les pompiers de Haute-Corse',57,1118,43,700,'#fff',-.028,1.18)
 +T('L’hélicoptère Dragon 2B est intervenu après une alerte vers 17 h',58,1230,34,500,'#fff',-.015,1.2,'opacity:.92')
 +T('Pompiers de Haute-Corse. Photo d’illustration prise à Barrettali, Gzen92, Wikimedia Commons, CC BY-SA 4.0, recadrée.',58,1296,20,500,'#fff',0,1.2,'opacity:.8'))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1350}); pg.set_content(doc(N,W,FT+b)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    pg.screenshot(path=D+'facebook-barrettali.jpg',type='jpeg',quality=95); br.close()
t="🔴🚁 FLASH - 2 personnes bloquées sur une falaise à Barrettali ont été secourues de nuit par hélicoptère, lundi 28 décembre. L’une était suspendue dans le vide. Elles sont indemnes. (Pompiers de Haute-Corse, photo d’illustration Gzen92, CC BY-SA 4.0)"
print(len(t)+2)
