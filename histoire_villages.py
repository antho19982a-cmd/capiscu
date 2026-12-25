# Sources pour l'histoire des villages : monuments (Mérimée, Palissy), population ancienne (EHESS), pages Wikipédia avec leurs références, cartes et photos IGN
import os,csv,urllib.request,urllib.parse,json,math,io,re,time,concurrent.futures as cf
from PIL import Image
UA={'User-Agent':'capiscu.fr (histoire des villages)'};O='res/histoire/';os.makedirs(O,exist_ok=True)
def g(u,t=90):
    for k in range(3):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read()
        except Exception as e:x=e;time.sleep(3)
    print('ECHEC',u[:160],x);return None
def J(u):
    r=g(u)
    try:return json.loads(r)
    except Exception:print('PAS JSON',u[:140]);return None
S3='https://ministere-culture.s3.sbg.io.cloud.ovh.net/'
def tete(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers={**UA,'Range':'bytes=0-900'}),timeout=60) as r:return r.status,r.read(900)
    except Exception as e:return None,str(e)[:80]
for n in('POP/base-merimee.csv','POP/merimee.csv','POP/base-palissy.csv','POP/palissy.csv','POP/merimee_mh.csv','POP/base_merimee.csv'):print(n,tete(S3+n)[0])
for m in('immeubles protégés monuments historiques','objets mobiliers protégés palissy','inventaire général patrimoine merimee'):
    d=J('https://www.data.gouv.fr/api/1/datasets/?page_size=10&'+urllib.parse.urlencode({'q':m}))
    for q in (d or {}).get('data',[]):
        if 'ultur' in str((q.get('organization') or {}).get('name')):print('GOUV',q['title'],[(r['format'],r['url'][:170],r.get('filesize')) for r in q['resources']][:5])
for t in('Bastelica','Centuri','Asco (Haute-Corse)','Asco (France)','Asco','Bastelicaccia','Haut-Asco',"Val d'Ese",'Sampiero Corso'):
    r=g('https://fr.wikipedia.org/w/api.php?'+urllib.parse.urlencode({'action':'parse','page':t,'prop':'wikitext','format':'json','redirects':1}))
    if r:
        d=json.loads(r)
        if 'parse' in d:open(O+'wiki-'+re.sub(r'\W+','_',t)+'.txt','w').write(d['parse']['wikitext']['*']);print('wiki',t,len(d['parse']['wikitext']['*']))
for n,i in(('Bastelica',2847),('Centuri',0),('Asco',0)):
    r=g('http://cassini.ehess.fr/fr/html/fiche.php?select_resultat='+str(i)) if i else None
    if r:open(O+f'ehess-{n}.html','wb').write(r)
W='https://data.geopf.fr/wmts?SERVICE=WMTS&VERSION=1.0.0&REQUEST=GetTile&TILEMATRIXSET=PM&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}&LAYER={l}&STYLE={s}&FORMAT=image/{f}'
E={'terrier':('GEOGRAPHICALGRIDSYSTEMS.TERRIER_V2','nolegend','png',16),'etatmajor':('GEOGRAPHICALGRIDSYSTEMS.ETATMAJOR40','normal','jpeg',15),'1951':('ORTHOIMAGERY.ORTHOPHOTOS.1950-1965','BDORTHOHISTORIQUE','png',17),'2024':('ORTHOIMAGERY.ORTHOPHOTOS2024','normal','jpeg',17)}
P={'bastelica':(42.0017,9.0497,1700),'centuri':(42.9668,9.3520,1300),'centuri-large':(42.9640,9.3620,2600),'asco':(42.4544,9.0331,1100)}
def tu(e,x,y):
    l,s,f,z=E[e];r=g(W.format(l=l,s=s,f=f,z=z,x=x,y=y))
    return Image.open(io.BytesIO(r)).convert('RGB') if r else Image.new('RGB',(256,256),'red')
for n,(la,lo,w) in P.items():
    for e in E:
        z=E[e][3];N=2**z*256;r=w/2/(40075016.7*math.cos(math.radians(la))/N);cx=(lo+180)/360*N;cy=(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N
        a,b,c,d=int((cx-r)//256),int((cy-r)//256),int((cx+r)//256),int((cy+r)//256);K=[(x,y) for x in range(a,c+1) for y in range(b,d+1)];o=Image.new('RGB',((c-a+1)*256,(d-b+1)*256))
        with cf.ThreadPoolExecutor(8) as ex:
            for (x,y),t in zip(K,ex.map(lambda q:tu(e,*q),K)):o.paste(t,((x-a)*256,(y-b)*256))
        o.crop((int(cx-r-a*256),int(cy-r-b*256),int(cx+r-a*256),int(cy+r-b*256))).resize((1200,1200),Image.LANCZOS).save(f'{O}{n}-{e}.jpg',quality=90);print(n,e)
