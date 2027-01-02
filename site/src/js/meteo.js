// ---- pages meteo
const q=$('q'),o=$('o');
// recherche d'une commune
{let li=[],s=0;const cle=CI.map(c=>sa(c[0])),fin=()=>{o.hidden=true;q.setAttribute('aria-expanded','false')},va=i=>{location.href='/meteo/'+CI[i][1]+'/'},
trace=()=>[...o.children].forEach((b,j)=>b.classList.toggle('on',j===s));
q.addEventListener('input',()=>{const v=sa(q.value);if(!v)return fin();li=cle.map((c,i)=>[c.startsWith(v)?0:(' '+c).includes(' '+v)?1:c.includes(v)?2:9,i]).filter(x=>x[0]<9).sort((a,b)=>a[0]-b[0]||cle[a[1]].length-cle[b[1]].length).slice(0,5).map(x=>x[1]);s=0;
o.innerHTML=li.length?li.map(i=>`<button type="button" data-i="${i}"><span>${h(CI[i][0])}</span></button>`).join(''):'<button type="button" disabled>Aucune commune trouvée</button>';trace();o.hidden=false;q.setAttribute('aria-expanded','true')});
q.addEventListener('keydown',e=>{if(o.hidden||!li.length)return;if(e.key==='Enter'){e.preventDefault();va(li[s])}else if(e.key==='Escape')fin();else if(/^Arrow(Up|Down)$/.test(e.key)){e.preventDefault();s=(s+(e.key==='ArrowDown'?1:-1)+li.length)%li.length;trace()}});
o.addEventListener('click',e=>{const b=e.target.closest('[data-i]');b&&va(+b.dataset.i)});document.addEventListener('pointerdown',e=>e.target.closest('.ch')||fin());
$('gp').addEventListener('click',()=>{const b=$('gp'),t=b.textContent,rate=()=>{b.textContent='Position introuvable';setTimeout(()=>b.textContent=t,2500)};if(!navigator.geolocation)return rate();b.textContent='Je cherche…';
navigator.geolocation.getCurrentPosition(p=>{const{latitude:a,longitude:n}=p.coords;if(a<41.2||a>43.2||n<8.3||n>9.8){b.textContent='Tu n’es pas en Corse';return setTimeout(()=>b.textContent=t,2500)}let k=0,m=9;CI.forEach((c,i)=>{const d=Math.hypot(c[2]-a,(c[3]-n)*.74);if(d<m){m=d;k=i}});va(k)},rate,{timeout:8000,maximumAge:6e5})})}

const jourNom=(t,c)=>{const d=paris(t.slice(0,10)+'T12:00'),k=Math.round((paris(t.slice(0,10)+'T00:00')-paris(quand(new Date,{year:'numeric',month:'2-digit',day:'2-digit'}).split('/').reverse().join('-')+'T00:00'))/864e5);return k===0?'Aujourd’hui':k===1?'Demain':maj(quand(d,{weekday:c?'short':'long'})).replace('.','')},
H=t=>+t.slice(11,13)+'\u00a0h',somme=(a,i,j)=>a.slice(i,j).reduce((x,y)=>x+(y||0),0);

