# Fiches de l'Inventaire (POP, ministère de la Culture) citées dans les articles des communes du lot. On respecte robots.txt et on va doucement.
import json,re,time,urllib.request,urllib.robotparser,html
U='https://pop.culture.gouv.fr/';A='capiscu.fr (histoire des villages)'
r=urllib.robotparser.RobotFileParser(U+'robots.txt');r.read();print('robots ok',r.can_fetch(A,U+'notice/merimee/IA2B000694'))
W=json.load(open('res/histoire/wiki-lot7.json'));R={}
for k,t in W.items():
    for b,i in re.findall(r'Base (Mérimée|Palissy)\s*\|\s*(?:1=)?([IP][AM]\w{6,10})',t):R.setdefault(i,('merimee' if b[0]=='M' else 'palissy',k))
print('fiches citées',len(R));O={}
for n,(i,(b,k)) in enumerate(sorted(R.items())):
    u=f'{U}notice/{b}/{i}'
    if not r.can_fetch(A,u) or n>700:continue
    for e in range(2):
        try:
            h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':A}),timeout=60).read().decode('utf8','replace')
            h=re.sub(r'<(script|style)[\s\S]*?</\1>','',h);t=html.unescape(re.sub(r'\s*\n\s*','\n',re.sub(r'<[^>]+>','\n',h)));a=t.find('Référence de la notice');O[i]={'k':k,'t':t[a:a+3500] if a>=0 else t[:3500]};break
        except Exception as x:
            if e:print('ECHEC',i,x)
            time.sleep(3)
    time.sleep(.7)
json.dump(O,open('res/histoire/pop-lot7.json','w'),ensure_ascii=False);print('fiches lues',len(O))
