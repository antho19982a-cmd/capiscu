// ---- outils meteo
const cl='<path d="M10.5 28.5a6.8 6.8 0 0 1-.4-13.6 9.4 9.4 0 0 1 18-1.7 7.7 7.7 0 0 1 .7 15.3Z" fill="#F2F8F8"/>',cg=cl.replace('#F2F8F8','#C9DADD'),
so=(x,y,r)=>`<circle cx="${x}" cy="${y}" r="${r*1.75}" fill="#FF6B5A" opacity=".16"/><circle cx="${x}" cy="${y}" r="${r}" fill="url(#so)"/>`,lu='<path d="M23.5 6.5a12 12 0 1 0 7 16.5A10 10 0 0 1 23.5 6.5Z" fill="#E6F1F2"/>',
gouttes=[12,19,26].map((x,i)=>`<path d="M${x} ${30+i%2*1.5}l-2 5" stroke="#7FD0F0" stroke-width="2.6" stroke-linecap="round"/>`).join(''),
GR=c=>c<1?'clair':c<3?'voile':c<4?'nuage':c<50?'brume':c<70?'pluie':c<80?'neige':c<83?'pluie':c<90?'neige':'orage',
// un ciel gris de nuages tres hauts laisse passer le soleil : on suit la duree d'ensoleillement
ciel=(w,i)=>{const g=GR(w.weather_code[i]),s=w.sunshine_duration;return g==='nuage'&&s&&w.is_day[i]&&((s[i]||0)+(s[i+1]??s[i]??0))/2>=2100?'voile':g},
dessin=(g,j)=>({clair:j?so(18,18,11.5):lu,voile:(j?so(23,12.5,8.5):'<g transform="translate(9 -4) scale(.8)">'+lu+'</g>')+'<g transform="translate(-2 3)">'+cl+'</g>',nuage:cg,brume:[12,19,26].map((y,i)=>`<path d="M${i%2?9:5} ${y}h${i%2?22:24}" stroke="#D5E4E6" stroke-width="3.4" stroke-linecap="round"/>`).join(''),pluie:'<g transform="translate(0 -4)">'+cg+'</g>'+gouttes,neige:'<g transform="translate(0 -4)">'+cg+'</g>'+[11,18,25].map((x,i)=>`<circle cx="${x}" cy="${31+i%2*2.5}" r="2.1" fill="#fff"/>`).join(''),orage:'<g transform="translate(0 -4)">'+cg+'</g><path d="M20 22l-6 8h4.5l-2 6 7-8.5h-4.5l2.5-5.5Z" fill="#FFD447"/>'})[g],
IC=(g,j)=>'<svg viewBox="0 0 36 36" aria-hidden="true">'+dessin(g,j)+'</svg>',
RO=['Tramuntana','Grecale','Livante','Sciroccu','Ostru','Libecciu','Punente','Maestrale'],PR=['du nord','de nord-est','d’est','de sud-est','du sud','de sud-ouest','d’ouest','de nord-ouest'],oc=d=>Math.round(d/45)%8,
fl=d=>`<svg viewBox="0 0 46 46" aria-hidden="true"><g transform="rotate(${Math.round(d+90)} 23 23)"><path d="M4 23h28" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/><path d="M29 14.5 43 23 29 31.5Z" fill="#fff"/></g></svg>`,
rd='<svg viewBox="0 0 46 46" aria-hidden="true"><path d="M5 23q6-7 12 0t12 0 12 0" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/></svg>',calme=rd.replace('M5 23q6-7 12 0t12 0 12 0','M6 18h26M12 28h28'),
ME=h=>h<.1?'Mer calme':h<.5?'Mer belle':h<1.25?'Mer peu agitée':h<2.5?'Mer agitée':h<4?'Mer forte':h<6?'Mer très forte':'Mer grosse',vg=n=>n.toFixed(1).replace('.',','),
MF='&timezone=Europe%2FParis&models=meteofrance_seamless',
// notre propre copie de la meteo et de la vigilance, refaite toutes les heures par la tache automatique du depot
copie=(n,max)=>new Promise((ok,ko)=>{const z=setTimeout(ko,4000);fetch('https://raw.githubusercontent.com/antho19982a-cmd/capiscu/donnees/'+n+'.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(c=>{clearTimeout(z);Date.now()-c.t<max?ok(c.d):ko()}).catch(ko)}),
// la meteo est gardee 15 minutes dans le navigateur. Si le service ne repond pas : nouveaux essais, puis derniere meteo connue (12 heures au plus)
get=async(u,nom)=>{const K='meteo:'+u;let c=null;try{c=JSON.parse(localStorage.getItem(K))}catch(_){}const age=c?Date.now()-c.t:1/0;if(age<9e5)return c.d;
let d;try{d=await copie(nom,nom.includes('/')?18e6:108e5)}catch(_){}
try{d=d||await new Promise((ok,ko)=>{let n=0,rates=0,fini=0;const arret=f=>x=>{fini=1;f(x)},go=()=>{if(fini||n>3)return;n++;fetch(u).then(r=>{if(r.status===429)return arret(ko)();if(!r.ok)throw 0;return r.json().then(arret(ok))}).catch(()=>{if(++rates>3)arret(ko)();else if(rates===n)setTimeout(go,600)})};go();[2500,6000,12000].forEach(t=>setTimeout(go,t));setTimeout(arret(ko),26000)});
try{const k=Object.keys(localStorage).filter(x=>x.startsWith('meteo:'));if(k.length>11)k.map(x=>[JSON.parse(localStorage.getItem(x)).t,x]).sort((a,b)=>a[0]-b[0]).slice(0,k.length-11).forEach(x=>localStorage.removeItem(x[1]));localStorage.setItem(K,JSON.stringify({t:Date.now(),d}))}catch(_){}return d}
catch(e){if(age<432e5)return c.d;throw e}},
phrase=(g,nuit,V)=>{const n=k=>g.flatMap((x,i)=>k.includes(x)?[i]:[]),N=g.length,o=n(['orage']),p=n(['pluie']),e=n(['neige']),b=n(['clair','voile']),q=n(['voile']),c=n(['nuage']),f=n(['brume']),ou=a=>a.length>=N-1?'partout':a.length>4?'sur une bonne partie de l’île':et(a.map(i=>V[i][1])),
// les mots suivent les icones : un soleil cache par un nuage n'est pas un plein soleil
qm=q.length*2>b.length,bo=nuit?(qm?'Quelques nuages':'Un ciel dégagé'):qm?'Du soleil et quelques nuages':'Du soleil';
if(o.length)return`Des orages ${ou(o)}.`;if(e.length)return`De la neige ${ou(e)}.${p.length?` De la pluie ${ou(p)}.`:''}`;if(p.length)return`De la pluie ${ou(p)}.${p.length>=N-1||!b.length&&c.length<5?'':b.length+p.length===N?` ${bo} ailleurs.`:b.length>3?` ${nuit?'Des éclaircies':'Du soleil'} et des nuages ailleurs.`:c.length>4?' Des nuages ailleurs.':''}`;
if(b.length===N)return`${bo} partout${q.length&&!qm?`, avec quelques nuages ${ou(q)}`:''}.`;if(b.length>=N-3)return`${bo} presque partout.`;if(c.length>=N-2)return`Un ciel couvert ${c.length===N?'':'presque '}partout.`;if(f.length>3)return`Du brouillard ${ou(f)}.`;return b.length>c.length?`${bo}${qm?'. Un':', et un'} ciel couvert ${ou(c)}.`:`Beaucoup de nuages.${b.length?` ${nuit?'Un ciel plus dégagé':qm?'Des éclaircies':'Du soleil'} ${ou(b)}.`:''}`},
etiquettes=(id,V)=>{$(id).innerHTML=V.map(v=>`<div class="mv${v[6]?' g':''}" style="left:${11+v[4]*.704}%;top:${v[5]*.9995}%"><i></i><div><b></b><span>${v[0]}</span></div></div>`).join('');return[...$(id).children].map(e=>({i:e.querySelector('i'),b:e.querySelector('b'),k:''}))},
pose=(E,X)=>E.forEach((e,i)=>{const x=X[i],k=x.g+x.j;if(k!==e.k){e.i.innerHTML=x.s||IC(x.g,x.j);e.k=k}e.b.textContent=deg(x.t)}),
// les massifs ou le risque d'avalanche est d'au moins 3 sur 5
massifs=(v,now)=>{const a=v&&v.av;if(!a||a.jour!==quand(now,{year:'numeric',month:'2-digit',day:'2-digit'}).split('/').reverse().join('-'))return[];const g={};a.l.filter(x=>x.n>2).forEach(x=>{const k=x.n+'/'+x.alt;(g[k]=g[k]||{n:x.n,alt:x.alt,m:[]}).m.push(x.m)});return Object.values(g).sort((a,b)=>b.n-a.n)},
lieuM=x=>(x.alt?`au-dessus de ${nb(x.alt).replace(/\s/g,'\u00a0')}\u00a0m `:'')+(x.m.length>1?'dans les massifs du '+x.m.join(' et du '):'dans le massif du '+x.m[0]),
// les bulletins en cours, en une phrase simple
vigi=(v,now)=>{const NV={vert:0,jaune:1,orange:2,rouge:3},j=x=>quand(x,{year:'numeric',month:'2-digit',day:'2-digit'}),hh=x=>heure(x).replace(/^0.h$/,'minuit'),A=v.l.map(x=>({...x,a:new Date(x.debut),z:new Date(x.fin)})),au=j(now),dm=j(new Date(+now+864e5)),act=A.filter(x=>x.z>now&&(x.a<=now||j(x.a)===au)),D=A.filter(x=>j(x.a)===dm||x.a<=now&&j(new Date(x.z-1))===dm),
fort=L=>L.reduce((a,x)=>NV[x.c]>NV[a]?x.c:a,'vert'),co=z=>fort(act.filter(x=>x.d===z)),
// une ligne par phenomene : « orange en Haute-Corse et jaune en Corse-du-Sud pour le vent »
dit=L=>[...new Set(L.map(x=>x.p))].map(p=>{const q=L.filter(x=>x.p===p),c=z=>fort(q.filter(x=>x.d===z)),n=c('2B'),s=c('2A');return[Math.max(NV[n],NV[s]),(n===s?n+' dans toute la Corse':[n!=='vert'&&n+' en Haute-Corse',s!=='vert'&&s+' en Corse-du-Sud'].filter(Boolean).join(' et '))+(p?' pour '+p:'')]}).sort((a,b)=>b[0]-a[0]).map(x=>x[1]).join(', '),
mc=fort(act),mp=[...new Set(act.filter(x=>x.c===mc&&x.p).map(x=>x.p))],zs=new Set(act.map(x=>x.d)),un=new Set(act.map(x=>x.c)).size<2&&new Set([...new Set(act.map(x=>x.p))].map(p=>[...new Set(act.filter(x=>x.p===p).map(x=>x.d))].sort().join())).size<2,
mf=act.length&&act.every(x=>+x.z===+act[0].z),plus=act.length&&act.every(x=>x.a>now&&+x.a===+act[0].a),qd=mf&&plus?` de ${hh(act[0].a)} à ${hh(act[0].z)}`:mf&&act.every(x=>x.a<=now)?` jusqu’à ${hh(act[0].z)}`:plus?` à partir de ${hh(act[0].a)}`:'',t=[];
if(!act.length)t.push('Aucune vigilance en cours.');else t.push((un?(zs.size>1?'Toute la Corse':zs.has('2B')?'La Haute-Corse':'La Corse-du-Sud')+' est concernée':maj(dit(act)))+qd+'.');
if(act.some(x=>/avalanche/.test(x.p)))massifs(v,now).forEach(x=>t.push(`Risque d’avalanche de ${x.n} sur 5 ${lieuM(x)}.`));
if(D.length)t.push(`Demain, ${dit(D)}.`);else if(v.demain)t.push(act.length?'Retour au vert demain.':'Rien d’annoncé pour demain.');
return{hauteCorse:co('2B'),corseDuSud:co('2A'),couleur:mc,sujet:et(mp)||'',titre:act.length?maj(mc)+(mp.length?' pour '+et(mp):''):'Vert sur toute la Corse',texte:t.join(' '),emise:new Date(v.emise),n:act.length}},
CV={vert:'#5DBB7A',jaune:'#FFD447',orange:'#FF9A3D',rouge:'#E5383B',gris:'#4B757C'},DP=__DEP__,
dessinV=(v,k)=>`<svg class="${k||''}" viewBox="0 0 91 200" role="img" aria-label="Haute-Corse en ${v.hauteCorse}, Corse-du-Sud en ${v.corseDuSud}"><path d="${DP['2B']}" fill="${CV[v.hauteCorse]}" stroke="#0F464D" stroke-width="1.6" stroke-linejoin="round"/><path d="${DP['2A']}" fill="${CV[v.corseDuSud]}" stroke="#0F464D" stroke-width="1.6" stroke-linejoin="round"/></svg>`,
// le bulletin de la copie, sinon celui saisi à la main dans infos.js
// les vraies mesures : thermometres des aeroports, un message toutes les 30 minutes. Lues en direct, sinon dans notre copie
AERO=[['LFKB','Bastia','de Bastia',42.5406,9.4853],['LFKC','Calvi','de Calvi',42.5228,8.7911],['LFKJ','Ajaccio','d’Ajaccio',41.9306,8.7928],['LFKF','Figari','de Figari',41.5006,9.0978],['LFKS','Solenzara','de Solenzara',41.9244,9.4056]],
mesurer=async()=>{const N={};const met=(k,t,c)=>{const a=AERO.find(x=>x[0]===k||'à '+x[1]===k);if(a&&isFinite(c)&&c>-25&&c<50&&Date.now()-t<54e5&&t-Date.now()<6e5&&!(N[a[0]]&&N[a[0]].t>=t))N[a[0]]={n:a[1],de:a[2],la:a[3],lo:a[4],t,c}};
await Promise.all([(async()=>{const q=new AbortController,z=setTimeout(()=>q.abort(),3000);try{const j=await(await fetch('https://mesonet.agron.iastate.edu/api/1/currents.json?'+AERO.map(a=>'station='+a[0]).join('&'),{signal:q.signal})).json();j.data.forEach(x=>x.tmpf!=null&&met(x.station,Date.parse(x.utc_valid),Math.round((x.tmpf-32)/1.8)))}catch(_){}clearTimeout(z)})(),
copie('releves',72e5).then(L=>L.forEach(x=>met(x.n,x.t,x.c))).catch(()=>{})]);return AERO.map(a=>N[a[0]]).filter(Boolean)},
loin=(m,la,lo)=>Math.hypot(m.la-la,(m.lo-lo)*.744)*111.2,
// un village de plaine a moins de 8 km d'un aeroport : la courbe part de la mesure et rejoint la prevision en 4 heures le jour, et 2 heures apres le lever du soleil la nuit
recaler=(w,M,la,lo)=>{const m=M.filter(x=>loin(x,la,lo)<=8).sort((a,b)=>loin(a,la,lo)-loin(b,la,lo))[0];if(!m||w.elevation>130)return null;const T=w.hourly.time.map(t=>+paris(t)),t=w.hourly.temperature_2m,a=w.hourly.apparent_temperature,k=T.findLastIndex(x=>x<=m.t);if(k<0||t[k]==null||t[k+1]==null)return null;
const e=m.c-(t[k]+(t[k+1]-t[k])*(m.t-T[k])/36e5);if(Math.abs(e)>9)return null;const J=w.hourly.is_day,l=J[k]?k+4:J.indexOf(1,k+1)+2,du=Math.max(144e5,(T[l]||0)-m.t);for(let i=k+(T[k]<m.t?1:0);i<T.length&&T[i]<m.t+du;i++){const d=e*(1-(T[i]-m.t)/du)**.7;if(t[i]!=null)t[i]+=d;if(a&&a[i]!=null)a[i]+=d}return m},
direct=M=>{const p=$('me');if(!p||!M.length)return;const x=Math.max(...M.map(m=>m.t)),L=M.filter(m=>x-m.t<36e5),y=Math.min(...L.map(m=>m.t));p.innerHTML=`<span>Mesuré ${y<x?`entre ${heure(new Date(y))} et`:'à'} ${heure(new Date(x))} dans les aéroports</span>`+L.map(m=>`<span>${m.n} <b>${deg(m.c)}</b></span>`).join('');p.hidden=false},
lireVigi=async()=>{const m=INFOS.vigilance;try{const c=await copie('vigilance',108e5);if(!c.emise)throw 0;const v=vigi(c,new Date);return{...v,e:v.emise,s:', transmis par MeteoAlarm (EUMETNET). Un retard est possible.'}}catch(_){return m&&paris(m.fin)>Date.now()&&Date.now()-paris(m.emise)<36e6?{...m,e:paris(m.emise),s:'.'}:null}},
vigilance=async()=>{const v=await lireVigi();
if(v){$('vg').hidden=false;$('vg').innerHTML=`${dessinV(v)}<div><b>${h(v.titre)}</b><p>${h(v.texte)}</p><p class="s">Bulletin de Météo-France du ${quand(v.e,{day:'numeric',month:'long'})} à ${heure(v.e)}${v.s}</p></div>`}
$('vo').innerHTML='<p class="s" style="margin:0">La carte officielle, mise à jour en direct par Météo-France</p><iframe src="https://vigilance.meteofrance.fr/fr/widget-vigilance/vigilance" title="Carte de vigilance de Météo-France, aujourd’hui et demain" sandbox="allow-scripts allow-same-origin" tabindex="-1" loading="lazy"></iframe>'};
document.body.insertAdjacentHTML('beforeend','<svg width="0" height="0" style="position:absolute" aria-hidden="true"><radialGradient id="so" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#FFB09A"/><stop offset=".5" stop-color="#FF7A68"/><stop offset="1" stop-color="#EE4F42"/></radialGradient></svg>');

const MES=$('me')||document.body.dataset.c?mesurer():Promise.resolve([]);
// un onglet rouvert apres plus de 30 minutes : la page se recharge, pour ne jamais montrer une vieille meteo
if($('me')||document.body.dataset.c){const ne=Date.now();document.addEventListener('visibilitychange',()=>{if(!document.hidden&&Date.now()-ne>18e5&&scrollY<innerHeight*1.5)location.reload()})}
