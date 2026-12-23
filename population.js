(()=>{// ---- outils communs
const $=i=>document.getElementById(i),nb=n=>n.toLocaleString('fr-FR').replace(/\s/g,' '),h=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),maj=s=>s[0].toUpperCase()+s.slice(1),
quand=(d,o)=>new Intl.DateTimeFormat('fr-FR',{timeZone:'Europe/Paris',...o}).format(d),heure=d=>quand(d,{hour:'2-digit',minute:'2-digit'}).replace(/^0/,'').replace(':','\u00a0h\u00a0').replace(/\u00a000$/,''),
paris=s=>{const u=new Date(s.slice(0,16)+':00Z'),p=quand(u,{hour:'2-digit',hourCycle:'h23'}).replace(/\D/g,'');return new Date(u-((+p-u.getUTCHours()+24)%24)*36e5)},
sa=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z]+/g,' ').trim(),deg=t=>String(Math.round(t)||0).replace('-','−')+'°',et=a=>a.length<2?a[0]:a.slice(0,-1).join(', ')+' et '+a.at(-1);
// ---- recherche d'une commune. L = [nom, habitants], de la plus peuplée à la moins peuplée
const chercher=(L,choix)=>{const cle=L.map(c=>sa(c[0])),q=$('q'),o=$('o');let sel=0,li=[];const fin=()=>{o.hidden=true;q.setAttribute('aria-expanded','false')},
liste=()=>{const s=sa(q.value);if(!s)return fin();li=cle.map((c,i)=>[c.startsWith(s)?0:(' '+c).includes(' '+s)?1:c.includes(s)?2:9,i]).filter(x=>x[0]<9).sort((a,b)=>a[0]-b[0]||a[1]-b[1]).slice(0,5).map(x=>x[1]);sel=0;
o.innerHTML=li.length?li.map((i,j)=>`<button type="button" data-i="${i}" class="${j?'':'on'}"><span>${L[i][0]}</span><span>${nb(L[i][1])}</span></button>`).join(''):'<button type="button" disabled>Aucune commune trouvée</button>';o.hidden=false;q.setAttribute('aria-expanded','true')},
pick=i=>{q.value='';fin();q.blur();choix(L[i][0])};
q.addEventListener('input',liste);q.addEventListener('keydown',e=>{if(o.hidden||!li.length)return;if(e.key==='Enter'){e.preventDefault();pick(li[sel])}else if(e.key==='Escape')fin();else if(/^Arrow(Up|Down)$/.test(e.key)){e.preventDefault();sel=(sel+(e.key==='ArrowDown'?1:-1)+li.length)%li.length;[...o.children].forEach((b,j)=>b.classList.toggle('on',j===sel))}});
o.addEventListener('click',e=>{const b=e.target.closest('[data-i]');b&&pick(+b.dataset.i)});
document.addEventListener('pointerdown',e=>e.target.closest('.ch')||fin())},slug=n=>sa(n).replace(/^l (?=ile rousse$)|^la (?=porta$)/,'').replaceAll(' ','-');
// ---- compteur : dernière estimation de l'Insee, puis le rythme de 2025 (naissances - décès + arrivées - départs)
const BASE=365636,T0=Date.UTC(2025,11,31,23),AN_S=31557600,NAI=2300,DEC=3500,MIG=4583,PAR=(NAI-DEC+MIG)/AN_S/1000,
compteur=()=>{const x=BASE+(Date.now()-T0)*PAR,s=Math.floor((1-x%1)/PAR/1000);$('c').textContent=nb(Math.floor(x));$('nx').textContent=(s>=3600?Math.floor(s/3600)+' h ':'')+String(Math.floor(s/60)%60).padStart(2,'0')+' min '+String(s%60).padStart(2,'0')+' s'};
compteur();setInterval(compteur,1000);
$('cx').addEventListener('input',e=>$('cmp').style.setProperty('--x',e.target.value+'%'));
// ---- page population : carte zoomable, courbe, classements
{const an=+quand(new Date,{year:'numeric'}),t0=+paris(an+'-01-01T00:00'),maj3=()=>[['t1',NAI],['t2',DEC],['t3',MIG]].forEach(([i,v])=>$(i).textContent=nb(Math.floor((Date.now()-t0)/AN_S/1000*v)));maj3();setInterval(maj3,20000)}
const D=ANS.length-1,[,,LM,HM]=VB.split(' ').map(Number),TOT=ANS.map((_,j)=>COMMUNES.reduce((s,c)=>s+c[1][j],0)),KM=COMMUNES.reduce((s,c)=>s+c[4],0),borne=(x,a,b)=>Math.max(a,Math.min(b,x)),fixe=matchMedia('(prefers-reduced-motion:reduce)').matches,
ORD=COMMUNES.map((c,i)=>i).sort((a,b)=>COMMUNES[b][1][D]-COMMUNES[a][1][D]),CH=COMMUNES.map(c=>new Path2D(c[2])),TR=new Path2D,TF=new Path2D,
// contours allégés pour la vue d'ensemble : un point sur deux ou trois suffit
CL=COMMUNES.map((c,i)=>{TF.addPath(CH[i]);let d='';for(const m of c[2].matchAll(/M(\d+) (\d+)l([^z]*)/g)){let x=+m[1],y=+m[2],a=x,b=y,q=`M${x} ${y}`,n=1;const v=m[3].match(/-?\d+/g).map(Number);for(let i=0;i<v.length;i+=2){x+=v[i];y+=v[i+1];if(Math.abs(x-a)+Math.abs(y-b)>26){q+=`L${x} ${y}`;a=x;b=y;n++}}if(n>2)d+=q+'z'}const p=new Path2D(d);TR.addPath(p);return p}),
BO=COMMUNES.map(c=>{let x=0,y=0,a=1e9,b=1e9,d=0,e=0;for(const m of c[2].matchAll(/M(\d+) (\d+)l([^z]*)/g)){x=+m[1];y=+m[2];const v=m[3].match(/-?\d+/g).map(Number);a=Math.min(a,x);b=Math.min(b,y);d=Math.max(d,x);e=Math.max(e,y);for(let i=0;i<v.length;i+=2){x+=v[i];y+=v[i+1];a=Math.min(a,x);b=Math.min(b,y);d=Math.max(d,x);e=Math.max(e,y)}}return[a,b,d,e]}),
val=(p,j)=>{const i=Math.min(Math.floor(j),D-1);return p[i]+(p[i+1]-p[i])*(j-i)},hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),rampe=(S,x)=>{if(x<=S[0][0])return S[0][2];for(let i=1;i<S.length;i++)if(x<=S[i][0]){const u=(x-S[i-1][0])/(S[i][0]-S[i-1][0]),a=S[i-1][1],b=S[i][1];return`rgb(${a.map((v,k)=>Math.round(v+(b[k]-v)*u))})`}return S.at(-1)[2]},R=S=>S.map(([x,c])=>[x,hx(c),c]),
RH=R([[1,'#1C5C66'],[2,'#2E8492'],[3,'#74BECA'],[3.7,'#DDF1F3'],[4.35,'#FF6B5A']]),RE=R([[-1.3,'#FF6B5A'],[-.35,'#B4685F'],[0,'#3A6A71'],[.45,'#5FAFBC'],[1.6,'#E4F5F6']]),
pct=q=>(q>0?'+':q<0?'−':'')+(Math.abs(q)<9.95?Math.abs(q).toFixed(1).replace('.',','):nb(Math.round(Math.abs(q))))+'\u00a0%',evo=(p,j)=>{const r=p[D]/p[j];return r===1?'stable':r>=3?'×'+(r<9.95?r.toFixed(1).replace('.',',').replace(',0',''):Math.round(r)):pct((r-1)*100)};
const GV=['Ajaccio','Bastia','Porto-Vecchio','Corte','Calvi','Bonifacio','Propriano','Ghisonaccia','L’Île-Rousse','Saint-Florent','Aléria'].map(n=>COMMUNES.findIndex(c=>c[0]===n)).filter(i=>i>=0);
let mode='h',an=D,sel=-1,sur=-1;
// ---- dessin
const cv=$('ca'),cx=cv.getContext('2d'),om=new Image;let L=0,H=0,HC=0,dp=1,fit=1,att=0;const Z={k:1,x:LM/2,y:HM/2},ech=()=>fit*Z.k;om.onload=()=>dem();om.src='/img/ombre.webp';
const cale=()=>{Z.k=borne(Z.k,1,16);const w=L/2/ech(),h=HC/ech(),b=(v,m,T)=>borne(v,Math.min(T/2,m*.55),Math.max(T/2,T-m*.55));Z.x=b(Z.x,w,LM);Z.y=b(Z.y,h,HM);const z=Z.k>1.02;cv.classList.toggle('zz',z);$('zr').hidden=!z},
dem=()=>{att||(att=requestAnimationFrame(dessine))},taille=()=>{const r=$('cb').getBoundingClientRect();L=r.width;H=r.height;HC=(H-34)/2;dp=Math.min(devicePixelRatio||1,dmax);cv.width=L*dp;cv.height=H*dp;fit=Math.min(L*.95/LM,(H-52)/HM);cale();dem()},
LA=COMMUNES.map(()=>({})),larg=(i,t,f,k)=>{const m=LA[i];if(m[k+t])return m[k+t];cx.font=f;return m[k+t]=cx.measureText(t).width};
// si le téléphone peine, on dessine un peu moins fin
let lent=0,dmax=2.5;
const dessine=()=>{att=0;const h0=performance.now();const s=ech(),tx=L/2-Z.x*s,ty=HC-Z.y*s;cx.setTransform(1,0,0,1,0,0);cx.fillStyle='#0F464D';cx.fillRect(0,0,cv.width,cv.height);cx.setTransform(dp*s,0,0,dp*s,dp*tx,dp*ty);
const F=Z.k<2.6?CL:CH,V=ORD.filter(i=>{const b=BO[i];return b[2]*s+tx>0&&b[0]*s+tx<L&&b[3]*s+ty>0&&b[1]*s+ty<H});
for(const i of V){const p=COMMUNES[i][1];cx.fillStyle=mode==='h'?rampe(RH,Math.log10(Math.max(1,val(p,an)))):rampe(RE,Math.log2(p[D]/Math.max(1,val(p,an))));cx.fill(F[i])}
if(om.naturalWidth){cx.globalCompositeOperation='multiply';cx.globalAlpha=borne(1-(Z.k-3)/9,.3,.92);cx.drawImage(om,0,0,LM,HM);cx.globalCompositeOperation='source-over';cx.globalAlpha=1}
cx.lineJoin='round';cx.strokeStyle='rgba(8,46,51,.85)';cx.lineWidth=borne(.7*Math.sqrt(Z.k),.7,2)/s;if(Z.k<2.6)cx.stroke(TR);else if(V.length>120)cx.stroke(TF);else for(const i of V)cx.stroke(CH[i]);
for(const[i,c,w]of[[sur,'rgba(255,255,255,.9)',2],[sel,'#FFD447',3.5]])if(i>=0){cx.strokeStyle='#082E33';cx.lineWidth=(w+3)/s;cx.stroke(CH[i]);cx.strokeStyle=c;cx.lineWidth=w/s;cx.stroke(CH[i])}
// noms : la plus peuplée d'abord, jamais deux noms l'un sur l'autre
cx.setTransform(dp,0,0,dp,0,0);cx.textAlign='center';const B=[],zz=+getComputedStyle(document.documentElement).getPropertyValue('--z')||1,f1=`700 ${14.5*zz}px Figtree,sans-serif`,f2=`800 ${16*zz}px Figtree,sans-serif`,j=Math.round(an);const loin=Z.k<1.6,VV=loin?GV:V;
for(const i of sel>=0?[sel,...VV.filter(i=>i!==sel)]:VV){const c=COMMUNES[i],b=BO[i],x=c[3][0]*s+tx,y=c[3][1]*s+ty;if(x<8||x>L-8||y<20||y>H-14)continue;const t=mode==='h'?nb(c[1][j]):evo(c[1],j),w=Math.max(larg(i,c[0],f1,'n'+zz),larg(i,t,f2,'v'+zz)),q=[x-w/2-5,y-20*zz,x+w/2+5,y+21*zz];
if(i!==sel&&!loin&&(b[2]-b[0])*s<w*.72)continue;if(q[0]<2||q[2]>L-2||B.some(a=>a[0]<q[2]&&a[2]>q[0]&&a[1]<q[3]&&a[3]>q[1]))continue;B.push(q);
cx.strokeStyle='rgba(6,38,43,.82)';cx.lineWidth=4*zz;cx.fillStyle='#fff';cx.font=f1;cx.strokeText(c[0],x,y-3*zz);cx.fillText(c[0],x,y-3*zz);cx.font=f2;cx.strokeText(t,x,y+14*zz);cx.fillText(t,x,y+14*zz)}
if(performance.now()-h0>26&&++lent>5&&dmax>1.5){lent=0;dmax=dmax>2?1.8:1.4;taille()}};
// ---- déplacements
const ZA=(f,px,py)=>{const s=ech(),mx=(px-L/2)/s+Z.x,my=(py-HC)/s+Z.y;Z.k=borne(Z.k*f,1,16);const s2=ech();Z.x=mx-(px-L/2)/s2;Z.y=my-(py-HC)/s2;cale();dem()};
let vol=0;const vole=(k,x,y,ms=750)=>{const v=++vol,a={...Z},t0=performance.now();if(fixe||document.hidden){Object.assign(Z,{k,x,y});cale();return dem()}const g=t=>{if(v!==vol)return;const p=borne((t-t0)/ms,0,1),u=p<.5?4*p**3:1-(-2*p+2)**3/2,c=k/a.k,w=Math.abs(c-1)<.02?u:(1-c**-u)/(1-1/c);Z.k=a.k*c**u;Z.x=a.x+(x-a.x)*w;Z.y=a.y+(y-a.y)*w;if(p<1)requestAnimationFrame(g);else cale();dem();cv.classList.toggle('zz',Z.k>1.02);$('zr').hidden=Z.k<=1.02};requestAnimationFrame(g)},
versC=i=>{const b=BO[i];vole(borne(Math.min(L*.42/((b[2]-b[0])*fit),H*.4/((b[3]-b[1])*fit)),2.2,9),(b[0]+b[2])/2,(b[1]+b[3])/2)},
sous=(px,py)=>{const s=ech(),X=(px-L/2)/s+Z.x,Y=(py-HC)/s+Z.y;cx.setTransform(1,0,0,1,0,0);let r=-1,d=(12/s)**2;for(let i=0;i<CH.length;i++){const b=BO[i];if(X>=b[0]&&X<=b[2]&&Y>=b[1]&&Y<=b[3]&&cx.isPointInPath(CH[i],X,Y))return i}COMMUNES.forEach((c,i)=>{const e=(c[3][0]-X)**2+(c[3][1]-Y)**2;if(e<d){d=e;r=i}});return r};
{const T=new Map;let bouge=0,dt=0,dx=0,dy=0,actif=false,duo=false;const pos=e=>{const r=cv.getBoundingClientRect();return{x:e.clientX-r.left,y:e.clientY-r.top}};
cv.addEventListener('pointerdown',e=>{vol++;T.set(e.pointerId,pos(e));if(T.size===1){bouge=0;duo=false}else duo=true;try{cv.setPointerCapture(e.pointerId)}catch(_){}});
cv.addEventListener('pointermove',e=>{const p=pos(e),a=T.get(e.pointerId);if(!a){if(e.pointerType==='mouse'){const i=sous(p.x,p.y);if(i!==sur){sur=i;bandeau();dem()}}return}
if(T.size===1){const mx=p.x-a.x,my=p.y-a.y;bouge+=Math.hypot(mx,my);if((Z.k>1.02||e.pointerType==='mouse')&&!duo){Z.x-=mx/ech();Z.y-=my/ech();cale();dem()}T.set(e.pointerId,p)}
else if(T.size===2){const o=[...T].find(([k])=>k!==e.pointerId)[1],d0=Math.hypot(a.x-o.x,a.y-o.y),d1=Math.hypot(p.x-o.x,p.y-o.y);bouge=99;Z.x-=(p.x-a.x)/2/ech();Z.y-=(p.y-a.y)/2/ech();if(d0>4)ZA(d1/d0,(p.x+o.x)/2,(p.y+o.y)/2);T.set(e.pointerId,p)}});
const fin=e=>{const p=pos(e),seul=T.size===1;if(!T.delete(e.pointerId))return;if(e.type==='pointerup'&&seul&&bouge<9&&!duo){actif=true;const t=performance.now();if(t-dt<320&&Math.hypot(p.x-dx,p.y-dy)<28){dt=0;const s=ech(),k=borne(Z.k*2.4,1,16);vole(k,Z.x+(p.x-L/2)/s*(1-Z.k/k),Z.y+(p.y-HC)/s*(1-Z.k/k),350)}else{dt=t;dx=p.x;dy=p.y;const i=sous(p.x,p.y);if(i>=0)choisit(i)}}};
cv.addEventListener('pointerup',fin);cv.addEventListener('pointercancel',fin);cv.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse'){sur=-1;actif=false;bandeau();dem()}});
cv.addEventListener('touchmove',e=>{if(e.touches.length>1||Z.k>1.02)e.preventDefault()},{passive:false});cv.addEventListener('gesturestart',e=>e.preventDefault());
cv.addEventListener('wheel',e=>{const f=Math.exp(-e.deltaY*(e.ctrlKey?.012:e.deltaMode?.05:.0022));if(!(e.ctrlKey||actif||Z.k>1.02)||f<1&&Z.k<=1.0001)return;e.preventDefault();vol++;const p=pos(e);ZA(f,p.x,p.y)},{passive:false})}
$('zp').onclick=()=>vole(borne(Z.k*1.9,1,16),Z.x,Z.y,320);$('zm').onclick=()=>vole(borne(Z.k/1.9,1,16),Z.k/1.9<=1?LM/2:Z.x,Z.k/1.9<=1?HM/2:Z.y,320);$('zr').onclick=()=>vole(1,LM/2,HM/2);
// ---- textes
const bandeau=()=>{const i=sur>=0?sur:sel,j=Math.round(an),b=$('bi');b.hidden=i<0;if(i>=0){const c=COMMUNES[i];b.innerHTML=`<span>${c[0]}</span><b>${mode==='h'?nb(c[1][j])+' hab.':evo(c[1],j)}</b>`}},
legende=()=>{const[S,T]=mode==='h'?[RH,[[1,'10'],[2,'100'],[3,'1\u00a0000'],[4.35,'20\u00a0000 et plus']]]:[RE,[[-1.3,'divisé par 2,5'],[0,'stable'],[1.6,'multiplié par 3']]],a=S[0][0],z=S.at(-1)[0],q=x=>((x-a)/(z-a)*100).toFixed(1)+'%';$('lg').style.background=`linear-gradient(90deg,${S.map(s=>s[2]+' '+q(s[0])).join(',')})`;$('ll').innerHTML=T.map(([x,t])=>`<span style="left:${q(x)}">${t}</span>`).join('')},
annee=()=>{const j=Math.round(an),m=+$('sl').max;$('sl').value=j;$('sl').style.setProperty('--p',j/m*100+'%');$('hl').textContent=mode==='h'?'Habitants en '+ANS[j]:`De ${ANS[j]} à 2025`;bandeau();fiche(j)},
fiche=(j=Math.round(an))=>{const c=sel>=0?COMMUNES[sel]:null,p=c?c[1]:TOT,mx=Math.max(...p),jm=p.indexOf(mx),X=a=>6+(a-1936)*3.9,Y=v=>158-v/(mx*1.12)*142,pt=p.map((v,i)=>X(ANS[i]).toFixed(1)+' '+Y(v).toFixed(1)),fin=x=>x<60?'start':x>300?'end':'middle';
$('n').textContent=c?c[0]:'Toute la Corse';const v=mode==='h'?p[j]:p[D];$('h').textContent=nb(v);$('r').textContent=mode==='h'?`habitant${v>1?'s':''} en ${ANS[j]}`:`habitant${v>1?'s':''} en 2025, contre ${nb(p[j])} en ${ANS[j]}`;
$('cou').innerHTML=`<line x1="0" x2="360" y1="158" y2="158" stroke="rgba(163,211,218,.4)"/><path d="M${pt.join('L')}L${X(2025)} 158L6 158Z" fill="#A3D3DA" fill-opacity=".14"/><path d="M${pt.join('L')}" fill="none" stroke="#FF6B5A" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>${p.map((v,i)=>i===j?'':`<circle cx="${X(ANS[i])}" cy="${Y(v)}" r="3" fill="#FF6B5A"/>`).join('')}<line x1="${X(ANS[j])}" x2="${X(ANS[j])}" y1="${Y(p[j])}" y2="158" stroke="#fff" stroke-width="1.5" stroke-dasharray="3 4"/><circle cx="${X(ANS[j])}" cy="${Y(p[j])}" r="7" fill="#fff" stroke="#0F464D" stroke-width="3"/>${[1936,1962,1990,2025].filter(a=>Math.abs(X(a)-X(ANS[j]))>34).map(a=>`<text x="${X(a)}" y="180" font-size="14" font-weight="600" fill="#A3D3DA" text-anchor="${fin(X(a))}">${a}</text>`).join('')}<text x="${X(ANS[j])}" y="180" font-size="15" font-weight="800" fill="#fff" text-anchor="${fin(X(ANS[j]))}">${ANS[j]}</text>`;
const dif=i=>{const d=p[D]-p[i];return d?`${evo(p,i)}, ${nb(Math.abs(d))} de ${d>0?'plus':'moins'}`:'stable'},dens=p[D]/(c?c[4]:KM),L=[['Depuis 1962',dif(2)],['Depuis 2015',dif(10)],['Le maximum',`${nb(mx)} en ${ANS[jm]}`],['Densité',`${nb(dens<10?Math.round(dens*10)/10:Math.round(dens))} hab. par km²`],c?['Rang',(ORD.indexOf(sel)?ORD.indexOf(sel)+1+'e':'1re')+' sur 360']:['Communes','360']];
$('st').innerHTML=L.map(([a,b])=>`<li><span>${a}</span><b>${b}</b></li>`).join('');$('bo').hidden=!c;if(c){$('cl').href='/meteo/'+slug(c[0])+'/';$('cl').textContent='Météo à '+c[0]}},
choisit=(i,va)=>{sel=i;annee();dem();$('cq').textContent='Copier le lien';history.replaceState(null,'',i<0?location.pathname:'#'+slug(COMMUNES[i][0]));if(i>=0){try{localStorage.setItem('commune',COMMUNES[i][0])}catch(_){}va&&versC(i)}};
$('cou').addEventListener('click',e=>{const r=$('cou').getBoundingClientRect(),a=1936+((e.clientX-r.left)/r.width*360-6)/3.9;let j=0;ANS.forEach((x,i)=>{if(Math.abs(x-a)<Math.abs(ANS[j]-a))j=i});arret();an=Math.min(j,+$('sl').max);annee();dem()});
$('tt').onclick=()=>{choisit(-1);vole(1,LM/2,HM/2)};$('cq').onclick=async()=>{try{await navigator.clipboard.writeText('https://capiscu.fr/population/'+location.hash);$('cq').textContent='Lien copié'}catch(_){$('cq').textContent='Copie impossible ici'}};
// ---- année et lecture
let joue=0;const arret=()=>{joue++;$('pl').classList.remove('on');$('pl').setAttribute('aria-label','Lancer l’animation')};
$('sl').addEventListener('input',()=>{arret();an=+$('sl').value;annee();dem()});
$('pl').setAttribute('aria-label','Lancer l’animation');$('pl').addEventListener('click',()=>{if($('pl').classList.contains('on'))return arret();const m=+$('sl').max,v=++joue;let a=an>=m-.01?0:an,t0=performance.now(),der=-1;$('pl').classList.add('on');$('pl').setAttribute('aria-label','Arrêter l’animation');const g=t=>{if(v!==joue)return;an=Math.min(m,a+(t-t0)/720);const j=Math.round(an);if(j!==der){der=j;annee()}dem();if(an<m)requestAnimationFrame(g);else{an=m;annee();arret()}};requestAnimationFrame(g)});
document.querySelectorAll('[data-m]').forEach(b=>b.addEventListener('click',()=>{if(mode===b.dataset.m)return;arret();mode=b.dataset.m;document.querySelectorAll('[data-m]').forEach(x=>x.setAttribute('aria-pressed',x===b));$('sl').max=mode==='h'?D:D-1;an=mode==='h'?D:2;legende();annee();dem()}));
// ---- classements
{const rang=q=>{const j=2,p=i=>COMMUNES[i][1],d=i=>p(i)[D]-p(i)[j],O=q==='p'?ORD.slice(0,10):COMMUNES.map((c,i)=>i).sort((a,b)=>q==='g'?d(b)-d(a):d(a)-d(b)).slice(0,10),v=i=>q==='p'?p(i)[D]:Math.abs(d(i)),m=v(O[0]);$('rs').textContent=q==='p'?'Nombre d’habitants en 2025.':q==='g'?'Habitants gagnés entre 1962 et 2025.':'Habitants perdus entre 1962 et 2025.';$('ro2').className=q==='l'?'bz':'';
$('ro2').innerHTML=O.map((i,n)=>`<li><button type="button" data-i="${i}"><small>${n+1}</small><span>${COMMUNES[i][0]}</span><b>${q==='p'?nb(v(i)):(q==='g'?'+':'−')+nb(v(i))}</b><i style="--l:${(v(i)/m*100).toFixed(1)}%"></i></button></li>`).join('')};rang('p');
document.querySelectorAll('[data-r]').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('[data-r]').forEach(x=>x.setAttribute('aria-pressed',x===b));rang(b.dataset.r)}));
$('ro2').addEventListener('click',e=>{const b=e.target.closest('[data-i]');if(b){choisit(+b.dataset.i,1);$('carte').scrollIntoView({behavior:fixe?'auto':'smooth'})}})}
// ---- départ
chercher(ORD.map(i=>[COMMUNES[i][0],COMMUNES[i][1][D]]),n=>choisit(COMMUNES.findIndex(c=>c[0]===n),1));
const lien=()=>{const s=decodeURIComponent(location.hash.slice(1)),i=s?COMMUNES.findIndex(c=>slug(c[0])===s):-1;if(i>=0){choisit(i,1);return true}};
legende();taille();annee();new ResizeObserver(taille).observe($('cb'));document.fonts&&document.fonts.ready.then(()=>{LA.forEach((_,i)=>LA[i]={});dem()});addEventListener('hashchange',lien);if(lien())setTimeout(()=>$('carte').scrollIntoView(),60);
})();