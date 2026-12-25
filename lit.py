import json,re,sys
R='/home/claude/rech/res/histoire/';W=json.load(open(R+'wiki-lot5.json'));L=json.load(open(R+'lot5.json'))
def cl(t):
    t=re.sub(r'<ref[^>/]*/>','',t);t=re.sub(r'<ref.*?</ref>','',t,flags=re.S);t=re.sub(r'<gallery.*?</gallery>','',t,flags=re.S);t=re.sub(r'<!--.*?-->','',t,flags=re.S)
    t=re.sub(r'\{\{(?:s-|s|sp|s2-|-s)\|([^|}]*)[^}]*\}\}',r'\1e s.',t);t=re.sub(r'\{\{(?:unité|nombre|nobr|date-?|Date|citation|formatnum:?)\|([^{}]*)\}\}',lambda m:m[1].replace('|',' '),t)
    for _ in range(5):t=re.sub(r'\{\{[^{}]*\}\}','',t)
    t=re.sub(r'\{\|.*?\|\}','',t,flags=re.S);t=re.sub(r'\[\[(?:Fichier|File|Image):(?:[^\[\]]|\[\[[^\]]*\]\])*\]\]','',t);t=re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',t);t=re.sub(r"'{2,}",'',t);t=re.sub(r'\[https?:\S+ ?([^\]]*)\]',r'\1',t)
    return re.sub(r'\s*\n\s*','\n',t)
def sec(t,k):
    m=re.search(r'(?m)^==\s*(?:'+k+r')[^=\n]*==\s*$',t)
    if not m:return ''
    n=re.search(r'(?m)^==[^=]',t[m.end():]);return t[m.end():m.end()+(n.start() if n else 99999)]
a,b,H,P=map(int,sys.argv[1:5])
for v in list(L)[a:b]:
    c=[W[k] for k in W if k.replace("'","’").split(' (')[0]==v and 'homonymie' not in W[k][:300]];t=cl(max(c,key=len)) if c else ''
    print('=====',v,len(t));print('H:',re.sub(r'\n',' / ',sec(t,'Histoire'))[:H]);print('P:',re.sub(r'\n',' / ',sec(t,'Lieux|Culture|Patrimoine|Monuments|Culte'))[:P]);print('T:',re.sub(r'\n',' / ',sec(t,'Topon'))[:250] ,'|| PERS:',re.sub(r'\n',' / ',sec(t,'Personn'))[:500])
