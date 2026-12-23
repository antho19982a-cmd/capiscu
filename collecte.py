import duckdb,os,urllib.request,urllib.parse,json,traceback
os.makedirs('res',exist_ok=True)
UA={'User-Agent':'capiscu.fr (collecte de données publiques)'}
def dl(u,f):
    with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=600) as a,open(f,'wb') as b:
        while (d:=a.read(1<<20)): b.write(d)
    print(f,os.path.getsize(f))
def etape(n,f):
    print('==',n)
    try: f()
    except Exception: traceback.print_exc()
def insee():
    dl('https://www.data.gouv.fr/api/1/datasets/r/d8cd6491-8284-4434-be53-278929b8099a','/tmp/dc.parquet')
    q=duckdb.connect(); s=q.sql("describe select * from '/tmp/dc.parquet'").fetchall(); print([(x[0],x[1]) for x in s])
    c=[x[0] for x in s]; g=next(x for x in c if x.upper() in('GEO','CODGEO','GEO_CODE')); o=next((x for x in c if x.upper()=='GEO_OBJECT'),g)
    print(q.sql("select * from '/tmp/dc.parquet' limit 3").fetchall())
    w=f"(regexp_matches({g},'^2[AB][0-9]{{3}}$') or {g} in ('2A','2B','94','F','FE','FM','FXX'))"
    print(q.sql(f"select {o},count(*),count(distinct {g}) from '/tmp/dc.parquet' where {w} group by 1").fetchall())
    q.sql(f"copy (select * from '/tmp/dc.parquet' where {w}) to 'res/insee.parquet' (format parquet, compression zstd)"); print(os.path.getsize('res/insee.parquet'))
def dvf():
    for d in ('2A','2B'):
        for a in range(2020,2027):
            try: dl(f'https://files.data.gouv.fr/geo-dvf/latest/csv/{a}/departements/{d}.csv.gz',f'res/dvf-{a}-{d}.csv.gz')
            except Exception as e: print(a,d,e)
def osm():
    q='[out:json][timeout:120];area["ISO3166-2"="FR-20R"]->.a;relation(area.a)["boundary"="administrative"]["admin_level"="8"];out tags;'
    for u in ('https://overpass-api.de/api/interpreter','https://overpass.kumi.systems/api/interpreter'):
        try:
            j=json.load(urllib.request.urlopen(urllib.request.Request(u,data=('data='+urllib.parse.quote(q)).encode(),headers=UA),timeout=180)); print('osm',len(j['elements']))
            if j['elements']: json.dump([e['tags'] for e in j['elements']],open('res/osm.json','w'),ensure_ascii=False); break
        except Exception as e: print(u,e)
def wd():
    q='SELECT ?c ?code ?co ?fr ?alt WHERE { ?c wdt:P374 ?code . FILTER(REGEX(?code,"^2[AB]")) OPTIONAL{?c rdfs:label ?co FILTER(LANG(?co)="co")} OPTIONAL{?c rdfs:label ?fr FILTER(LANG(?fr)="fr")} OPTIONAL{?c wdt:P2044 ?alt} }'
    j=json.load(urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql?format=json&query='+urllib.parse.quote(q),headers=UA),timeout=120))['results']['bindings']; json.dump(j,open('res/wikidata.json','w'),ensure_ascii=False); print('wikidata',len(j))
etape('insee',insee); etape('dvf',dvf); etape('osm',osm); etape('wikidata',wd)
