from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in((390,844),(1440,900)):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if w<500 else 1,has_touch=w<500,is_mobile=w<500);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)));g.on('response',lambda r:E.append(r.url) if r.status>=400 else None)
        for v in('sartene','piana','vico','sollacaro','tolla','corte','brando','corbara','porta','vivario'):
            g.goto(f'http://localhost:8123/communes/{v}/');g.wait_for_timeout(300);g.add_style_tag(content='header{position:static!important}');e=g.locator('.hi');e.scroll_into_view_if_needed();g.wait_for_timeout(500)
            g.screenshot(path=f'/tmp/te/hi-{v}-{w}.png',full_page=True,clip=(lambda q:{'x':0,'y':max(0,q['y']-20),'width':w,'height':q['height']+190})(g.evaluate("()=>{const r=document.querySelector('.hi').getBoundingClientRect();return{y:r.top+scrollY,height:r.height}}")))
            print(w,v,g.evaluate('document.documentElement.scrollWidth'),E,g.evaluate("document.querySelector('.hi').offsetHeight"))
            for i in(1,2):
                g.locator('.hvb label').nth(i).click();g.wait_for_timeout(700)
                g.locator('.hv').screenshot(path=f'/tmp/te/hv-{v}-{w}-{i}.png')
    b.close()
