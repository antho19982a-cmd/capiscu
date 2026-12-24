// ---- décryptage « Le peuple corse »
document.documentElement.classList.add('js');
const fixe=matchMedia('(prefers-reduced-motion:reduce)').matches,tous=s=>[...document.querySelectorAll(s)],borne=(x,a,b)=>Math.max(a,Math.min(b,x)),rond=v=>nb(Math.round(v/100)*100),
vu=(e,f,s=.35)=>{const o=new IntersectionObserver(L=>{if(L.some(x=>x.isIntersecting)){o.disconnect();f()}},{threshold:s});o.observe(e)};
// courbes : l'année suit le défilement. La valeur écrite est toujours une vraie donnée, celle de la dernière année connue
const trace={s1:a=>{const k=POPU.filter(p=>p[0]<=a+.01).at(-1),i=POPU.indexOf(k),n=POPU[Math.min(i+1,POPU.length-1)],u=n[0]>k[0]?borne((a-k[0])/(n[0]-k[0]),0,1):0,x=8+(a-1954)*4.84;
$('k1').firstElementChild.setAttribute('width',x);const c=document.querySelector('#s1 circle');c.setAttribute('cx',x);c.setAttribute('cy',186-(k[1]+(n[1]-k[1])*u)/380000*172);$('v1').textContent=rond(k[1]);$('a1').textContent='habitants en '+k[0]},
s2:a=>{const j=borne(Math.floor(a+.01),1975,2025)-1975,m=Math.min(j+1,50),u=borne(a-1975-j,0,1),x=8+(a-1975)*6.88,y=v=>186-(v-2000)/1900*172;$('k2').firstElementChild.setAttribute('width',x+.5);
document.querySelectorAll('#s2 circle').forEach((c,i)=>{const V=i?NA:DE;c.setAttribute('cx',x);c.setAttribute('cy',y(V[j]+(V[m]-V[j])*u))});$('v2').textContent=rond(DE[j]);$('v3').textContent=rond(NA[j]);$('a2').textContent=1975+j},
// avec les arrivées (0 à 1), puis sans (1 à 2)
s3:a=>{const C=document.querySelectorAll('#s3 circle'),X=t=>8+(t-2019)*57.3,y=v=>150-v/21215*132,sg=v=>(v<0?'−':v>0?'+':'')+rond(Math.abs(v)),pose=(clip,c,v,V,u)=>{const an=2019+6*u,k=AN.findLastIndex(n=>n<=an+.01),m=Math.min(k+1,AN.length-1),f=m>k?(an-AN[k])/(AN[m]-AN[k]):0;$(clip).firstElementChild.setAttribute('width',X(an));c.setAttribute('cx',X(an));c.setAttribute('cy',y(V[k]+(V[m]-V[k])*f));$(v).textContent=sg(V[k])};
pose('k3',C[0],'v4',AV,borne(a,0,1));pose('k4',C[1],'v5',SA,borne(a-1,0,1));const z=a>1.01;C[1].style.opacity=z?1:0;$('b5').style.opacity=z?1:0}};
tous('.sc').forEach(S=>{const G=S.querySelector('.gr'),P=[...S.querySelectorAll('.et')],T=P.map(e=>e.firstElementChild),A=P.map(e=>+e.dataset.a),deb={s1:1954,s2:1975,s3:0}[S.id];let der=-1,att=0;
const go=()=>{att=0;const r=G.getBoundingClientRect(),large=innerWidth>=960,bas=large?innerHeight*.2:r.bottom,ref=bas+(innerHeight-bas)*(large?.42:.5),C=T.map(p=>{const q=p.getBoundingClientRect();return q.top+q.height/2});
let i=C.findLastIndex(c=>c<=ref+2),a;if(i<0&&C[0]-ref<innerHeight*.12)a=A[0];else if(i<0){const f=borne((ref+innerHeight*.5-C[0])/(innerHeight*.38),0,1);a=deb+(A[0]-deb)*f}else if(i===A.length-1)a=A[i];else a=A[i]+(A[i+1]-A[i])*borne(((ref-C[i])/(C[i+1]-C[i])-.28)/.54,0,1);
const act=Math.max(0,C.reduce((m,c,k)=>Math.abs(c-ref)<Math.abs(C[m]-ref)?k:m,0));P.forEach((e,k)=>e.classList.toggle('on',k===act));if(Math.abs(a-der)>(S.id==='s3'?.004:.02)){der=a;trace[S.id](a)}},
dem=()=>{att||(att=requestAnimationFrame(go))};if(fixe){P.forEach(e=>e.classList.add('on'));return trace[S.id](A.at(-1))}
addEventListener('scroll',dem,{passive:true});addEventListener('resize',dem);go()});
tous('.bar').forEach(b=>vu(b,()=>b.classList.add('vu')));
// carte des communes
{const k=$('kc'),U=ANS.length-1,E=COMMUNES.map(c=>[c[1][U]-c[1][U-1],(c[1][U]/c[1][U-1]-1)*100]),coul=e=>e[0]<0?'#FF6B5A':e[0]===0?'#8A9DA1':e[1]>20?'#3E93A3':'#BFE0E4';k.setAttribute('viewBox',VB);k.innerHTML=COMMUNES.map((c,i)=>`<path data-i="${i}" d="${c[2]}" fill="${coul(E[i])}"/>`).join('');
const show=(i,garde)=>{const[n,p]=COMMUNES[i],[d,q]=E[i],a=Math.abs(d),s=a>1?'s':'';k.querySelector('.on')?.classList.remove('on');const e=k.querySelector(`[data-i="${i}"]`);e.classList.add('on');k.append(e);
$('cn').textContent=n;$('ce').textContent=d?(d>0?'+':'−')+(Math.abs(q)<10?Math.abs(q).toFixed(1).replace('.',','):Math.round(Math.abs(q)))+'\u00a0%':'Stable';$('ce').style.color=d<0?'#FF6B5A':'';
$('cp2').textContent=`${nb(p[U])} habitant${p[U]>1?'s':''} en 2025, ${d?`${nb(a)} de ${d>0?'plus':'moins'} qu’en 2019`:'autant qu’en 2019'}.`;$('cl2').href='/communes/'+slug(n)+'/';if(garde)try{localStorage.setItem('commune',n)}catch(_){}},
trouve=n=>COMMUNES.findIndex(c=>c[0]===n);let d='';try{d=localStorage.getItem('commune')}catch(_){}show(Math.max(0,trouve(d)>=0?trouve(d):trouve('Grosseto-Prugna')));
k.addEventListener('click',e=>{const i=e.target.dataset.i;i&&show(+i,1)});
chercher(COMMUNES.map(c=>[c[0],c[1][U]]).sort((a,b)=>b[1]-a[1]),n=>show(trouve(n),1))}
$('pt').addEventListener('click',async()=>{const u='https://capiscu.fr/peuple-corse/';try{if(navigator.share)await navigator.share({title:'Le peuple corse peut-il disparaître ?',url:u});else{await navigator.clipboard.writeText(u);$('pt').textContent='Lien copié'}}catch(e){if(e.name!=='AbortError')$('pt').textContent='capiscu.fr/peuple-corse'}});
