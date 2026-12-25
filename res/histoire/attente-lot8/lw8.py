import sys,re,json
A,B=int(sys.argv[1]),int(sys.argv[2]);sys.argv=['x','0','0','0','0']
s=open('/tmp/te/lit.py').read().replace('lot6','lot8');ns={};exec(s,ns);W=ns['W'];cl=ns['cl'];L=json.load(open('/home/claude/rech/res/histoire/lot8.json'))
KEY=r'(1[0-9]{3}|[XVI]{2,5}e|siècle|histor|église|chapelle|couvent|tour|château|légend|tradition|né |née |mine|usine|therm|résist|général|évêque|pont|moulin|menhir|dolmen|préhist|romain|bataille|bandit|fondé|détruit|abandonn)'
BAD=r'(ccupation des sols|forêts \(|milieux à|espaces ouverts|diocèse d.Ajaccio|littorale au sens|altitude moyenne|affluent|ligne de crête|Catégorie|Insee|densité|unité urbaine|catégorisée|canton|climat|température|Köppen|maire |maires|élection|scrutin|route départementale|limit|D \d|séisme|météo|recens|intercommunal|suffrage|zone de|risque|bibliogr|ISBN|pluvi|précipit)'
for v in list(L)[A:B]:
    c=[W[k] for k in W if k.replace("'","’").split(' (')[0]==v];kk=[k for k in W if k.replace("'","’").split(' (')[0]==v];hc=[k for k in kk if '(Haute-Corse)' in k or '(Corse-du-Sud)' in k or '(commune)' in k];t=cl(W[max(hc or kk,key=lambda k:len(W[k]))]) if kk else ''
    print('\n#####',v,len(t));n=0
    for p in re.split(r'\n+',t):
        p=re.sub(r'\s+',' ',p).strip(' *')
        if len(p)<30 or not re.search(KEY,p) or re.search(BAD,p):continue
        for ph in ([p] if len(p)<900 else [p[:900]]):
            if n+len(ph)>5200:break
            n+=len(ph);print(' -',ph)
