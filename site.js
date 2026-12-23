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
// meteo : carte vivante
{const VL=[["Macinaghju","au Cap Corse",42.959,9.452,88.8,4.4,0],["Bastia","à Bastia",42.702,9.451,88.7,19.7,0],["Calvi","à Calvi",42.566,8.757,22.1,27.7,1],["Portu","à Porto",42.265,8.694,16.1,45.4,1],["Corti","à Corte",42.31,9.149,59.8,42.7,0],["Aleria","à Aléria",42.104,9.513,94.7,54.8,0],["Aiacciu","à Ajaccio",41.919,8.738,20.3,65.6,0],["Zonza","à Zonza",41.749,9.171,61.9,75.5,0],["Prupià","à Propriano",41.676,8.904,36.2,79.8,1],["Portivechju","à Porto-Vecchio",41.591,9.279,72.2,84.7,0],["Bunifaziu","à Bonifacio",41.387,9.157,60.5,96.6,1]],cl='<path d="M10.5 28.5a6.8 6.8 0 0 1-.4-13.6 9.4 9.4 0 0 1 18-1.7 7.7 7.7 0 0 1 .7 15.3Z" fill="#F2F8F8"/>',cg=cl.replace('#F2F8F8','#C9DADD'),
so=(x,y,r)=>`<circle cx="${x}" cy="${y}" r="${r*1.75}" fill="#FF6B5A" opacity=".16"/><circle cx="${x}" cy="${y}" r="${r}" fill="url(#so)"/>`,lu='<path d="M23.5 6.5a12 12 0 1 0 7 16.500A10 10 0 0 1 23.500 6.500Z" fill="#E6F1F2"/>',pl=(c)=>[12,19,26].map((x,i)=>`<path d="M${x} ${30+i%2*1.5}l-2 5" stroke="${c}" stroke-width="2.6" stroke-linecap="round"/>`).join(''),
G=c=>c<1?'clair':c<3?'voile':c<4?'nuage':c<50?'brume':c<70?'pluie':c<80?'neige':c<83?'pluie':c<90?'neige':'orage',
IC=(g,j)=>'<svg viewBox="0 0 36 36" aria-hidden="true">'+({clair:j?so(18,18,11.5):lu,voile:(j?so(23,12.500,8.500):'<g transform="translate(9 -4) scale(.8)">'+lu+'</g>')+'<g transform="translate(-2 3)">'+cl+'</g>',nuage:cg,brume:[12,19,26].map((y,i)=>`<path d="M${i%2?9:5} ${y}h${i%2?22:24}" stroke="#D5E4E6" stroke-width="3.4" stroke-linecap="round"/>`).join(''),pluie:'<g transform="translate(0 -4)">'+cg+'</g>'+pl('#7FD0F0'),neige:'<g transform="translate(0 -4)">'+cg+'</g>'+[11,18,25].map((x,i)=>`<circle cx="${x}" cy="${31+i%2*2.500}" r="2.1" fill="#fff"/>`).join(''),orage:'<g transform="translate(0 -4)">'+cg+'</g><path d="M20 22l-6 8h4.500l-2 6 7-8.500h-4.500l2.500-5.500Z" fill="#FFD447"/>'})[g]+'</svg>',
RO=['Tramuntana','Grecale','Livante','Sciroccu','Ostru','Libecciu','Punente','Maestrale'],PR=['du nord','de nord-est','d’est','de sud-est','du sud','de sud-ouest','d’ouest','de nord-ouest'],oc=d=>Math.round(d/45)%8,
fl=d=>`<svg viewBox="0 0 46 46" aria-hidden="true"><g transform="rotate(${Math.round(d+90)} 23 23)"><path d="M4 23h28" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/><path d="M29 14.500 43 23 29 31.500Z" fill="#fff"/></g></svg>`,rd='<svg viewBox="0 0 46 46" aria-hidden="true"><path d="M5 23q6-7 12 0t12 0 12 0" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/></svg>',
ME=h=>h<.1?'Mer calme':h<.5?'Mer belle':h<1.25?'Mer peu agitée':h<2.5?'Mer agitée':h<4?'Mer forte':h<6?'Mer très forte':'Mer grosse',vg=n=>n.toFixed(1).replace('.',','),et=a=>a.length<2?a[0]:a.slice(0,-1).join(', ')+' et '+a.at(-1),
MO=[['Matin',9],['Après-midi',14],['Soir',19]],hp=+new Intl.DateTimeFormat('fr-FR',{timeZone:'Europe/Paris',hour:'numeric',hourCycle:'h23'}).format(new Date).replace(/\D/g,'');
let W,S,jo=0,mm=hp<11?0:hp<17?1:2;if(hp>20){jo=1;mm=0}
const phrase=g=>{const n=k=>g.flatMap((x,i)=>k.includes(x)?[i]:[]),nb_=g.length,o=n(['orage']),p=n(['pluie']),e=n(['neige']),b=n(['clair','voile']),c=n(['nuage']),f=n(['brume']),ou=a=>a.length>=nb_-1?'partout':a.length>4?'sur une bonne partie de l’île':et(a.map(i=>VL[i][1])),nuit=MO[mm][1]>18&&!jourA(0),bo=nuit?'Un ciel dégagé':'Du soleil';
if(o.length)return`Des orages ${ou(o)}.`;if(e.length)return`De la neige ${ou(e)}.${p.length?` De la pluie ${ou(p)}.`:''}`;if(p.length)return`De la pluie ${ou(p)}.${b.length+p.length===nb_?` ${bo} ailleurs.`:b.length>3?` ${bo} et des nuages ailleurs.`:c.length>4?' Des nuages ailleurs.':''}`;
if(b.length===nb_)return`${bo} partout.`;if(b.length>=nb_-3)return`${bo} presque partout.`;if(c.length>=nb_-2)return`Un ciel couvert ${c.length===nb_?'':'presque '}partout.`;if(f.length>3)return`Du brouillard ${ou(f)}.`;return b.length>c.length?`${bo}, avec des nuages ${ou(c)}.`:`Beaucoup de nuages. ${bo} ${b.length?ou(b):'par endroits'}.`},
H=()=>jo*24+MO[mm][1],jourA=i=>W[i].hourly.is_day[H()]===1,
rend=()=>{const h_=H(),X=W.map(w=>({t:w.hourly.temperature_2m[h_],g:G(w.hourly.weather_code[h_]),v:w.hourly.wind_speed_10m[h_],d:w.hourly.wind_direction_10m[h_],r:w.hourly.wind_gusts_10m?.[h_]}));
$('mv').innerHTML=VL.map((v,i)=>`<div class="mv${v[6]?' g':''}" style="left:${11+v[4]*.704}%;top:${v[5]*.9995}%">${IC(X[i].g,jourA(i))}<div><b>${String(Math.round(X[i].t)).replace('-','−')}°</b><span>${v[0]}</span></div></div>`).join('');
$('ph').textContent=phrase(X.map(x=>x.g));
const k=X.reduce((a,x,i)=>x.v>X[a].v?i:a,0),x=X[k],w=x.v<10,sea=(i,n)=>{const s=S?.[i];if(!s)return'';const a=s.daily.wave_height_max[jo],d=s.daily.wave_direction_dominant[jo];return a==null?'':`<div>${a<.5?rd:fl(d)}<div><h3>${ME(a)} ${n}</h3><p>${a<.5?'Vagues sous 50\u00a0cm':`Houle ${PR[oc(d)]}, jusqu’à ${vg(a)}\u00a0m`}. Eau à ${Math.round(s.current.sea_surface_temperature)}°.</p></div></div>`};
$('ms').innerHTML=`<div>${w?rd.replace('M5 23q6-7 12 0t12 0 12 0','M6 18h26M12 28h28'):fl(x.d)}<div><h3>${w?'Vent faible':RO[oc(x.d)]}</h3><p>${w?'Moins de 10\u00a0km/h partout.':`Vent ${PR[oc(x.d)]}, ${Math.round(x.v)}\u00a0km/h ${VL[k][1]}.${x.r>=50?` Rafales à ${Math.round(x.r)}\u00a0km/h.`:''}`}</p></div></div>`+sea(0,'à l’ouest')+sea(1,'à l’est');
$('jr').innerHTML=[0,1,2].map(j=>`<button type="button" data-j="${j}" aria-pressed="${j===jo}">${j?j===1?'Demain':(s=>s[0].toUpperCase()+s.slice(1))(quand(paris(W[0].hourly.time[j*24].slice(0,10)+'T12:00'),{weekday:'long'})):'Aujourd’hui'}</button>`).join('');
$('mo').innerHTML=MO.map((m,i)=>`<button type="button" data-m="${i}" aria-pressed="${i===mm}" ${!jo&&m[1]<hp-2?'disabled':''}>${m[0]}</button>`).join('')};
$('jr').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;jo=+b.dataset.j;if(!jo)mm=Math.max(mm,MO.findIndex(m=>m[1]>=hp-2)<0?2:MO.findIndex(m=>m[1]>=hp-2));rend();$('jr').querySelector('[aria-pressed=true]').focus({preventScroll:true})});
$('mo').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;mm=+b.dataset.m;rend();$('mo').querySelector('[aria-pressed=true]').focus({preventScroll:true})});
document.body.insertAdjacentHTML('beforeend','<svg width="0" height="0" style="position:absolute" aria-hidden="true"><radialGradient id="so" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#FFB09A"/><stop offset=".5" stop-color="#FF7A68"/><stop offset="1" stop-color="#EE4F42"/></radialGradient></svg>');
const non=()=>{$('mm').hidden=true;$('vd').textContent='La météo est indisponible pour le moment.'},get=async u=>{try{const c=JSON.parse(sessionStorage.getItem(u));if(c&&Date.now()-c.t<18e5)return c.d}catch(_){}const r=await fetch(u);if(!r.ok)throw 0;const d=await r.json();try{sessionStorage.setItem(u,JSON.stringify({t:Date.now(),d}))}catch(_){}return d};
if(EXEMPLE)non();else(async()=>{try{W=await get(`https://api.open-meteo.com/v1/forecast?latitude=${VL.map(v=>v[2])}&longitude=${VL.map(v=>v[3])}&hourly=temperature_2m,weather_code,wind_speed_10m,wind_direction_10m,wind_gusts_10m,is_day&timezone=Europe%2FParis&forecast_days=3&models=meteofrance_seamless`);rend()}catch(_){return non()}
try{S=await get('https://marine-api.open-meteo.com/v1/marine?latitude=41.79,42.70&longitude=8.37,9.71&daily=wave_height_max,wave_direction_dominant&current=sea_surface_temperature&timezone=Europe%2FParis&forecast_days=3');rend()}catch(_){}})()}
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