// ---- décryptage « On vit plus vieux »
document.documentElement.classList.add('js');
const fixe=matchMedia('(prefers-reduced-motion:reduce)').matches,tous=s=>[...document.querySelectorAll(s)],borne=(x,a,b)=>Math.max(a,Math.min(b,x)),v1=v=>v.toFixed(1).replace('.',','),
vu=(e,f,s=.35)=>{const o=new IntersectionObserver(L=>{if(L.some(x=>x.isIntersecting)){o.disconnect();f()}},{threshold:s});o.observe(e)};
// carte des régions : moyenne, femmes ou hommes
{const k=$('frc'),T={m:'Avec la moyenne des femmes et des hommes, la Corse est à 84 ans. C’est près de 3 ans de plus que dans les Hauts-de-France.',f:'Chez les femmes, l’espérance de vie atteint 86,3 ans en Corse. La moyenne française est de 85,9 ans.',h:'Chez les hommes, l’espérance de vie atteint 81,6 ans en Corse. C’est 3 ans et 2 mois de plus que dans les Hauts-de-France.'},
mel=(a,b,u)=>'rgb('+a.map((x,i)=>Math.round(x+(b[i]-x)*u)).join()+')';
const montre=m=>{const D=REG[m],V=Object.values(D),a=Math.min(...V),z=Math.max(...V);for(const r in D){const u=(D[r]-a)/(z-a),p=k.querySelector(`path[data-r="${r}"]`),t=k.querySelector(`text[data-r="${r}"]`),c=r==='94';p.style.fill=c?'#FF6B5A':mel([30,86,95],[199,227,231],u);t.textContent=v1(D[r]);t.style.fill=c?'#FF6B5A':u>.44?'#0A3439':'#fff'}
$('cl').textContent=T[m].replace(/(\d) (?=ans)/g,'$1\u00a0');tous('.ch2 button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===m))};
tous('.ch2 button').forEach(b=>b.addEventListener('click',()=>montre(b.dataset.v)));montre('m')}
// courbe : l'année suit le défilement, la valeur écrite est toujours une vraie donnée
const trace=a=>{const j=borne(Math.floor(a+.01),1990,2024)-1990,m=Math.min(j+1,34),u=borne(a-1990-j,0,1),x=8+(a-1990)*10.12,y=v=>186-(v-76)/8.4*172;$('k1').firstElementChild.setAttribute('width',x+.5);
document.querySelectorAll('#s4 circle').forEach((c,i)=>{const V=i?EC:EF;c.setAttribute('cx',x);c.setAttribute('cy',y(V[j]+(V[m]-V[j])*u))});$('v1').textContent=v1(EC[j]);$('v2').textContent=v1(EF[j]);$('a1').textContent=1990+j};
tous('.sc').forEach(S=>{const G=S.querySelector('.gr'),P=[...S.querySelectorAll('.et')],T=P.map(e=>e.firstElementChild),A=P.map(e=>+e.dataset.a);let der=-1,att=0;
const go=()=>{att=0;const r=G.getBoundingClientRect(),large=innerWidth>=960,bas=large?innerHeight*.2:r.bottom,ref=bas+(innerHeight-bas)*(large?.42:.5),C=T.map(p=>{const q=p.getBoundingClientRect();return q.top+q.height/2});
let i=C.findLastIndex(c=>c<=ref+2),a;if(i<0)a=A[0];else if(i===A.length-1)a=A[i];else a=A[i]+(A[i+1]-A[i])*borne(((ref-C[i])/(C[i+1]-C[i])-.28)/.54,0,1);
const act=Math.max(0,C.reduce((m,c,k)=>Math.abs(c-ref)<Math.abs(C[m]-ref)?k:m,0));P.forEach((e,k)=>e.classList.toggle('on',k===act));if(Math.abs(a-der)>.02){der=a;trace(a)}},
dem=()=>{att||(att=requestAnimationFrame(go))};if(fixe){P.forEach(e=>e.classList.add('on'));return trace(A.at(-1))}
addEventListener('scroll',dem,{passive:true});addEventListener('resize',dem);go()});
tous('.bar').forEach(b=>vu(b,()=>b.classList.add('vu')));
$('pt').addEventListener('click',async()=>{const u='https://capiscu.fr/esperance-de-vie/';try{if(navigator.share)await navigator.share({title:'En Corse, on vit plus vieux malgré la pauvreté',url:u});else{await navigator.clipboard.writeText(u);$('pt').textContent='Lien copié'}}catch(e){if(e.name!=='AbortError')$('pt').textContent='capiscu.fr/esperance-de-vie'}});
