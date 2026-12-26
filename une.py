import subprocess,sys,os,json,time
subprocess.run([sys.executable,'-m','pip','install','-q','playwright','pillow'],check=True)
subprocess.run([sys.executable,'-m','playwright','install','--with-deps','webkit'],check=True)
from playwright.sync_api import sync_playwright
from PIL import Image
os.makedirs('res/safari',exist_ok=True);R={}
time.sleep(60)
with sync_playwright() as p:
    b=p.webkit.launch()
    c=b.new_context(**{k:v for k,v in p.devices['iPhone 14 Pro'].items() if k!='default_browser_type'})
    for n,u in (('baleines','/baleines/'),('accueil','/'),('decryptages','/decryptages/')):
        g=c.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)));g.goto('https://capiscu.fr'+u+'?t='+str(int(time.time())),wait_until='load');g.wait_for_timeout(1500)
        g.screenshot(path=f'res/safari/{n}-haut.png')
        h=g.evaluate('document.documentElement.scrollHeight');y=0
        while y<h: g.evaluate(f'scrollTo(0,{y})');g.wait_for_timeout(150);y+=600
        g.evaluate('scrollTo(0,0)');g.wait_for_timeout(500);k=0;L=[]
        g.add_style_tag(content='header{position:static!important}')
        y=0
        while y<h:
            g.evaluate(f'scrollTo(0,{y})');g.wait_for_timeout(200);f=f'/tmp/{n}{k}.png';g.screenshot(path=f);L.append((g.evaluate('scrollY'),f));y+=g.viewport_size['height'];k+=1
        W=g.viewport_size['width'];s=Image.open(L[0][1]).width/W;P=Image.new('RGB',(W,h))
        for yy,f in L:
            i=Image.open(f).convert('RGB');i=i.resize((W,round(i.height/s)));P.paste(i,(0,int(yy)))
        P.save(f'res/safari/{n}.jpg',quality=82)
        R[n]={'h':h,'w':g.evaluate('document.documentElement.scrollWidth'),'err':e,'corrige':'<defs><path id="bln"' in g.content()}
        if n=='baleines':
            g.click('#ov button[data-v="22"]');R['curseur']=[g.inner_text('#ov1'),g.inner_text('#ov2')]
    b.close()
json.dump(R,open('res/safari/res.json','w'),ensure_ascii=False)
