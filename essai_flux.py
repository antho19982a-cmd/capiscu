import urllib.request,urllib.robotparser,urllib.parse,re,json
UA='CapiscuVeille/1.0 (+https://capiscu.fr)'
def g(u):
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA,'Accept':'application/rss+xml,application/xml,text/html,*/*'}),timeout=25);return r.status,r.geturl(),r.read(900000).decode('utf8','replace')
F=['https://www.corsenetinfos.corsica/xml/syndication.rss','https://www.revuedepressecorse.org/feed/','https://france3-regions.franceinfo.fr/corse/rss','https://www.ici.fr/rss/corse.xml','https://www.ici.fr/corse/rss.xml','https://www.ici.fr/rss/rcfm/a-la-une.xml','https://www.corsematin.com/rss','https://www.corsematin.com/rss.xml','https://www.alta-frequenza.corsica/rss.xml','https://www.alta-frequenza.corsica/rss','https://www.isula.corsica/xml/syndication.rss','https://www.haute-corse.gouv.fr/syndication/flux/actualites','https://www.corse-du-sud.gouv.fr/syndication/flux/actualites','https://www.prefectures-regions.gouv.fr/corse/rss']
P=['https://www.corsenetinfos.corsica/','https://france3-regions.franceinfo.fr/corse','https://www.ici.fr/rcfm','https://www.ici.fr/corse','https://www.corsematin.com/','https://www.alta-frequenza.corsica/','https://www.isula.corsica/','https://www.haute-corse.gouv.fr/','https://www.corse-du-sud.gouv.fr/']
out=[];rb={}
def ok(u):
    h=urllib.parse.urlsplit(u);b=h.scheme+'://'+h.netloc
    if b not in rb:
        p=urllib.robotparser.RobotFileParser()
        try:p.parse(g(b+'/robots.txt')[2].splitlines());rb[b]=p
        except Exception as e:rb[b]=None;out.append(f'robots {b} {e}')
    return rb[b] is None or rb[b].can_fetch(UA,u)
def essai(u,k):
    if not ok(u):out.append(f'INTERDIT {u}');return
    try:
        s,f,t=g(u);it=re.findall(r'<(?:item|entry)[ >].*?</(?:item|entry)>',t,re.S)
        if k=='p':out.append(f'PAGE {s} {f} {len(t)} flux={set(re.findall(r"""href=["']([^"']*(?:rss|feed|syndication|atom)[^"']*)["']""",t,re.I))}')
        else:
            out.append(f'FLUX {s} {f} items={len(it)}')
            for i in it[:3]:out.append('   '+re.sub(r'\s+',' ',' | '.join(re.findall(r'<(?:title|pubDate|updated|link|dc:date)[^>]*>(.*?)</',i,re.S)))[:260])
    except Exception as e:out.append(f'ERREUR {u} {e}')
for u in F:essai(u,'f')
for u in P:essai(u,'p')
open('res/essai-flux.txt','w').write('\n'.join(out))