// ===== la carte qui bouge
if($('sl'))(async()=>{
const L=__LIEUX__,V=L.filter(l=>l[4]!=null),nV=V.length,sl=$('sl'),E=etiquettes('mv',V),mm=$('mm'),img=mm.querySelector('picture');let W,S,U,i0=0,fin=95,j=-1,joue=0;
vigilance();
try{W=await get(`https://api.open-meteo.com/v1/forecast?latitude=${L.map(v=>v[2])}&longitude=${L.map(v=>v[3])}&hourly=temperature_2m,weather_code,wind_speed_10m,wind_direction_10m,wind_gusts_10m,is_day,sunshine_duration,precipitation&daily=sunrise,sunset&forecast_days=4${MF}`,'carte')}catch(_){$('mz').hidden=$('ou').hidden=$('ms').hidden=true;$('ph').textContent='La météo est indisponible pour le moment.';return}
{const M=await MES;direct(M);W.forEach((w,k)=>recaler(w,M,L[k][2],L[k][3]))}
const T=W[0].hourly.time,D=W[0].daily,ok=W.map(w=>w.hourly.temperature_2m.findLastIndex(x=>x!=null));fin=Math.min(...ok);i0=Math.max(0,T.findLastIndex(t=>paris(t)<=Date.now()+18e5));
sl.min=i0;sl.max=fin;sl.value=i0;
const pct=i=>(i-i0)/(fin-i0)*100,nj=Math.floor(fin/24)+1;
$('jj').innerHTML=[...Array(nj).keys()].map(d=>{const a=Math.max(i0,d*24),b=Math.min(fin,d*24+24);if(b-a<2)return'';return`<button type="button" data-d="${d}" style="left:${pct(a)}%;width:${pct(b)-pct(a)}%">${b-a<9?'':jourNom(T[d*24],1).replace('Aujourd’hui','Auj.')}</button>`}).join('');
// lumiere : 1 en plein jour, 0,42 la nuit, fondu autour du lever et du coucher
const lum=i=>{const d=Math.floor(i/24),x=i%24,f=s=>+s.slice(11,13)+s.slice(14,16)/60,z=(v)=>Math.min(1,Math.max(0,v*.7+.5)),a=z(x-f(D.sunrise[d])),b=z(f(D.sunset[d])-x);return .42+.58*Math.min(a,b)};
const heureDe=i=>{const w=W.slice(0,nV);return w.map(x=>({t:x.hourly.temperature_2m[i],g:ciel(x.hourly,i),j:x.hourly.is_day[i]}))};
const lignes=i=>{const d=Math.floor(i/24);let k=0;W.forEach((w,n)=>{if(w.hourly.wind_speed_10m[i]>W[k].hourly.wind_speed_10m[i])k=n});const w=W[k].hourly,v=w.wind_speed_10m[i],a=w.wind_direction_10m[i],r=w.wind_gusts_10m[i],mer=(n,t)=>{const s=S?.[n];if(!s)return'';const m=s.daily.wave_height_max[d],c=s.daily.wave_direction_dominant[d];return m==null?'':`<div>${m<.5?rd:fl(c)}<div><h3>${ME(m)} ${t}</h3><p>${m<.5?'Vagues sous 50\u00a0cm':`Houle ${PR[oc(c)]}, jusqu’à ${vg(m)}\u00a0m`}. Eau à\u00a0${Math.round(s.current.sea_surface_temperature)}°.</p></div></div>`};
$('ms').innerHTML=`<div>${v<10?calme:fl(a)}<div><h3>${v<10?'Vent faible':RO[oc(a)]}</h3><p>${v<10?'Moins de 10\u00a0km/h partout.':`Vent ${PR[oc(a)]}, ${Math.round(v)}\u00a0km/h ${L[k][1]}.${r>=50?` Rafales à ${Math.round(r)}\u00a0km/h.`:''}`}</p></div></div>`+mer(0,'à l’ouest')+mer(1,'à l’est')};
// ou aller : soleil, chaleur, cote abritee
const th='<svg viewBox="0 0 36 36" aria-hidden="true"><path d="M14 20.500V8a4 4 0 0 1 8 0v12.500a7.500 7.500 0 1 1-8 0Z" fill="none" stroke="#fff" stroke-width="3"/><path d="M18 14v12" stroke="#FF6B5A" stroke-width="4" stroke-linecap="round"/><circle cx="18" cy="26.500" r="4" fill="#FF6B5A"/></svg>';
const ouAller=d=>{const a=Math.max(i0,d*24),b=Math.min(fin+1,d*24+24),cs=Math.floor(+D.sunset[d].slice(11,13)),R=W.map((w,n)=>({n,s:somme(w.hourly.sunshine_duration,a+1,b)/3600,t:Math.max(...w.hourly.temperature_2m.slice(Math.max(a,d*24+8),Math.min(b,d*24+cs+2)))})),lieu=n=>maj(L[n][1].replace(/^(à |au |aux |en )/,m=>m==='au '?'Le ':m==='aux '?'Les ':'')),
tri=[...R].sort((x,y)=>y.s-x.s),m=tri[0],pres=R.filter(r=>r.s>=m.s*.88).length,hs=x=>x<1.5?(x<.75?'moins d’1 heure':'1 heure'):Math.round(x)+' heures';
const S1=m.s<.5?['Pas de soleil prévu','Le ciel reste bouché sur toute l’île.']:pres>=L.length*.7?['Presque partout',`Environ ${hs(m.s)} de soleil sur la plus grande partie de l’île.`]:(()=>{const e=R.filter(r=>r.s>=m.s-.4).sort((x,y)=>y.t-x.t)[0],z=tri.at(-1);return[lieu(e.n),`${maj(hs(e.s))} de soleil, contre ${hs(z.s)} ${L[z.n][1]}.`]})();
const c=[...R].sort((x,y)=>y.t-x.t),f=c.at(-1),chaud=c[0].t>=30,S2=chaud?[lieu(f.n),`${deg(f.t)} au plus chaud, contre ${deg(c[0].t)} ${L[c[0].n][1]}.`]:[lieu(c[0].n),`Jusqu’à ${deg(c[0].t)}, contre ${deg(f.t)} ${L[f.n][1]}.`];
const p=Math.max(i0,d*24+11),z=Math.max(p+1,d*24+18),P=L.flatMap((l,n)=>l[7]?[{n,v:somme(W[n].hourly.wind_speed_10m,p,z)/(z-p)}]:[]).sort((x,y)=>x.v-y.v),x=P[0],y=P.at(-1),S3=y.v<12?['Le choix est large','Le vent reste sous 12\u00a0km/h sur toute la côte.']:[lieu(x.n),`${Math.round(x.v)}\u00a0km/h de vent en moyenne, contre ${Math.round(y.v)} ${L[y.n][1]}.`];
$('ot').textContent='Où aller '+(jourNom(T[d*24]).toLowerCase());
$('ol').innerHTML=[[IC('clair',1),'Le plus de soleil',S1],[th,chaud?'Le plus frais':'Le plus doux',S2],[calme.replace('46 46','40 46'),'La côte la plus abritée',S3]].map(x=>`<li>${x[0]}<div><span>${x[1]}</span><h3>${x[2][0]}</h3><p>${x[2][1]}</p></div></li>`).join('')};
const maj_=()=>{const i=+sl.value,d=Math.floor(i/24),X=heureDe(i);pose(E,X);$('hl').textContent=`${jourNom(T[i])}, ${H(T[i])}`;sl.setAttribute('aria-valuetext',$('hl').textContent);$('ph').textContent=phrase(X.map(x=>x.g),!X[0].j,V);img.style.filter=`brightness(${lum(i).toFixed(2)}) saturate(${(.7+.3*lum(i)).toFixed(2)})`;sl.style.setProperty('--p',pct(i)+'%');lignes(i);
if(d!==j){j=d;ouAller(paris(D.sunset[d])-Date.now()<72e5&&d<nj-1?d+1:d);$('jj').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.d===d))}};
sl.addEventListener('input',()=>{stop();maj_()});
$('jj').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;stop();const d=+b.dataset.d;sl.value=Math.min(fin,Math.max(i0,d*24+14));maj_()});
const pl=$('pl'),stop=()=>{clearInterval(joue);joue=0;pl.classList.remove('on');pl.setAttribute('aria-label','Lancer l’animation')};
pl.addEventListener('click',()=>{if(joue)return stop();if(+sl.value>=fin)sl.value=i0;pl.classList.add('on');pl.setAttribute('aria-label','Mettre en pause');joue=setInterval(()=>{if(+sl.value>=fin)return stop();sl.value=+sl.value+1;maj_()},420)});
maj_();
get('https://marine-api.open-meteo.com/v1/marine?latitude=41.79,42.70&longitude=8.37,9.71&daily=wave_height_max,wave_direction_dominant&current=sea_surface_temperature&timezone=Europe%2FParis&forecast_days=4','mer').then(s=>{S=s;lignes(+sl.value)}).catch(()=>{});

