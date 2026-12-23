import re,sys
sys.path.insert(0,'/home/claude/work')
F='/home/claude/logos/node_modules/@fontsource/figtree/files/'
font=''.join(f"@font-face{{font-family:Figtree;font-weight:{w};src:url('file://{F}figtree-latin-{w}-normal.woff2') format('woff2');unicode-range:U+0000-00FF,U+0152-0153,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212}}@font-face{{font-family:Figtree;font-weight:{w};src:url('file://{F}figtree-latin-ext-{w}-normal.woff2') format('woff2');unicode-range:U+0100-0151,U+0154-024F}}" for w in (500,600,700,800))
src=open('/home/claude/work/p_da.py',encoding='utf-8').read()
m=re.search(r'^(def som4|som4=).*?(?=^\S)',src,re.S|re.M)
v=open('/home/claude/work/v2.py',encoding='utf-8').read()
ns={}
head=src[:src.index('# identité')]
exec(head,ns)
exec(v[v.index('def wm2'):v.index('def corps')],ns)
wm2=ns['wm2']; N,W,K,B='#0A3439','#FFFFFF','#FF6B5A','#CDE7EA'
def doc(bg,fg,x): return f'<!doctype html><html lang="fr"><meta charset="utf-8"><style>{font}*{{box-sizing:border-box}}body{{margin:0}}h1,p{{margin:0}}.a{{position:absolute}}</style><div style="position:relative;width:1080px;height:1350px;overflow:hidden;background:{bg};color:{fg};font-family:Figtree;-webkit-font-smoothing:antialiased">{x}</div></html>'
# 1. le nom, vue d'Ajaccio
s=open('/home/claude/logos/b5.svg',encoding='utf-8').read()
z=1.72; vw=1080/z; vh=1350/z; x0=969-vw*.60; y0=430-1030/z
s=s.replace('width="1500" height="500" viewBox="0 0 1500 500"',f'width="1080" height="1350" viewBox="{x0:.1f} {y0:.1f} {vw:.1f} {vh:.1f}"',1)
s=s.replace('<rect width="1500" height="500" fill="url(#ciel)"/>','<rect y="-300" width="1500" height="900" fill="url(#ciel)"/>',1)
s=s.replace('id="ciel" gradientUnits="userSpaceOnUse" x1="0" y1="0"','id="ciel" gradientUnits="userSpaceOnUse" x1="0" y1="-140"',1)
s=s.replace('<rect y="430" width="1500" height="70" fill="url(#mer)"/>','<rect y="430" width="1500" height="260" fill="url(#mer)"/>',1).replace('id="mer" gradientUnits="userSpaceOnUse" x1="0" y1="430" x2="0" y2="500"','id="mer" gradientUnits="userSpaceOnUse" x1="0" y1="430" x2="0" y2="560"',1)
p1=doc(N,N,f'<div class="a" style="left:0;top:0">{s}</div><div class="a" style="left:72px;top:92px">{wm2(236,N)}</div><p class="a" style="left:80px;top:352px;font-size:62px;line-height:1.15;font-weight:600;letter-spacing:-.02em">« Je comprends », en corse.</p><p class="a" style="left:72px;bottom:76px;font-size:66px;line-height:1.08;font-weight:700;letter-spacing:-.025em;color:{W}">Mieux comprendre<br>l’actualité en Corse.</p>')
# 2. le train
c=open('/home/claude/capiscu/project/P-Carte.dc.html',encoding='utf-8').read()
c=c[c.index('</helmet>')+9:c.index('</x-dc>')]
svg=c[c.index('<svg role="img" aria-label="Carte'):]; svg=svg[:svg.index('</svg>')+6]
lab=lambda t,pos,col=W,sz=32:f'<span class="a" style="{pos};font-size:{sz}px;line-height:1.1;font-weight:700;color:{col};white-space:nowrap">{t}</span>'
labs=lab('Ponte-Leccia','right:297px;top:474px')+lab('Corte','left:815px;top:565px')+lab('Vizzavona','left:807px;top:698px')+lab('Ajaccio','left:620px;top:838px')+lab('Calvi','left:578px;top:421px')+lab('Bastia','left:968px;top:250px',N)
p2=doc('#A3D3DA',N,f'<div class="a" style="left:-36px;top:0;width:1080px;height:1350px">{svg}{labs}</div>'+f'<div class="a" style="left:72px;top:72px">{wm2(56,N)}</div><h1 class="a" style="left:72px;top:176px;font-size:88px;line-height:1;font-weight:700;letter-spacing:-.035em">Le train<br>corse en<br>une carte</h1><div class="a" style="left:72px;bottom:72px;width:470px"><div style="font-size:112px;line-height:.95;font-weight:700;letter-spacing:-.04em">232 km</div><p style="margin-top:16px;font-size:34px;line-height:1.3;font-weight:500">Deux lignes, une seule gare<br>où elles se rejoignent :<br><b style="font-weight:700">Ponte-Leccia.</b></p><p style="margin-top:22px;font-size:26px;line-height:1.3;font-weight:500">Tracé simplifié.<br>Source : Collectivité de Corse</p></div>')
# 3. la population
ligne=lambda n,t,col:f'<div style="display:flex;align-items:center;border-top:3px solid rgba(205,231,234,.28);padding:26px 0 30px"><span style="width:390px;font-size:104px;line-height:1;font-weight:700;letter-spacing:-.04em;color:{col};white-space:nowrap">{n}</span><span style="font-size:42px;line-height:1.2;font-weight:500">{t}</span></div>'
p3=doc(N,W,f'<div class="a" style="left:72px;top:72px">{wm2(56,W)}</div><div class="a" style="left:72px;right:72px;top:228px"><h1 style="margin-left:-10px;font-size:282px;line-height:.95;font-weight:700;letter-spacing:-.05em;white-space:nowrap">+3 383</h1><p style="margin-top:22px;font-size:58px;line-height:1.14;font-weight:600;letter-spacing:-.015em">habitants en Corse en un an.<br>Voici pourquoi.</p></div><div class="a" style="left:72px;right:72px;top:742px">{ligne("−1 200","Plus de décès<br>que de naissances",B)}{ligne("+4 583","Plus d’arrivées<br>que de départs",K)}</div><p class="a" style="left:72px;bottom:72px;font-size:30px;line-height:1.35;font-weight:500">Année 2025, chiffres provisoires.<br>Source : Insee, avril 2026</p>')
for i,p in enumerate((p1,p2,p3),1): open(f'/home/claude/posts/p{i}.html','w',encoding='utf-8').write(p)
