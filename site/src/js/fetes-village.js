// ---- messes de Noël et fêtes autour d'un village
const VI_=__VIL__,NO_=__NOE__,rv=$('rv'),mnt=new Date,LB=$('lb'),dist=(a,b,c,d)=>Math.hypot((a-c)*111.2,(b-d)*82.6),hm=m=>m===1440?'Minuit':Math.floor(m/60)+'\u00a0h'+(m%60?'\u00a0'+String(m%60).padStart(2,'0'):''),
inst=([j,m])=>Date.UTC(2026,11,j,0,m)-36e5,auj=+quand(mnt,{day:'numeric'}),jr=(j,m)=>j===auj?(m>=1020?'ce soir':'aujourd’hui'):j===auj+1?'demain':'le '+j,
// une messe reste affichée jusqu'à 15 minutes après son début
reste=()=>NO_.map(n=>({n,H:n[3].filter(t=>inst(t)>mnt-9e5)})).filter(x=>x.H.length);
let vil=null,plus=6;
const km=d=>d<1.5?'sur place':'à\u00a0'+Math.round(d)+'\u00a0km',
suite=H=>{const G={};H.slice(1).forEach(([j,m])=>(G[j]=G[j]||[]).push(m===1440?'minuit':hm(m)));return Object.entries(G).map(([j,t])=>(+j===H[0][0]?'':(+j===auj+1?'demain ':'le '+j+' '))+'à '+et(t)).join(', ')},
lm=(x,d)=>`<li><div><span class="dj"><b>${hm(x.H[0][1])}</b><i>${jr(...x.H[0])}</i></span><span class="cn"><b>${h(x.n[1])}</b>${x.n[2]?`<span>${h(x.n[2])}</span>`:''}${x.H.length>1?`<span>Puis ${suite(x.H)}</span>`:''}</span>${d===undefined?'':`<span class="km">${km(d)}</span>`}</div></li>`,
lf=(i,d)=>{const c=C[i],a=new Date(c[2]+'T12:00Z'),j=a.getUTCDate();return`<li><a href="#co${i}"><span class="dj"><b>${j===1?'1er':j}</b><i>${MO_[a.getUTCMonth()].replace('janvier','janv.').replace('février','fév.').replace('juillet','juil.').replace('septembre','sept.').replace('octobre','oct.').replace('novembre','nov.').replace('décembre','déc.')}</i></span><span class="cn"><b>${h(c[0])}</b><span>${h(c[6])}${c[4]?'':', à confirmer'}</span></span>${d===undefined?'':`<span class="km">${km(d)}</span>`}</a></li>`},
avenir=()=>C.map((c,i)=>i).filter(i=>C[i][5]&&C[i][3]>=au),
de=n=>/^L’/.test(n)?'de '+n:(/^[AEIOUYÉÈÎ]/.test(n)?'d’':'de ')+n;
let agenda=[];
const voir=()=>{const R=reste();LB.textContent=R.length?'Trouve la messe de Noël la plus proche':'Trouve les fêtes près de ton village';$('tn').hidden=!R.length;if(!R.length)$('ai').textContent='Choisis ton village pour voir les processions, les pèlerinages et les fêtes patronales les plus proches.';
if(vil===null){agenda=[];if(R.length){const mi=R.map(x=>({n:x.n,H:x.H.filter(t=>t[1]===1440)})).filter(x=>x.H.length);
rv.innerHTML=mi.length?`<h2>${mi.length} messes commencent à minuit pile</h2><ul>${mi.map(x=>lm(x)).join('')}</ul>`:`<h2>Les prochaines messes de Noël</h2><ul>${R.sort((a,b)=>inst(a.H[0])-inst(b.H[0])).slice(0,plus).map(x=>lm(x)).join('')}</ul>`}
else rv.innerHTML=`<h2>Les prochaines fêtes</h2><ul>${avenir().slice(0,5).map(i=>lf(i)).join('')}</ul>`;return}
const v=VI_[vil],D=(a,b)=>dist(v[2],v[3],a,b);
// les fêtes à moins de 20 km, sinon les 4 plus proches
const F=avenir().map(i=>[i,D(C[i][9],C[i][10])]).sort((a,b)=>a[1]-b[1]);let P=F.filter(x=>x[1]<20);if(P.length<4)P=F.slice(0,4);const nf=P.length;P.sort((a,b)=>C[a[0]][2]<C[b[0]][2]?-1:C[a[0]][2]>C[b[0]][2]?1:a[1]-b[1]);agenda=P.map(x=>x[0]).filter(i=>C[i][4]);
const M=R.map(x=>[x,D(x.n[4],x.n[5])]).sort((a,b)=>(a[1]<1.5?0:a[1])-(b[1]<1.5?0:b[1])||inst(a[0].H[0])-inst(b[0].H[0]));
rv.innerHTML=`<h2>Autour ${h(de(v[0]))}</h2>${v[4]?`<p class="sa">${h(v[4])}</p>`:''}${M.length?`<h3>Messes de Noël</h3><ul>${M.slice(0,plus).map(x=>lm(...x)).join('')}</ul>${M.length>plus?'<div class="ab"><button type="button" data-a="plus">Voir plus de messes</button></div>':''}`:''}<h3>${M.length?'Prochaines fêtes':'Les prochaines fêtes'}</h3><ul>${P.slice(0,plus<9?6:99).map(x=>lf(...x)).join('')}</ul><div class="ab">${nf>6&&plus<9?`<button type="button" data-a="plus">Voir les ${nf} fêtes</button>`:''}${agenda.length?'<button type="button" data-a="ag">Ajouter ces fêtes à mon agenda</button>':''}</div><p class="s">Distances à vol d’oiseau.</p>`},
aller=k=>{vil=k;plus=6;voir();try{localStorage.setItem('fetes-village',VI_[k][1])}catch(_){}if(innerWidth<960)rv.scrollIntoView({behavior:'smooth',block:'start'})};
chercher(__POP__,n=>{const k=VI_.findIndex(v=>v[0]===n);if(k>=0)aller(k)});
rv.addEventListener('click',e=>{const b=e.target.closest('[data-a]');if(!b)return;if(b.dataset.a==='plus'){plus+=8;voir();return}
const ec=s=>s.replace(/([,;\\])/g,'\\$1'),t=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Capiscu//Fetes 2027//FR',...agenda.flatMap(i=>{const c=C[i];return['BEGIN:VEVENT','UID:fete-'+i+'-2027@capiscu.fr','DTSTAMP:'+new Date().toISOString().replace(/[-:]|\.\d+/g,''),'DTSTART;VALUE=DATE:'+c[2].replace(/-/g,''),'DTEND;VALUE=DATE:'+lendemain(c[3]),'SUMMARY:'+ec(c[0]+', '+c[6]),'LOCATION:'+ec(c[6]+', Corse'),'URL:https://capiscu.fr/fetes-catholiques/','END:VEVENT']}),'END:VCALENDAR'].join('\r\n'),a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t],{type:'text/calendar'}));a.download='fetes.ics';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),4e3)});
$('gp').addEventListener('click',()=>{const b=$('gp'),t='Autour de moi',dit=x=>{b.textContent=x;setTimeout(()=>b.textContent=t,2500)};if(!navigator.geolocation)return dit('Position introuvable');b.textContent='Je cherche…';
navigator.geolocation.getCurrentPosition(p=>{const{latitude:a,longitude:n}=p.coords;if(a<41.2||a>43.2||n<8.3||n>9.8)return dit('Tu n’es pas en Corse');b.textContent=t;let k=0,m=99;VI_.forEach((c,i)=>{const d=dist(a,n,c[2],c[3]);if(d<m){m=d;k=i}});aller(k)},()=>dit('Position introuvable'),{timeout:8000,maximumAge:6e5})});
// iPhone, iPad et Mac savent suivre un agenda en ligne, il se met alors à jour tout seul
if(/iPhone|iPad|Macintosh/.test(navigator.userAgent))$('ab').href='webcal://capiscu.fr/fetes-catholiques/fetes.ics';
try{const k=VI_.findIndex(v=>v[1]===localStorage.getItem('fetes-village'));if(k>=0)vil=k}catch(_){}
voir();setInterval(voir_,6e4);function voir_(){mnt.setTime(Date.now());if(plus===6&&reste().length)voir()}
