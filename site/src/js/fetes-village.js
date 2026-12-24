// ---- messes de Noël et fêtes autour d'un village
const VI_=__VIL__,NO_=__NOE__,rv=$('rv'),mnt=new Date,LB=$('lb'),dist=(a,b,c,d)=>Math.hypot((a-c)*111.2,(b-d)*82.6),hm=m=>m===1440?'Minuit':Math.floor(m/60)+'\u00a0h'+(m%60?'\u00a0'+String(m%60).padStart(2,'0'):''),
inst=([j,m])=>Date.UTC(2026,11,j,0,m)-36e5,auj=+quand(mnt,{day:'numeric'}),jr=(j,m)=>j===auj?(m>=1020?'ce soir':'aujourd’hui'):j===auj+1?'demain':'le '+j,
// une messe reste affichée jusqu'à 15 minutes après son début
reste=()=>NO_.map(n=>({n,H:n[3].filter(t=>inst(t)>mnt-9e5)})).filter(x=>x.H.length);
let vil=null,plus=6,FI=null;
const T=new Map,cl_=(a,b)=>vil+'|'+a+','+b,mn=t=>{t=Math.max(1,Math.round(t));return t<60?t+'\u00a0min':Math.floor(t/60)+'\u00a0h'+(t%60?'\u00a0'+String(t%60).padStart(2,'0'):'')},
chv='<svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.500l5 5 5-5" fill="none" stroke="#A3D3DA" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
// temps en voiture dès qu'il est connu, distance en attendant
lo=(a,b)=>{const v=VI_[vil],d=dist(v[2],v[3],a,b),t=T.get(cl_(a,b));return d<1.5?'sur place':t?mn(t):Math.round(d)+'\u00a0km'},
suite=H=>{const G={};H.slice(1).forEach(([j,m])=>(G[j]=G[j]||[]).push(m===1440?'minuit':hm(m)));return Object.entries(G).map(([j,t])=>(+j===H[0][0]?'':(+j===auj+1?'demain ':'le '+j+' '))+'à '+et(t)).join(', ')},
lm=x=>`<li><details data-n="${NO_.indexOf(x.n)}" data-h="${x.H[0].join()}"><summary><span class="dj"><b>${hm(x.H[0][1])}</b><i>${jr(...x.H[0])}</i></span><span class="cn"><b>${h(x.n[1])}</b>${x.n[2]?`<span>${h(x.n[2])}</span>`:''}${x.H.length>1?`<span>Puis ${suite(x.H)}</span>`:''}</span><span class="km">${vil===null?'':`<span data-k="${x.n[4]},${x.n[5]}">${lo(x.n[4],x.n[5])}</span>`}${chv}</span></summary><div class="dt"></div></details></li>`,
MC_=['janv.','fév.','mars','avril','mai','juin','juil.','août','sept.','oct.','nov.','déc.'],
lf=i=>{const c=C[i],a=new Date(c[2]+'T12:00Z'),j=a.getUTCDate();return`<li><a href="#co${i}"><span class="dj"><b>${j===1?'1er':j}</b><i>${MC_[a.getUTCMonth()]}</i></span><span class="cn"><b>${h(c[0])}</b><span>${h(c[6])}${c[4]?'':', à confirmer'}</span></span><span class="km">${vil===null?'':`<span data-k="${c[9]},${c[10]}">${lo(c[9],c[10])}</span>`}</span></a></li>`},
avenir=()=>C.map((c,i)=>i).filter(i=>C[i][5]&&C[i][3]>=au),
de=n=>/^L’/.test(n)?'de '+n:(/^[AEIOUYÉÈÎ]/.test(n)?'d’':'de ')+n,
FL={'':['Toutes',()=>1],soir:['Aujourd’hui',t=>t[0]===auj],dem:['Demain',t=>t[0]===auj+1],enf:['Avec les enfants',(t,n)=>/enfant|crèche|famille|jeunes/i.test(n[2])],min:['À minuit',t=>t[1]===1440]},
tri=(R,k)=>R.map(x=>({n:x.n,H:x.H.filter(t=>FL[k][1](t,x.n))})).filter(x=>x.H.length);
let agenda=[];
// l'IGN calcule les trajets. Il accepte 5 demandes par seconde, on reste en dessous et on relance les refus
let enc='';
const trajets=async L=>{const v0=vil,v=VI_[v0],Q=[...new Set(L.map(x=>x.join()))].map(s=>s.split(',').map(Number)).filter(([a,b])=>dist(v[2],v[3],a,b)>=1.5&&!T.has(cl_(a,b))),cle=v0+'>'+Q.join(';');if(!Q.length||cle===enc)return;enc=cle;
const pause=t=>new Promise(r=>setTimeout(r,t)),un=async(q,essai)=>{let r;try{r=await fetch(`https://data.geopf.fr/navigation/itineraire?resource=bdtopo-osrm&start=${v[3]},${v[2]}&end=${q[1]},${q[0]}&profile=car&optimization=fastest&getSteps=false&getBbox=false&geometryFormat=polyline&crs=EPSG:4326&distanceUnit=kilometer&timeUnit=minute`,{signal:AbortSignal.timeout(7e3)})}catch(_){}
if(vil!==v0)return;if(!r||!r.ok){if(essai<3){await pause(1200*essai+Math.random()*600);return vil===v0&&un(q,essai+1)}T.set(v0+'|'+q.join(),0);return}
let t=0;try{t=(await r.json()).duration||0}catch(_){}T.set(v0+'|'+q.join(),t);if(t&&vil===v0)rv.querySelectorAll(`[data-k="${q}"]`).forEach(e=>e.textContent=mn(t))},W=[];
for(const q of Q){if(vil!==v0)return;W.push(un(q,1));await pause(280)}await Promise.all(W);if(vil===v0&&!rv.querySelector('details[open]'))voir()};
const voir=()=>{const R0=reste();LB.textContent=R0.length?'Trouve la messe de Noël la plus proche':'Trouve les fêtes près de ton village';$('tn').hidden=!R0.length;if(!R0.length)$('ai').textContent='Choisis ton village pour voir les processions, les pèlerinages et les fêtes patronales les plus proches.';
let k=FI===null?(vil===null&&tri(R0,'min').length?'min':''):FI;if(!tri(R0,k).length)k='';const R=tri(R0,k),
puces=R0.length?`<div class="ch2 fm" role="group" aria-label="Trier les messes">${Object.entries(FL).filter(([c])=>!c||tri(R0,c).length).map(([c,f])=>`<button type="button" data-f="${c}" aria-pressed="${c===k}">${f[0]}</button>`).join('')}</div>`:'';
if(vil===null){agenda=[];if(R.length){R.sort((a,b)=>inst(a.H[0])-inst(b.H[0]));const n=R.reduce((s,x)=>s+x.H.length,0),pl=Math.max(plus,8);
rv.innerHTML=`<h2>${{'':'Les prochaines messes de Noël',soir:'Les messes d’aujourd’hui',dem:'Les messes de demain',enf:`${n} messes avec les enfants ou une crèche vivante`,min:n>1?`${n} messes commencent à minuit pile`:'Une messe commence à minuit pile'}[k]}</h2>${puces}<ul>${R.slice(0,pl).map(lm).join('')}</ul>${R.length>pl?'<div class="ab"><button type="button" data-a="plus">Voir plus de messes</button></div>':''}`}
else rv.innerHTML=`<h2>Les prochaines fêtes</h2><ul>${avenir().slice(0,5).map(lf).join('')}</ul>`;return}
const v=VI_[vil],D=(a,b)=>dist(v[2],v[3],a,b);
// les fêtes à moins de 20 km, sinon les 4 plus proches
const F=avenir().map(i=>[i,D(C[i][9],C[i][10])]).sort((a,b)=>a[1]-b[1]);let P=F.filter(x=>x[1]<20);if(P.length<4)P=F.slice(0,4);const nf=P.length;P.sort((a,b)=>C[a[0]][2]<C[b[0]][2]?-1:C[a[0]][2]>C[b[0]][2]?1:a[1]-b[1]);agenda=P.map(x=>x[0]).filter(i=>C[i][4]);P=P.slice(0,plus<9?6:99);
// les plus proches à vol d'oiseau, puis classées par temps de route
const M=R.map(x=>[x,D(x.n[4],x.n[5])]).sort((a,b)=>a[1]-b[1]),K=M.slice(0,plus+4),mi=([x,d])=>d<1.5?0:T.get(cl_(x.n[4],x.n[5]))||d*1.7,heu=(a,b)=>inst(a[0].H[0])-inst(b[0].H[0]);
K.sort((a,b)=>mi(a)-mi(b)||heu(a,b));const route=[...K.map(x=>[x[0].n[4],x[0].n[5]]),...P.map(x=>[C[x[0]][9],C[x[0]][10]])],calc=route.some(q=>T.get(cl_(...q)));
rv.innerHTML=`<h2>Autour ${h(de(v[0]))}</h2>${v[4]?`<p class="sa">${h(v[4])}</p>`:''}${K.length?`<h3>Messes de Noël</h3>${puces}<ul>${K.slice(0,plus).map(x=>lm(x[0])).join('')}</ul>${M.length>plus?'<div class="ab"><button type="button" data-a="plus">Voir plus de messes</button></div>':''}`:''}<h3>${K.length?'Prochaines fêtes':'Les prochaines fêtes'}</h3><ul>${P.map(x=>lf(x[0])).join('')}</ul><div class="ab">${nf>6&&plus<9?`<button type="button" data-a="plus">Voir les ${nf} fêtes</button>`:''}${agenda.length?'<button type="button" data-a="ag">Ajouter ces fêtes à mon agenda</button>':''}<button type="button" data-a="page">Envoyer cette liste</button></div><p class="s">${calc?'Temps en voiture calculés par l’IGN depuis le centre du village, hors neige et circulation.':'Distances à vol d’oiseau.'}</p>`;
trajets(route)},
aller=k=>{vil=k;plus=6;FI=null;voir();try{localStorage.setItem('fetes-village',VI_[k][1]);history.replaceState(null,'','?v='+VI_[k][1])}catch(_){}if(innerWidth<960)rv.scrollIntoView({behavior:'smooth',block:'start'})},
ec=s=>String(s).replace(/([,;\\])/g,'\\$1'),stamp=t=>new Date(t).toISOString().replace(/[-:]|\.\d+/g,''),
fichier=E=>{const t=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Capiscu//Fetes 2027//FR',...E.flatMap(e=>['BEGIN:VEVENT','DTSTAMP:'+stamp(Date.now()),...e,'END:VEVENT']),'END:VCALENDAR'].join('\r\n'),a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t],{type:'text/calendar'}));a.download='fetes.ics';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),4e3)},
envoyer=async(b,text,v)=>{const url='https://capiscu.fr/fetes-catholiques/'+(v?'?v='+v:'');try{if(navigator.share)return await navigator.share({text,url});await navigator.clipboard.writeText(text+' '+url);const t=b.textContent;b.textContent='Copié';setTimeout(()=>b.textContent=t,2e3)}catch(_){}},
// le lieu demandé au GPS du téléphone : l'église quand elle a un nom, sinon le village
gps=(q,la,lo_)=>'https://www.google.com/maps/dir/?api=1&destination='+encodeURIComponent(q||la+','+lo_),
eglise=n=>{const m=/^(Église|Chapelle|Cathédrale|Notre-Dame|Couvent)[^,]*/.exec(n[2]);return(m&&m[0]!=='Église du village'&&m[0]!=='Église latine'?m[0]+', ':'Église, ')+n[1]+', Corse'},
a_=l=>/^(Église|Chapelle|Cathédrale)/.test(l)?' à '+(/^Église/.test(l)?'l’é'+l.slice(1):'la '+l[0].toLowerCase()+l.slice(1)):/^Couvent/.test(l)?' au c'+l.slice(1):' à '+l,
CIEL={clair:'ciel clair',voile:'quelques nuages',nuage:'ciel couvert',brume:'brume',pluie:'pluie',neige:'neige',orage:'orage'};
chercher(__POP__,n=>{const k=VI_.findIndex(v=>v[0]===n);if(k>=0)aller(k)});
// une messe ouverte : la météo à cette heure-là, l'itinéraire, l'agenda, le partage
rv.addEventListener('toggle',async e=>{const d=e.target;if(!d.open||d.dataset.f||!d.dataset.n)return;d.dataset.f=1;const n=NO_[d.dataset.n],[j,m]=d.dataset.h.split(',').map(Number),z=d.querySelector('.dt');
z.innerHTML=`<p hidden></p><div class="ab"><a href="${h(gps(eglise(n)))}" target="_blank" rel="noopener">Itinéraire</a><button type="button" data-a="mag">Agenda</button><button type="button" data-a="men">Envoyer</button></div>`;
try{const q=new Date(Date.UTC(2026,11,j,Math.floor(m/60))).toISOString().slice(0,16),
// la copie du site est refaite toutes les heures, Open-Meteo sert de secours
H=await copie('communes/'+n[0],108e5).then(d=>{const k=d.hourly.time.indexOf(q);if(k<0)throw 0;const x=a=>[d.hourly[a][k]];return{temperature_2m:x('temperature_2m'),weather_code:x('weather_code'),wind_gusts_10m:x('wind_gusts_10m')}}).catch(async()=>(await(await fetch(`https://api.open-meteo.com/v1/forecast?latitude=${n[4]}&longitude=${n[5]}&hourly=temperature_2m,weather_code,wind_gusts_10m&start_hour=${q}&end_hour=${q}${MF}`)).json()).hourly);if(H.temperature_2m[0]==null)return;const g=GR(H.weather_code[0]),p=z.querySelector('p'),hr=+q.slice(11,13),ra=Math.round(H.wind_gusts_10m[0]);p.innerHTML=IC(g,hr>7&&hr<17?1:0)+`<span>${deg(H.temperature_2m[0])} et ${CIEL[g]} prévus à ${m===1440?'minuit':hm(m)}${ra>=50?`, rafales à ${ra}\u00a0km/h`:''}</span>`;p.hidden=false}catch(_){}},true);
rv.addEventListener('click',e=>{const f=e.target.closest('[data-f]:not(details)');if(f){FI=f.dataset.f;plus=6;voir();const b=rv.querySelector(`button[data-f="${FI}"]`);if(b)b.focus({preventScroll:true});return}
const b=e.target.closest('[data-a]');if(!b)return;const A=b.dataset.a;if(A==='plus'){plus+=8;voir();return}
if(A==='ag')return fichier(agenda.map(i=>{const c=C[i];return['UID:fete-'+i+'-2027@capiscu.fr','DTSTART;VALUE=DATE:'+c[2].replace(/-/g,''),'DTEND;VALUE=DATE:'+lendemain(c[3]),'SUMMARY:'+ec(c[0]+', '+c[6]),'LOCATION:'+ec(c[6]+', Corse'),'URL:https://capiscu.fr/fetes-catholiques/']}));
if(A==='page')return envoyer(b,(reste().length?'Les messes de Noël et les fêtes autour ':'Les fêtes catholiques autour ')+de(VI_[vil][0]),VI_[vil][1]);
const d=b.closest('details'),n=NO_[d.dataset.n],t=d.dataset.h.split(',').map(Number),ou=(n[2]?n[2].split(',')[0]+', ':'')+n[1];
if(A==='mag')return fichier([['UID:messe-'+d.dataset.n+'-'+t.join('-')+'@capiscu.fr','DTSTART:'+stamp(inst(t)),'DTEND:'+stamp(inst(t)+36e5),'SUMMARY:'+ec('Messe de Noël, '+n[1]),'LOCATION:'+ec(ou+', Corse'),'URL:https://capiscu.fr/fetes-catholiques/?v='+n[0]]]);
const w=n[2].split(',')[0],eg=/^(Église|Chapelle|Cathédrale|Notre-Dame)/.test(w)?' ('+w+')':'';envoyer(b,`Messe de Noël${a_(n[1])}${eg}, ${t[0]===24?'jeudi 24':'vendredi 25'} décembre à ${t[1]===1440?'minuit':hm(t[1])}`,n[0])});
// les mêmes boutons dans le calendrier de l'année
LI.forEach((l,i)=>{const c=C[i],d=l.querySelector('details');if(c[5])d.addEventListener('toggle',()=>{if(!d.open||d.dataset.g)return;d.dataset.g=1;const k=l.querySelector('.lk2'),a=document.createElement('a'),b=document.createElement('button');a.href=gps('',c[9],c[10]);a.target='_blank';a.rel='noopener';a.textContent='Itinéraire';b.type='button';b.textContent='Envoyer';b.addEventListener('click',()=>envoyer(b,`${c[0]}${en(c[6])}, ${c[11]}`,c[5]));k.append(a,b)})});
$('gp').addEventListener('click',()=>{const b=$('gp'),t='Autour de moi',dit=x=>{b.textContent=x;setTimeout(()=>b.textContent=t,2500)};if(!navigator.geolocation)return dit('Position introuvable');b.textContent='Je cherche…';
navigator.geolocation.getCurrentPosition(p=>{const{latitude:a,longitude:n}=p.coords;if(a<41.2||a>43.2||n<8.3||n>9.8)return dit('Tu n’es pas en Corse');b.textContent=t;let k=0,m=99;VI_.forEach((c,i)=>{const d=dist(a,n,c[2],c[3]);if(d<m){m=d;k=i}});aller(k)},()=>dit('Position introuvable'),{timeout:8000,maximumAge:6e5})});
// iPhone, iPad et Mac savent suivre un agenda en ligne, il se met alors à jour tout seul
if(/iPhone|iPad|Macintosh/.test(navigator.userAgent))$('ab').href='webcal://capiscu.fr/fetes-catholiques/fetes.ics';
// un lien envoyé ouvre directement le bon village
const lv=new URLSearchParams(location.search).get('v'),kv=VI_.findIndex(v=>v[1]===lv);if(kv>=0)vil=kv;else try{const k=VI_.findIndex(v=>v[1]===localStorage.getItem('fetes-village'));if(k>=0)vil=k}catch(_){}
voir();if(kv>=0&&!location.hash&&innerWidth<960)(document.fonts?document.fonts.ready:Promise.resolve()).then(()=>rv.scrollIntoView({block:'start'}));setInterval(voir_,6e4);function voir_(){mnt.setTime(Date.now());if(plus===6&&reste().length&&!rv.querySelector('details[open]'))voir()}