// ===== le vent en filets
const LA=[],LO=[],nA=7,nO=5,la0=41.2,lo0=8.25,pA=.33,pO=.4;for(let a=0;a<nA;a++)for(let b=0;b<nO;b++){LA.push((la0+a*pA).toFixed(2));LO.push((lo0+b*pO).toFixed(2))}
try{const g=await get(`https://api.open-meteo.com/v1/forecast?latitude=${LA}&longitude=${LO}&hourly=wind_speed_10m,wind_direction_10m&forecast_days=4${MF}`,'vent');U=g.map(p=>p.hourly.wind_speed_10m.map((v,i)=>{const r=p.hourly.wind_direction_10m[i]*Math.PI/180;return[-(v||0)*Math.sin(r),(v||0)*Math.cos(r)]}))}catch(_){return}
const cv=$('vt'),c=cv.getContext('2d'),doux=matchMedia('(prefers-reduced-motion:reduce)').matches;let w=0,ht=0,P=[],vu=true,av=0;
// position ecran (en % de la carte) vers latitude et longitude
const geo=(x,y)=>{const u=(x/w*100-11)/.704,v=y/ht*100/.9995;return[__LA0__+v*__LA1__,__LO0__+u*__LO1__]},
champ=(x,y)=>{const[a,n]=geo(x,y),i=+sl.value;let fa=Math.min(nA-1.001,Math.max(0,(a-la0)/pA)),fo=Math.min(nO-1.001,Math.max(0,(n-lo0)/pO));const A=fa|0,O=fo|0;fa-=A;fo-=O;const g=(p,k)=>U[p*nO+k][i]||[0,0],p=g(A,O),q_=g(A,O+1),r=g(A+1,O),s=g(A+1,O+1),m=k=>(p[k]*(1-fo)+q_[k]*fo)*(1-fa)+(r[k]*(1-fo)+s[k]*fo)*fa;return[m(0),m(1)]},
naitre=p=>{p.x=Math.random()*w;p.y=Math.random()*ht;p.v=1.5+Math.random()*3;p.t=[];p.d=Math.random()*.1;return p},
taille=()=>{const r=Math.min(2,devicePixelRatio||1);w=mm.clientWidth;ht=mm.clientHeight;cv.width=w*r;cv.height=ht*r;c.setTransform(r,0,0,r,0,0);P=Array.from({length:Math.min(420,Math.round(w*ht/900))},()=>naitre({}))},
pas=dt=>{for(const p of P){const[a,b]=champ(p.x,p.y),k=w/400*1.9;p.v-=dt;p.d+=dt;if(p.v>0){p.x+=a*k*dt;p.y+=b*k*dt}if(p.d>.1){p.d=0;if(p.v>0)p.t.push([p.x,p.y]);if(p.t.length>9||p.v<=0)p.t.shift()}if(p.v<=0&&!p.t.length||p.x<-20||p.x>w+20||p.y<-20||p.y>ht+20)naitre(p)}},
peindre=()=>{c.clearRect(0,0,w,ht);c.lineCap=c.lineJoin='round';for(const[de,a,al,lw]of[[0,.45,.2,1.2],[.4,1,.62,1.6]]){c.beginPath();for(const p of P){const t=p.t,n=t.length;if(n<2)continue;const i=Math.floor(de*(n-1)),z=Math.ceil(a*(n-1));c.moveTo(t[i][0],t[i][1]);for(let k=i+1;k<=z;k++)c.lineTo(t[k][0],t[k][1]);if(a===1&&p.v>0)c.lineTo(p.x,p.y)}c.strokeStyle=`rgba(255,255,255,${al})`;c.lineWidth=lw;c.stroke()}};
taille();addEventListener('resize',()=>{if(Math.abs(mm.clientWidth-w)>2)taille()});
new IntersectionObserver(e=>{vu=e[0].isIntersecting}).observe(mm);
if(doux){const fixe=()=>{P.forEach(p=>{naitre(p);p.v=9});for(let i=0;i<12;i++)pas(.1);peindre()};fixe();sl.addEventListener('input',fixe)}
else{for(let i=0;i<30;i++)pas(.05);const tour=t=>{const dt=Math.min(.05,(t-av)/1000);av=t;if(vu&&!document.hidden){pas(dt);peindre()}requestAnimationFrame(tour)};requestAnimationFrame(tour)}
})();

