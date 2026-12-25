import urllib.request,csv,io,json,os
O='res/histoire/';os.makedirs(O,exist_ok=True);S='https://ministere-culture.s3.sbg.io.cloud.ovh.net/POP/';csv.field_size_limit(10**9)
for n in('merimee','palissy'):
    r=urllib.request.urlopen(urllib.request.Request(S+n+'.csv',headers={'User-Agent':'capiscu.fr'}),timeout=300)
    t=io.TextIOWrapper(r,encoding='utf-8-sig',errors='replace',newline='');l=t.readline();sep='|' if l.count('|')>5 else ';' if l.count(';')>l.count(',') else ','
    H=next(csv.reader([l],delimiter=sep));print(n,sep,H);R=[]
    for q in csv.reader(t,delimiter=sep):
        if len(q)<5 or 'Corse' not in '|'.join(q):continue
        d={k:v for k,v in zip(H,q) if v}
        if any(k.upper() in('REG','REGION') and 'Corse' in str(v) for k,v in d.items()) or 'Corse-du-Sud' in str(d) or 'Haute-Corse' in str(d):R.append({k:v[:1500] for k,v in d.items()})
    print(n,len(R));json.dump(R,open(O+n+'-corse.json','w'),ensure_ascii=False)
