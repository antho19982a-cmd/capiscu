# Textes d'origine à relire, et population depuis 1800 (EHESS et Insee, relevés par Wikipédia) pour les 360 communes
import os,json,re,time,subprocess,urllib.request,urllib.parse
O='res/histoire/';os.makedirs(O,exist_ok=True);UA={'User-Agent':'Mozilla/5.0 (capiscu.fr, histoire des villages)'}
def g(u,t=120):
    for k in range(3):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read()
        except Exception as e:x=e;time.sleep(3)
    print('ECHEC',u[:150],x)
D={'bigot':'https://ouvriersdeuxmondes.huma-num.fr/monographie/paysans-corses-communaute-porchers-bergers-montagnes-bastelica-64/download/pdf','trojani':'https://bucullezzione.univ-corse.fr/files/original/b3612b90f6271cdc065f7e391aa5fa79456b9380.pdf','tableau':'https://archives.isula.corsica/Internet_THOT/pdf/Tableau%20des%20communes%20de%20Corse.pdf','caccia':'https://www.corse.developpement-durable.gouv.fr/IMG/pdf/3-05-Caccia.pdf'}
for n,u in D.items():
    r=g(u)
    if r:open('/tmp/'+n+'.pdf','wb').write(r);subprocess.run(['pdftotext','-layout','/tmp/'+n+'.pdf',O+n+'.txt']);print(n,len(r),os.path.getsize(O+n+'.txt'))
for n,u in {'ofb':'https://ofb.gouv.fr/la-reserve-de-chasse-et-de-faune-sauvage-ascu-asco','liccia':'https://www.corsenetinfos.corsica/Bastia-L-inventaire-du-patrimoine-de-Centuri-de-Jean-Christophe-Liccia_a7678.html','ski':'https://www.corsenetinfos.corsica/Quel-avenir-pour-les-stations-de-ski-en-Corse_a75791.html','meteorite':'https://www.lpi.usra.edu/meteor/metbull.php?sea=Asco&sfor=names&stype=exact'}.items():
    r=g(u)
    if r:
        t=r.decode('utf-8','replace');t=re.sub(r'<(script|style).*?</\1>','',t,flags=re.S);t=re.sub(r'<[^>]+>',' ',t);t=re.sub(r'[ \t]+',' ',t);t=re.sub(r'\n\s*\n+','\n',t);open(O+n+'.txt','w').write(t);print(n,len(t))
r=g('https://gutendex.com/books/?search=boswell%20corsica')
for b in json.loads(r or b'{"results":[]}')['results']:
    print(b['id'],b['title']);u=[v for k,v in b['formats'].items() if 'text/plain' in k]
    if u:open(O+f"boswell-{b['id']}.txt",'wb').write(g(u[0]) or b'')
W='https://fr.wikipedia.org/w/api.php?'
def pages(T):
    d=json.loads(g(W+urllib.parse.urlencode({'action':'query','prop':'revisions','rvprop':'content','rvslots':'main','titles':'|'.join(T),'format':'json','formatversion':2,'redirects':1})) or b'{}')
    return {p['title']:p['revisions'][0]['slots']['main']['content'] for p in d.get('query',{}).get('pages',[]) if 'revisions' in p}
for q in('Bastelica/évolution population','Données/Bastelica/évolution population','Bastelica évolution population'):
    d=json.loads(g(W+urllib.parse.urlencode({'action':'query','list':'search','srsearch':q,'srnamespace':'828|10','format':'json'})));print(q,[x['title'] for x in d['query']['search']][:6])
C=json.load(open('res/histoire/noms.json'));P={}
for i in range(0,len(C),40):
    P.update(pages([f'Module:Données/{c}/évolution population' for c in C[i:i+40]]))
print('modules',len(P));json.dump(P,open(O+'population-wiki.json','w'),ensure_ascii=False)
