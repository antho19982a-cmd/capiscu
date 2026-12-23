(()=>{// ---- outils communs
const $=i=>document.getElementById(i),nb=n=>n.toLocaleString('fr-FR').replace(/\s/g,' '),h=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),maj=s=>s[0].toUpperCase()+s.slice(1),
quand=(d,o)=>new Intl.DateTimeFormat('fr-FR',{timeZone:'Europe/Paris',...o}).format(d),heure=d=>quand(d,{hour:'2-digit',minute:'2-digit'}).replace(/^0/,'').replace(':','\u00a0h\u00a0').replace(/\u00a000$/,''),
paris=s=>{const u=new Date(s.slice(0,16)+':00Z'),p=quand(u,{hour:'2-digit',hourCycle:'h23'}).replace(/\D/g,'');return new Date(u-((+p-u.getUTCHours()+24)%24)*36e5)},
sa=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z]+/g,' ').trim(),deg=t=>String(Math.round(t)||0).replace('-','−')+'°',et=a=>a.length<2?a[0]:a.slice(0,-1).join(', ')+' et '+a.at(-1);
const REG={"m":{"11":84.3,"94":84.0,"84":83.7,"93":83.5,"76":83.2,"52":83.3,"75":83.1,"24":82.5,"53":82.5,"44":82.0,"27":82.2,"28":82.0,"32":81.3},"h":{"11":82.0,"94":81.6,"84":81.1,"93":80.8,"76":80.6,"52":80.4,"75":80.3,"24":79.9,"53":79.6,"44":79.4,"27":79.0,"28":78.9,"32":78.4},"f":{"11":86.5,"94":86.3,"84":86.2,"93":86.1,"76":85.8,"52":86.1,"75":85.8,"24":85.1,"53":85.3,"44":84.6,"27":85.3,"28":85.0,"32":84.1}},EF=[77.0, 77.2, 77.5, 77.5, 78.0, 78.1, 78.2, 78.6, 78.7, 78.9, 79.2, 79.3, 79.4, 79.3, 80.3, 80.3, 80.9, 81.3, 81.4, 81.5, 81.8, 82.3, 82.1, 82.4, 82.4, 82.1, 82.4, 82.4, 82.6, 82.7, 82.2, 82.2, 82.2, 82.9, 83.0],EC=[76.6, 76.7, 76.3, 76.5, 76.8, 77.2, 78.4, 78.6, 78.9, 79.4, 79.0, 79.9, 80.0, 80.1, 80.7, 80.9, 81.8, 81.9, 82.0, 81.8, 81.7, 82.3, 83.1, 82.5, 82.9, 82.8, 83.0, 83.4, 83.7, 83.5, 83.7, 83.2, 82.8, 83.8, 84.0];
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
})();