import urllib.request,urllib.parse,json,re,subprocess,time
O='res/histoire/'
def g(u):
    for k in range(3):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (capiscu.fr, histoire des villages)'}),timeout=90).read()
        except Exception as e:x=e;time.sleep(4)
    print('ECHEC',u[:120],x)
d=json.loads(g('https://fr.wikipedia.org/w/api.php?action=parse&page=Sainte-Lucie-de-Tallano&prop=wikitext&format=json&redirects=1') or b'{}');open(O+'wiki-Sainte_Lucie_de_Tallano.txt','w').write(d.get('parse',{}).get('wikitext',{}).get('*',''))
B='https://www.corse.developpement-durable.gouv.fr/IMG/pdf/'
F={'niolu':B+'3-08-Haute_vallee_du_Golu_-_Niolu.pdf','vecchju':B+'3-10-U_Vecchju.pdf','verge':'https://core.ac.uk/download/224250687.pdf','niolu-article':'https://dialnet.unirioja.es/descarga/articulo/3877896.pdf','tallano':'https://www.isula.corsica/attachment/2724982','hiscod-calacuccia':'https://www.unicaen.fr/hiscod/fr/france/conflits_sociaux69.xml/ead/HISCOD_02740fr.pdf','splann':'https://splann.org/wp-content/uploads/2024/12/241217-Splann-Enquete-mines-U-Levante-salerte-dun-potentiel-projet-dexploitation-du-nickel-des-plages-dAlbu-et-Nonza-copie.pdf','levie-pianu':'https://www.isula.corsica/patrimoine/file/214132','paoli':'https://isula.corsica/attachment/2339708'}
for n,u in F.items():
    r=g(u)
    if r and r[:4]==b'%PDF':open('/tmp/x.pdf','wb').write(r);subprocess.run(['pdftotext','-layout','/tmp/x.pdf',O+n+'.txt']);print(n,len(r))
    elif r:print(n,'pas un pdf',r[:80])
H={'cni-nonza':'https://www.corsenetinfos.corsica/Village-prefere-des-francais-Votez-pour-Nonza_a21484.html','musee-paoli':'https://monumentum.fr/musee-de-france/M0331/morosaglia-musee-pascal-paoli'}
for n,u in H.items():
    r=g(u)
    if r:
        t=re.sub(r'<(script|style).*?</\1>','',r.decode('utf-8','replace'),flags=re.S);t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t));open(O+n+'.txt','w').write(t);print(n,len(t))
