import os,re,json
A='/home/claude/site/dist';B='/home/claude/capiscu-repo';J=json.load(open('/tmp/te/v3x.json'))
r=lambda p:re.sub(rb'\?v=[\w.-]+',b'',open(p,'rb').read())
ch=[];img=0
for d,_,F in os.walk(A):
    for f in F:
        p=os.path.join(d,f);q=os.path.join(B,os.path.relpath(p,A))
        if not os.path.exists(q) or r(p)!=r(q):
            n=os.path.relpath(p,A)
            if n.endswith('.webp'):img+=1
            else:ch.append(n)
ok={f'communes/{k}/index.html' for k in J}
print('images',img,'pages',len(ch),'hors lot',[c for c in ch if c not in ok][:20],'manquantes',ok-set(ch))
