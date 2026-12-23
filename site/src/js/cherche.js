// ---- recherche d'une commune. L = [nom, habitants], de la plus peuplée à la moins peuplée
const chercher=(L,choix)=>{const cle=L.map(c=>sa(c[0])),q=$('q'),o=$('o');let sel=0,li=[];const fin=()=>{o.hidden=true;q.setAttribute('aria-expanded','false')},
liste=()=>{const s=sa(q.value);if(!s)return fin();li=cle.map((c,i)=>[c.startsWith(s)?0:(' '+c).includes(' '+s)?1:c.includes(s)?2:9,i]).filter(x=>x[0]<9).sort((a,b)=>a[0]-b[0]||a[1]-b[1]).slice(0,5).map(x=>x[1]);sel=0;
o.innerHTML=li.length?li.map((i,j)=>`<button type="button" data-i="${i}" class="${j?'':'on'}"><span>${L[i][0]}</span><span>${nb(L[i][1])}</span></button>`).join(''):'<button type="button" disabled>Aucune commune trouvée</button>';o.hidden=false;q.setAttribute('aria-expanded','true')},
pick=i=>{q.value='';fin();q.blur();choix(L[i][0])};
q.addEventListener('input',liste);q.addEventListener('keydown',e=>{if(o.hidden||!li.length)return;if(e.key==='Enter'){e.preventDefault();pick(li[sel])}else if(e.key==='Escape')fin();else if(/^Arrow(Up|Down)$/.test(e.key)){e.preventDefault();sel=(sel+(e.key==='ArrowDown'?1:-1)+li.length)%li.length;[...o.children].forEach((b,j)=>b.classList.toggle('on',j===sel))}});
o.addEventListener('click',e=>{const b=e.target.closest('[data-i]');b&&pick(+b.dataset.i)});
document.addEventListener('pointerdown',e=>e.target.closest('.ch')||fin())},slug=n=>sa(n).replace(/^l (?=ile rousse$)|^la (?=porta$)/,'').replaceAll(' ','-');
