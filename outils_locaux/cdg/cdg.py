s=open('/home/claude/flash/demain/v.py').read(); exec(s[:s.index('# 1 avalanche')])
D='/home/claude/flash/cdg/';a=cv2.imread('/home/claude/rech/res/ajaccio/o10.jpg');print(a.shape);H,W_=a.shape[:2]
hw=int(W_*9/16);y=max(0,int((H-hw)*.45));cv2.imwrite(D+'twitter-cdg.jpg',cv2.resize(a[y:y+hw],(1920,1080),interpolation=cv2.INTER_AREA),[1,95])
f=1350/H*1.0;c=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);x=int(CX*(c.shape[1]-1080)) if 'CX' in globals() else int(.52*(c.shape[1]-1080))
z=np.full((1350,1080,3),0,np.uint8);dy=190;q=c[dy:,x:x+1080];z[:q.shape[0]]=q
u='data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',z,[1,96])[1]).decode()
F0='7,24,28'
b=(f'<div style="position:absolute;inset:0;background:rgb({F0})"></div><img src="{u}" style="position:absolute;left:0;top:0">'
 f'<div style="position:absolute;inset:0;background:linear-gradient(0deg,rgb({F0}) 0,rgb({F0}) 25%,rgba({F0},.96) 33%,rgba({F0},.84) 41%,rgba({F0},.55) 49%,rgba({F0},.2) 57%,rgba({F0},0) 66%)"></div>'
 f'<div style="position:absolute;right:58px;top:54px;filter:drop-shadow(0 0 8px rgba(0,0,0,.45))">{wm2(44,W)}</div>'
 +T(f'L’ex-directrice d’un centre<br>public d’Ajaccio a touché<br><span style="color:{K}">241 411 € brut en 2024</span>',55,806,85,800,'#fff',-.047,1.05,'text-shadow:0 2px 24px rgba(0,0,0,.4)')
 +T('La chambre régionale des comptes estime à<br>600 000 € les irrégularités liées à sa rémunération<br>en 5 ans. L’ex-directrice conteste.',58,1100,41,600,'#fff',-.022,1.22)
 +T('Chambre régionale des comptes, 22 décembre 2026. Photo d’illustration Isiwal, Wikimedia, CC BY-SA 3.0, recadrée.',58,1298,18,500,'#fff',0,1.2,'opacity:.8'))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1350}); pg.set_content(doc(N,W,FT+b)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    pg.screenshot(path=D+'facebook-cdg.jpg',type='jpeg',quality=95); br.close()
t='🔴💶 INFO - L’ex-directrice du centre de gestion de la fonction publique de Corse-du-Sud a touché 241 411 € brut en 2024. La chambre des comptes estime à 600 000 € les irrégularités en 5 ans. Elle conteste. (Chambre régionale des comptes, photo Isiwal, CC BY-SA 3.0)'
print(len(t)+2)