// ===== une commune, heure par heure
if(document.body.dataset.c)(async()=>{
const[nom,la,lo]=JSON.parse(document.body.dataset.c),px=innerWidth<960?31:36;let r;
lireVigi().then(bandeauV);
try{r=await get(`https://api.open-meteo.com/v1/forecast?latitude=${la}&longitude=${lo}&hourly=temperature_2m,apparent_temperature,precipitation,snowfall,weather_code,wind_speed_10m,wind_direction_10m,wind_gusts_10m,is_day,sunshine_duration&minutely_15=precipitation&daily=sunrise,sunset&forecast_days=4${MF}`,'communes/'+location.pathname.split('/')[2])}catch(_){$('np').textContent='La météo est indisponible pour le moment.';$('fr').hidden=$('jh').parentNode.hidden=$('ms').hidden=true;return}
const M=await MES,mes=recaler(r,M,la,lo),pres=!mes&&r.elevation<=130?M.filter(m=>loin(m,la,lo)<=20).sort((a,b)=>loin(a,la,lo)-loin(b,la,lo))[0]:null;
const w=r.hourly,T=w.time,t=w.temperature_2m,fin=Math.min(95,t.findLastIndex(x=>x!=null)),i0=Math.max(0,T.findLastIndex(x=>paris(x)<=Date.now()+18e5)),mn=n=>Math.round(n*10)/10,tx=n=>String(mn(n)).replace('.',',');
const NOM={clair:['Ciel dégagé','Plein soleil'],voile:['Quelques nuages','Du soleil et quelques nuages'],nuage:['Ciel couvert','Ciel couvert'],brume:['Brouillard','Brouillard'],pluie:['Pluie','Pluie'],neige:['Neige','Neige'],orage:['Orage','Orage']};
// maintenant
{const g=ciel(w,i0),j=w.is_day[i0];$('ni').innerHTML=IC(g,j);if(mes)t[i0]=mes.c;$('nt').textContent=deg(t[i0]);const s=[NOM[g][j]+'.'],a=w.apparent_temperature[i0];if(Math.abs(a-t[i0])>=2)s.push(`Ressenti ${deg(a)}.`);
const q15=r.minutely_15,k=q15.time.findLastIndex(x=>paris(x)<=Date.now()),p=q15.precipitation.slice(k+1,k+9),d=p.findIndex(x=>x>=.1);if(p[0]>=.1){const f=p.findIndex(x=>!(x>=.1));if(f>0)s.push(`La pluie devrait s’arrêter dans ${f*15>=60?'1 heure environ':f*15+' minutes'}.`)}else if(d>0)s.push(`Pluie possible d’ici ${d*15>=60?(d*15>=105?'2 heures':'1 heure'):d*15+' minutes'}.`);$('np').textContent=s.join(' ');const q=document.createElement('small');q.textContent=mes?`Mesuré à ${heure(new Date(mes.t))} à l’aéroport ${mes.de}.`:`Prévision pour ${H(T[i0])}.${pres?` L’aéroport ${pres.de} mesure ${deg(pres.c)}.`:''}`;$('np').append(q)}
// la frise
const n=fin-i0+1,larg=n*px,bas=Math.min(...t.slice(i0,fin+1)),haut=Math.max(...t.slice(i0,fin+1)),et_=Math.max(6,haut-bas),Y=v=>196-(v-bas)/et_*76,X=i=>(i-i0+.5)*px,pl=w.precipitation.slice(i0,fin+1).some(v=>v>=.1),nb2=i=>(T[i].slice(11,13)%2)===0;
let g='';for(let i=i0;i<=fin;i++)if(!w.is_day[i]){let k=i;while(k<=fin&&!w.is_day[k])k++;g+=`<rect x="${(i-i0)*px}" y="0" width="${(k-i)*px}" height="336" fill="#06292E" opacity=".55"/>`;i=k}
const pts=[];for(let i=i0;i<=fin;i++)pts.push([X(i),Y(t[i])]);let d=`M${pts[0]}`;for(let i=0;i<pts.length-1;i++){const a=pts[Math.max(0,i-1)],b=pts[i],c=pts[i+1],e=pts[Math.min(pts.length-1,i+2)];d+=`C${b[0]+(c[0]-a[0])/6},${b[1]+(c[1]-a[1])/6} ${c[0]-(e[0]-b[0])/6},${c[1]-(e[1]-b[1])/6} ${c[0]},${c[1]}`}
g+=`<path d="${d}L${pts.at(-1)[0]},262L${pts[0][0]},262Z" fill="#FF6B5A" opacity=".13"/>`;
for(let i=i0;i<=fin;i++){const p=w.precipitation[i];if(p>=.1){const b=Math.min(52,6+p*11);g+=`<rect x="${X(i)-px/2+3}" y="${262-b}" width="${px-6}" height="${b}" rx="4" fill="#7FD0F0"/>`}}
g+=`<path d="${d}" fill="none" stroke="#FF6B5A" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>`;
for(let i=i0;i<=fin;i++){if(i!==i0&&(!nb2(i)||i===i0+1))continue;const x=i===i0?Math.max(X(i),20):X(i),dg=w.wind_direction_10m[i];
g+=`<svg x="${x-17}" y="52" width="34" height="34" viewBox="0 0 36 36">${dessin(ciel(w,i),w.is_day[i])}</svg><text x="${x+3}" y="${Y(t[i])-14}" class="ft">${deg(t[i])}</text><text x="${x}" y="284" class="fh">${H(T[i])}</text><g transform="translate(${x} 303) rotate(${Math.round(dg+90)})"><path d="M-7 0h9" stroke="#CDE7EA" stroke-width="2.4" stroke-linecap="round"/><path d="M1-4.500 8 0 1 4.500Z" fill="#CDE7EA"/></g><text x="${x}" y="327" class="fw">${Math.round(w.wind_speed_10m[i])}</text>`}
const J=[];for(let k=0;k*24<=fin;k++){const a=Math.max(i0,k*24),b=Math.min(fin+1,k*24+24);if(b>a)J.push([k,a,b])}
$('fr').innerHTML=`<div style="width:${larg}px"><svg width="${larg}" height="338" viewBox="0 0 ${larg} 338" role="img" aria-label="Températures, ciel, pluie et vent heure par heure à ${h(nom)}">${g}</svg>${J.map(([k,a,b])=>`<div class="fj" id="fj${k}" style="left:${(a-i0)*px}px;width:${(b-a)*px}px"><span>${(b-a)*px<104?'':jourNom(T[a])}</span></div>`).join('')}</div>`;
$('fl').textContent=`La courbe donne la température${pl?', les barres bleues la pluie':''} et les flèches le vent en km/h.${mes?' Elle part de la température mesurée, puis rejoint peu à peu la prévision.':''}`;
// glisser a la souris
{const f=$('fr');let x=null,s=0;f.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'){x=e.clientX;s=f.scrollLeft}});addEventListener('pointermove',e=>{if(x!==null)f.scrollLeft=s-e.clientX+x});addEventListener('pointerup',()=>x=null)}
// les jours
const etat=(a,b)=>{if(b-a<2)return null;const c=w.weather_code.slice(a,b),p=somme(w.precipitation,a,b),z=somme(w.snowfall,a,b),G=[];for(let i=a;i<b;i++)G.push(ciel(w,i));const nu=!w.is_day[a+((b-a)>>1)];if(G.includes('orage'))return['orage','des orages'];if(z>=.3)return['neige','de la neige'];if(p>=1)return['pluie','de la pluie'];if(p>=.2)return['pluie','quelques gouttes'];const k=G.filter(x=>x==='clair').length,v=G.filter(x=>x==='voile').length,f=G.filter(x=>x==='brume').length,m=G.length;return f>m/2?['brume','du brouillard']:k+v<m*.45?['nuage','des nuages']:k>=m*.6?['clair',nu?'un ciel dégagé':'du soleil']:['voile',nu?'quelques nuages':'du soleil et des nuages']};
$('jh').innerHTML=J.map(([k,a,b])=>{const B=k*24,M=[['le matin',7,12],['l’après-midi',12,18],['le soir',18,24]].map(([l,x,y])=>[l,etat(Math.max(a,B+x),Math.min(b,B+y))]).filter(x=>x[1]),jr=M.filter(x=>x[0]!=='le soir');if(!M.length)return'';
const Q=[];M.filter(x=>x[0]!=='le soir'||M.length<3||/pluie|neige|orage/.test(x[1][0])).forEach(x=>{const z=Q.at(-1);z&&z[0]===x[1][1]?z[1].push(x[0]):Q.push([x[1][1],[x[0]]])});const s=Q.map(([e,l])=>`${e} ${l.includes('le matin')&&l.length>1?'toute la journée':et(l)}`).join(', puis ');
const tj=t.slice(B,Math.min(B+24,fin+1)),mi=Math.min(...tj),ma=Math.max(...tj),rf=Math.max(...w.wind_gusts_10m.slice(a,b)),pp=somme(w.precipitation,a,b),ex=[];if(rf>=60)ex.push(`Rafales à ${Math.round(rf)}\u00a0km/h.`);if(pp>=1)ex.push(`${tx(pp)}\u00a0mm de pluie au total.`);
const ord=['orage','neige','pluie','brume','nuage','voile','clair'],ic=(jr.length?jr:M).map(x=>x[1][0]).sort((x,y)=>ord.indexOf(x)-ord.indexOf(y))[0];
return`<li><button type="button" data-k="${k}">${IC(ic,jr.length?1:0)}<div><h3>${jourNom(T[B])}</h3><p>${maj(s)}.${ex.length?' '+ex.join(' '):''}</p></div><b>${deg(ma)}<small>${deg(mi)}</small></b></button></li>`}).join('');
$('jh').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const f=$('fr'),c=$('fj'+b.dataset.k);f.scrollTo({left:c.offsetLeft-20,behavior:'smooth'});f.scrollIntoView({block:'center',behavior:'smooth'})});
// vent, soleil, altitude
{const v=w.wind_speed_10m[i0],a=w.wind_direction_10m[i0],rf=w.wind_gusts_10m[i0],k=Math.floor(i0/24),so_=r.daily.sunset,le=r.daily.sunrise,c=paris(so_[k]),l=paris(le[k]),c2=paris(so_[k+1]||so_[k]),l2=paris(le[k+1]||le[k]),n=Date.now();
$('ms').innerHTML=`<div>${v<10?calme:fl(a)}<div><h3>${v<10?'Vent faible':RO[oc(a)]}</h3><p>${v<10?`${Math.round(v)}\u00a0km/h en ce moment.`:`Vent ${PR[oc(a)]}, ${Math.round(v)}\u00a0km/h en ce moment.`}${rf>=40?` Rafales à ${Math.round(rf)}\u00a0km/h.`:''}</p></div></div><div>${IC('clair',1)}<div><h3>${n<l?`Le soleil se lève à ${heure(l)}`:n<c?`Le soleil se couche à ${heure(c)}`:`Le soleil se lève demain à ${heure(l2)}`}</h3><p>${n<l?`Il se couche à ${heure(c)}.`:n<c?`Il se lève demain à ${heure(l2)}.`:`Il se couche demain à ${heure(c2)}.`}</p></div></div>`;
if(r.elevation!=null)$('al2').textContent=`Prévision calculée à ${Math.round(r.elevation)}\u00a0m d’altitude, à l’endroit du village. `}
})();
