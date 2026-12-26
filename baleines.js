(()=>{// ---- outils communs
const $=i=>document.getElementById(i),nb=n=>n.toLocaleString('fr-FR').replace(/\s/g,' '),h=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),maj=s=>s[0].toUpperCase()+s.slice(1),
quand=(d,o)=>new Intl.DateTimeFormat('fr-FR',{timeZone:'Europe/Paris',...o}).format(d),heure=d=>quand(d,{hour:'2-digit',minute:'2-digit'}).replace(/^0/,'').replace(':','\u00a0h\u00a0').replace(/\u00a000$/,''),
paris=s=>{const u=new Date(s.slice(0,16)+':00Z'),p=quand(u,{hour:'2-digit',hourCycle:'h23'}).replace(/\D/g,'');return new Date(u-((+p-u.getUTCHours()+24)%24)*36e5)},
sa=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z]+/g,' ').trim(),deg=t=>String(Math.round(t)||0).replace('-','−')+'°',et=a=>a.length<2?a[0]:a.slice(0,-1).join(', ')+' et '+a.at(-1);
// ---- décryptage baleines : estimation, vitesse, partage
document.documentElement.classList.add('js');
const tous=s=>[...document.querySelectorAll(s)],vu=(e,f,s=.35)=>{const o=new IntersectionObserver(L=>{if(L.some(x=>x.isIntersecting)){o.disconnect();f()}},{threshold:s});o.observe(e)};
tous('.bar').forEach(b=>vu(b,()=>b.classList.add('vu')));
{const S=$('sil'),T={17:'En ne gardant que les collisions confirmées, on arrive à 17 rorquals tués par an.',33:'Avec les collisions confirmées et celles qui sont seulement suspectées, on arrive à 33 rorquals tués par an.'};
tous('#est button').forEach(b=>b.addEventListener('click',()=>{const n=b.dataset.v;S.dataset.n=n;$('esl').textContent=T[n];tous('#est button').forEach(x=>x.setAttribute('aria-pressed',x===b))}))}
{const V=$('vit'),PL=k=>1/(1+Math.exp(4.886-.414*k/1.852)),X=k=>8+k*344/70,Y=p=>182-p*150,B=tous('#ov button'),
montre=k=>{const p=PL(k),n=Math.round(p*10),m=Math.round(116/k*60/5)*5,s=50/(k/3.6);
$('ov0').textContent=k+'\u00a0km/h';$('ov1').textContent=(n>9?'presque 10':n<1?'moins de 1':'environ '+n)+' sur 10';
$('ov2').textContent=Math.floor(m/60)+'\u00a0h'+(m%60?'\u00a0'+String(m%60).padStart(2,'0'):'');$('ov3').textContent=(s<10?s.toFixed(1).replace('.',','):Math.round(s))+'\u00a0secondes';
$('cbp').setAttribute('cx',X(k));$('cbp').setAttribute('cy',Y(p));$('cbl').setAttribute('d',`M${X(k)} ${Y(p)}V182`);V.setAttribute('aria-valuetext',k+' km/h');B.forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===k))};
V.addEventListener('input',()=>montre(+V.value));B.forEach(b=>b.addEventListener('click',()=>{V.value=b.dataset.v;montre(+b.dataset.v)}));montre(+V.value)}
$('pt').addEventListener('click',async()=>{const u='https://capiscu.fr/baleines/';try{if(navigator.share)await navigator.share({title:'Le bateau rapide qui inquiète pour les baleines',url:u});else{await navigator.clipboard.writeText(u);$('pt').textContent='Lien copié'}}catch(e){if(e.name!=='AbortError')$('pt').textContent='capiscu.fr/baleines'}});
})();