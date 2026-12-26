import re,os,urllib.request,json,html
D='res/l181';os.makedirs(D,exist_ok=True)
H={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36'}
def g(u):return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=60).read()
P=['https://www.longitude181.org/2026/11/27/tribune-navires-grande-vitesse-fin-des-cetaces-en-mediterranee/','https://www.longitude181.org/2026/09/09/pas-de-navire-grande-vitesse-dans-sanctuaire-pelagos/']
L=[];n=0;vu=set()
for i,p in enumerate(P):
    try:t=g(p).decode('utf8','ignore')
    except Exception as e:L.append({'page':p,'err':str(e)});continue
    open(f'{D}/page{i}.html','w').write(t)
    for m in re.finditer(r'<img[^>]+>',t):
        k=m.group(0);s=re.search(r'(?:data-src|src)="([^"]+)"',k);a=re.search(r'alt="([^"]*)"',k);ss=re.search(r'srcset="([^"]+)"',k)
        if not s:continue
        u=html.unescape(s.group(1));a=html.unescape(a.group(1)) if a else ''
        if not re.search(r'\.(jpe?g|png|webp)',u,re.I) or 'uploads' not in u:continue
        full=re.sub(r'-\d+x\d+(?=\.\w+$)','',u.split('?')[0])
        if full in vu:continue
        vu.add(full);suite=re.sub(r'<[^>]+>',' ',t[m.end():m.end()+900]);r={'page':i,'url':full,'alt':a,'suite':' '.join(html.unescape(suite).split())[:260]}
        for v in (full,u):
            try:
                b=g(v);f=f'{D}/{n:02d}.img';open(f,'wb').write(b);r['f']=f;r['ko']=len(b)//1024;break
            except Exception as e:r['err']=str(e)
        n+=1;L.append(r)
json.dump(L,open(f'{D}/liste.json','w'),ensure_ascii=False,indent=1)
