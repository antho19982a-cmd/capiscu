import json,re
S='/home/claude/rech/res/histoire/';L=json.load(open(S+''+__import__('os').environ.get('LOT','lot3')+'.json'));PW=json.load(open(S+'population-wiki.json'))
C={c['n']:c for c in json.load(open('/home/claude/site/src/communes/communes.json'))['c']};Y=[1936,1954,1962,1968,1975,1982,1990,1999,2006,2011,2015,2019,2025]
D=json.load(open('/home/claude/site/attente/temps/donnees/dates.json'))
def pip(x,y,P):
    r=False;n=len(P)//2;j=n-1
    for i in range(n):
        xi,yi,xj,yj=P[2*i],P[2*i+1],P[2*j],P[2*j+1]
        if (yi>y)!=(yj>y) and x<(xj-xi)*(y-yi)/(yj-yi)+xi:r=not r
        j=i
    return r
def dat(k,la,lo):
    return [d for d,_,Q in D[k] for q in Q if pip(lo*1e4,la*1e4,q)][:3]
def old(v):
    k=f'Module:Données/{v}/évolution population';t=PW.get(k) or PW.get(k.replace('’',"'")) or PW.get(v) or ''
    return {int(a):int(b) for a,b in re.findall(r'\[(1[78]\d\d)\] = \{ \["pop"\] = (\d+)',str(t)) if int(a)<1882}
if __name__=='__main__':
    print(len(PW), max(len(C[v]['pop']) for v in L))
    for v,(s,la,lo,w) in L.items():
        o=old(v);p=C[v]['pop'];q=dict(zip(Y,p)) if isinstance(p,list) else p
        print(v,'|',' '.join(f'{a}:{b}' for a,b in sorted(o.items())),'|',' '.join(f'{a}:{b}' for a,b in q.items()),'|',dat('a',la,lo),dat('h',la,lo))
