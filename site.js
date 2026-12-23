const EXEMPLE=false;
(()=>{
const $=i=>document.getElementById(i),nb=n=>n.toLocaleString('fr-FR').replace(/\s/g,' ');
// routes
const mt=c=>`<svg viewBox="0 0 26 20" aria-hidden="true"><path d="M1 19 9.5 3 15 12 18 7.5 25 19Z" fill="${c}" stroke="#0A3439" stroke-width="1.5" stroke-linejoin="round"/></svg>`;
const no='<svg viewBox="0 0 26 20" aria-hidden="true"><circle cx="13" cy="10" r="9.5" fill="#FF6B5A"/><rect x="7" y="8" width="12" height="4" rx="1" fill="#fff"/></svg>';
const ET={obligatoire:['Équipements spéciaux obligatoires','#FFD447'],glissant:['Chaussée glissante, équipements recommandés','#E8F3EA'],ouvert:['Ouvert','#7FD6A0'],ferme:['Fermé',0]},h=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),
quand=(d,o)=>new Intl.DateTimeFormat('fr-FR',{timeZone:'Europe/Paris',...o}).format(d),heure=d=>quand(d,{hour:'2-digit',minute:'2-digit'}).replace(/^0/,'').replace(':',' h '),paris=s=>new Date(s+':00+01:00');
if(!$('une'))return;
const D=INFOS,al=D.alerte;
if(al&&(EXEMPLE||paris(al.fin)>Date.now()))$('al').innerHTML=`<div class="al" role="alert"><div class="w"><b>${h(al.titre)}</b><p>${h(al.texte)}</p>${EXEMPLE?'<p class="ex">Exemple fictif. Ce bandeau n’apparaît qu’en cas de gros problème.</p>':''}</div></div>`;
const rr=D.routes;
if(rr.releve&&(EXEMPLE||Date.now()-paris(rr.releve)<216e5)){const d=paris(rr.releve);$('rl').textContent=`Relevé le ${quand(d,{day:'numeric',month:'long'})} à ${heure(d)}`;$('rg').hidden=false;$('rv').hidden=true;
$('lr').innerHTML=rr.lignes.map(l=>{const e=ET[l.etat];return`<li>${e[1]?mt(e[1]):no}<div><h3>${h(l.nom)}</h3><span>${h(l.detail||e[0])}</span></div></li>`}).join('');
$('carte').insertAdjacentHTML('beforeend',rr.lignes.filter(l=>l.x).map(l=>`<div class="m${l.gauche?' gch':''}" style="left:${l.x}%;top:${l.y}%">${ET[l.etat][1]?mt(ET[l.etat][1]):no}<span>${h(l.court)}</span></div>`).join(''))}
$('wz').addEventListener('click',()=>{const f=$('wf');f.hidden=false;$('wz').hidden=true;f.innerHTML=EXEMPLE?'<p class="vide" style="margin:0">La carte Waze s’affichera ici sur capiscu.fr. Elle est bloquée dans cet aperçu.</p>':'<iframe src="https://embed.waze.com/fr/iframe?zoom=9&lat=42.15&lon=9.1" title="Trafic en direct en Corse, carte Waze" loading="lazy"></iframe>'});
$('br').innerHTML=D.breves.filter(b=>EXEMPLE||paris(b.date)<=Date.now()).map(b=>{const d=paris(b.date);return`<li><time datetime="${b.date}">${heure(d)}<small>${quand(d,{day:'numeric',month:'short'})}</small></time><div><h3>${h(b.titre)}</h3><p>${h(b.texte)}</p><p class="s">${h(b.source)}</p></div></li>`}).join('');
// meteo
const VI=[['Ajaccio',41.92,8.74],['Bastia',42.70,9.45],['Calvi',42.57,8.76],['Corte',42.31,9.15],['Porto-Vecchio',41.59,9.28]],
ciel=c=>c<1?'Soleil':c<3?'Éclaircies':c<4?'Couvert':c<50?'Brouillard':c<60?'Bruine':c<70?'Pluie':c<80?'Neige':c<83?'Averses':c<95?'Averses de neige':'Orages',
met=(T,d)=>{$('v').innerHTML=VI.map((v,i)=>`<div><h3>${v[0]}</h3><b>${Math.round(T[i][0])}°</b><span>${ciel(T[i][1])}</span></div>`).join('');$('vd').textContent=`Températures maximales prévues le ${quand(d,{weekday:'long',day:'numeric',month:'long'})}. Prévisions : Open-Meteo.`};
if(EXEMPLE)met([[15.9,3],[14.5,80],[15,3],[12.5,3],[14.7,3]],paris('2026-12-23T12:00'));
else fetch(`https://api.open-meteo.com/v1/forecast?latitude=${VI.map(v=>v[1])}&longitude=${VI.map(v=>v[2])}&daily=temperature_2m_max,weather_code&timezone=Europe%2FParis&forecast_days=1`).then(x=>x.ok?x.json():Promise.reject()).then(j=>met(j.map(x=>[x.daily.temperature_2m_max[0],x.daily.weather_code[0]]),paris(j[0].daily.time[0]+'T12:00'))).catch(()=>{$('vd').textContent='La météo est indisponible pour le moment.'});
// compteur
const T0=Date.UTC(2025,11,31,23),PAR=3520/31557600000,tic=()=>{const x=365600+(Date.now()-T0)*PAR,s=Math.floor((1-x%1)/PAR/1000);$('c').textContent=nb(Math.floor(x));$('nx').textContent=(s>=3600?Math.floor(s/3600)+' h ':'')+String(Math.floor(s/60)%60).padStart(2,'0')+' min '+String(s%60).padStart(2,'0')+' s'};
tic();setInterval(tic,1000);
// communes
const A=[1962,1975,1990,2006,2015,2025],sa=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z]+/g,' ').trim(),
rang=COMMUNES.map((c,i)=>i).sort((a,b)=>COMMUNES[b][1][5]-COMMUNES[a][1][5]),cle=COMMUNES.map(c=>sa(c[0]));
const k=$('k');k.setAttribute('viewBox',VB);k.innerHTML=COMMUNES.map((c,i)=>`<path data-i="${i}" d="${c[2]}"/>`).join('');
let cur=-1,txt='';
const rythme=d=>{const h=87660/Math.abs(d);if(Math.abs(d)<5)return'Sa population est presque stable depuis 2015.';const q=h<48?`toutes les ${Math.round(h)} heures`:h<1440?`tous les ${Math.round(h/24)} jours`:h<17520?`tous les ${Math.round(h/730.5)} mois`:`tous les ${Math.round(h/8766)} ans`;return`1 habitant de ${d>0?'plus':'moins'} ${q} en moyenne.`};
const show=i=>{cur=i;const[n,p]=COMMUNES[i],r=rang.indexOf(i)+1,m=Math.max(...p);$('n').textContent=n;$('h').textContent=nb(p[5]);
const ry=rythme(p[5]-p[4]),rg=`C’est la ${r===1?'1re':r+'e'} commune de Corse sur 360.`;$('r').textContent=`habitant${p[5]>1?'s':''}. ${ry} ${rg}`;
$('b').innerHTML=p.map((v,j)=>`<div>${nb(v)}<i style="height:${Math.max(2,v/m*132)}px"></i>${A[j]}</div>`).join('');
k.querySelector('.on')?.classList.remove('on');const e=k.querySelector(`[data-i="${i}"]`);e.classList.add('on');k.append(e);
txt=`${n} compte ${nb(p[5])} habitants en 2025, contre ${nb(p[0])} en 1962. ${ry} (Capiscu, Insee)`;$('cp').textContent='Copier pour partager';
try{localStorage.setItem('commune',n)}catch(_){}};
let sel=0,li=[];const q=$('q'),o=$('o'),fin=()=>{o.hidden=true;q.setAttribute('aria-expanded','false')},
liste=()=>{const s=sa(q.value);if(!s)return fin();li=cle.map((c,i)=>[c.startsWith(s)?0:(' '+c).includes(' '+s)?1:c.includes(s)?2:9,i]).filter(x=>x[0]<9).sort((a,b)=>a[0]-b[0]||rang.indexOf(a[1])-rang.indexOf(b[1])).slice(0,5).map(x=>x[1]);sel=0;
o.innerHTML=li.length?li.map((i,j)=>`<button type="button" data-i="${i}" class="${j?'':'on'}"><span>${COMMUNES[i][0]}</span><span>${nb(COMMUNES[i][1][5])}</span></button>`).join(''):'<button type="button" disabled>Aucune commune trouvée</button>';o.hidden=false;q.setAttribute('aria-expanded','true')},
pick=i=>{show(i);q.value='';fin();q.blur()};
q.addEventListener('input',liste);q.addEventListener('keydown',e=>{if(o.hidden||!li.length)return;if(e.key==='Enter'){e.preventDefault();pick(li[sel])}else if(e.key==='Escape')fin();else if(/^Arrow(Up|Down)$/.test(e.key)){e.preventDefault();sel=(sel+(e.key==='ArrowDown'?1:-1)+li.length)%li.length;[...o.children].forEach((b,j)=>b.classList.toggle('on',j===sel))}});
o.addEventListener('click',e=>{const b=e.target.closest('[data-i]');b&&pick(+b.dataset.i)});
document.addEventListener('pointerdown',e=>e.target.closest('.ch')||fin());
k.addEventListener('click',e=>{e.target.dataset.i&&show(+e.target.dataset.i)});
$('cp').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(txt);$('cp').textContent='Copié'}catch(_){$('cp').textContent='Copie impossible ici'}});
let d='Borgo';try{d=localStorage.getItem('commune')||d}catch(_){}
show(Math.max(0,COMMUNES.findIndex(c=>c[0]===d)));
$('cx').addEventListener('input',e=>$('cmp').style.setProperty('--x',e.target.value+'%'));
})();