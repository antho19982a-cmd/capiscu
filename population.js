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
document.addEventListener('pointerdown',e=>e.target.closest('.ch')||fin())},slug=n=>sa(n).replaceAll(' ','-');
// ---- page des communes
const A=[1962,1975,1990,2006,2015,2025],rang=COMMUNES.map((c,i)=>i).sort((a,b)=>COMMUNES[b][1][5]-COMMUNES[a][1][5]),k=$('k');k.setAttribute('viewBox',VB);k.innerHTML=COMMUNES.map((c,i)=>`<path data-i="${i}" d="${c[2]}"/>`).join('');
let txt='';
const rythme=d=>{const h=87660/Math.abs(d);if(Math.abs(d)<5)return'Sa population est presque stable depuis 2015.';const q=h<48?`toutes les ${Math.round(h)} heures`:h<1440?`tous les ${Math.round(h/24)} jours`:h<17520?`tous les ${Math.round(h/730.5)} mois`:`tous les ${Math.round(h/8766)} ans`;return`1 habitant de ${d>0?'plus':'moins'} ${q} en moyenne.`},
show=i=>{const[n,p]=COMMUNES[i],r=rang.indexOf(i)+1,m=Math.max(...p);$('n').textContent=n;$('h').textContent=nb(p[5]);
const ry=rythme(p[5]-p[4]);$('r').textContent=`habitant${p[5]>1?'s':''}. ${ry} C’est la ${r===1?'1re':r+'e'} commune de Corse sur 360.`;
$('b').innerHTML=p.map((v,j)=>`<div>${nb(v)}<i style="height:max(2px,calc(${(v/m).toFixed(4)}*var(--hb,132px)))"></i>${A[j]}</div>`).join('');
k.querySelector('.on')?.classList.remove('on');const e=k.querySelector(`[data-i="${i}"]`);e.classList.add('on');k.append(e);
txt=`${n} compte ${nb(p[5])} habitants en 2025, contre ${nb(p[0])} en 1962. ${ry} (Capiscu, Insee)`;$('cp').textContent='Copier pour partager';$('cl').href='/meteo/'+slug(n)+'/';$('cl').textContent='Météo à '+n;
try{localStorage.setItem('commune',n)}catch(_){}},
trouve=n=>COMMUNES.findIndex(c=>c[0]===n),va=n=>{show(trouve(n));history.replaceState(null,'','#'+slug(n))},
lien=()=>{const s=location.hash.slice(1),i=s?COMMUNES.findIndex(c=>slug(c[0])===s):-1;if(i>=0)show(i);return i>=0};
chercher(rang.map(i=>[COMMUNES[i][0],COMMUNES[i][1][5]]),va);addEventListener('hashchange',lien);
k.addEventListener('click',e=>{e.target.dataset.i&&va(COMMUNES[+e.target.dataset.i][0])});
$('cp').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(txt);$('cp').textContent='Copié'}catch(_){$('cp').textContent='Copie impossible ici'}});
if(!lien()){let d='Borgo';try{d=localStorage.getItem('commune')||d}catch(_){}show(Math.max(0,trouve(d)))}
})();