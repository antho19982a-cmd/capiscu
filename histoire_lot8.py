# Lot 1 : 10 villages. Wikipédia (pour les pistes et les références), population, atlas des paysages de la DREAL, cartes et photos IGN
import os,urllib.request,urllib.parse,json,math,io,re,time,subprocess,concurrent.futures as cf
from PIL import Image
UA={'User-Agent':'capiscu.fr (histoire des villages)'};O='res/histoire/'
def g(u,t=90):
    for k in range(3):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read()
        except Exception as e:x=e;time.sleep(3)
    print('ECHEC',u[:160],x);return None
L=json.load(open(O+'lot8.json'));A='https://fr.wikipedia.org/w/api.php?'
def Q(T):
    time.sleep(6)
    for k in range(4):
        r=g(A+urllib.parse.urlencode({'action':'query','prop':'revisions','rvprop':'content','rvslots':'main','titles':'|'.join(T),'format':'json','formatversion':2,'redirects':1,'maxlag':5}))
        if r:
            q=json.loads(r).get('query',{});al={x['to']:x['from'] for x in q.get('redirects',[])}
            return {al.get(p['title'],p['title']):p['revisions'][0]['slots']['main']['content'] for p in q.get('pages',[]) if 'revisions' in p}
        time.sleep(40)
    return {}
PW=json.load(open(O+'population-wiki.json'));C=[c for c in json.load(open(O+'noms.json')) if f'Module:Données/{c}/évolution population' not in PW]
for i in range(0,len(C),25):PW.update(Q([f"Module:Données/{c.replace('’',chr(39))}/évolution population" for c in C[i:i+25]]))
json.dump(PW,open(O+'population-wiki.json','w'),ensure_ascii=False);print('populations',len(PW))
X={};T=[v.replace('’',"'") for v in L]
T=T+[f'{t} ({d})' for t in T for d in('Haute-Corse','Corse-du-Sud','commune')]
for i in range(0,len(T),8):X.update(Q(T[i:i+8]))
json.dump(X,open(O+'wiki-lot8.json','w'),ensure_ascii=False);print('wiki',len(X))
W='https://data.geopf.fr/wmts?SERVICE=WMTS&VERSION=1.0.0&REQUEST=GetTile&TILEMATRIXSET=PM&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}&LAYER={l}&STYLE={s}&FORMAT=image/{f}'
E={'terrier':('GEOGRAPHICALGRIDSYSTEMS.TERRIER_V2','nolegend','png',16),'1951':('ORTHOIMAGERY.ORTHOPHOTOS.1950-1965','BDORTHOHISTORIQUE','png',17),'2024':('ORTHOIMAGERY.ORTHOPHOTOS2024','normal','jpeg',17)}
P={s:(la,lo,q) for s,la,lo,q in L.values()}
def tu(e,x,y):
    l,s,f,z=E[e];r=g(W.format(l=l,s=s,f=f,z=z,x=x,y=y))
    return Image.open(io.BytesIO(r)).convert('RGB') if r else Image.new('RGB',(256,256),'red')
for n,(la,lo,w) in P.items():
    for e in E:
        z=E[e][3];N=2**z*256;r=w/2/(40075016.7*math.cos(math.radians(la))/N);cx=(lo+180)/360*N;cy=(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N
        a,b,c,d=int((cx-r)//256),int((cy-r)//256),int((cx+r)//256),int((cy+r)//256);K=[(x,y) for x in range(a,c+1) for y in range(b,d+1)];o=Image.new('RGB',((c-a+1)*256,(d-b+1)*256))
        with cf.ThreadPoolExecutor(8) as ex:
            for (x,y),t in zip(K,ex.map(lambda q:tu(e,*q),K)):o.paste(t,((x-a)*256,(y-b)*256))
        o.crop((int(cx-r-a*256),int(cy-r-b*256),int(cx+r-a*256),int(cy+r-b*256))).resize((1200,1200),Image.LANCZOS).save(f'{O}{n}-{e}.jpg',quality=88);
