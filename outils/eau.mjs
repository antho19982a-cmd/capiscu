// L'eau en Corse : debits des rivieres et niveaux des nappes (Hub'Eau, Eaufrance), restrictions (VigiEau), vigilance crues (Vigicrues).
// node outils/eau.mjs donnees      -> donnees/eau.json a chaque passage, donnees/eau-ref.json (normales de saison) une fois par mois
import{readFileSync,writeFileSync,existsSync}from'node:fs';
const D=process.argv[2]||'donnees',H='https://hubeau.eaufrance.fr/api/',J=864e5,now=Date.now(),jour=t=>new Date(t).toISOString().slice(0,10);
const lire=async(u,n=4)=>{for(let i=1;;i++)try{const r=await fetch(u,{signal:AbortSignal.timeout(60000),headers:{'user-agent':'capiscu.fr'}});if(!r.ok)throw Error('HTTP '+r.status);return await r.json()}catch(e){if(i>=n)throw Error(e.message+' '+u.slice(0,150));await new Promise(o=>setTimeout(o,2000*i))}};
const tout=async u=>{let L=[],n=0;while(u&&n++<8){const r=await lire(u.replace(/^http:/,'https:'));L=L.concat(r.data);u=r.data.length&&L.length<r.count?r.next:null}return L};
const vieux=(f,max)=>{try{const c=JSON.parse(readFileSync(f));return now-c.t<max?c:null}catch(_){return null}};
// 36 periodes de 10 jours : pour chacune, les valeurs relevees les autres annees a 15 jours pres
const rang=t=>{const d=new Date(t),a=Date.UTC(d.getUTCFullYear(),0,1);return(t-a)/J},
quantiles=L=>{const P=[];for(let p=0;p<36;p++){const c=p*10.15+5,V=L.filter(x=>{const e=Math.abs(rang(x[0])-c);return Math.min(e,365-e)<=15}).map(x=>x[1]).sort((a,b)=>a-b),q=f=>V[Math.min(V.length-1,Math.round(f*(V.length-1)))];P.push(V.length<120?null:[.1,.25,.5,.75,.9].map(q))}return P},
ans=L=>new Set(L.map(x=>new Date(x[0]).getUTCFullYear())).size;
// barrage mis en service en 2013 en amont de Zoza : les annees d'avant ne sont pas comparables. Le debit a Tolla est regle par le barrage : pas de normale
const DEPUIS={Y881000101:Date.parse('2013-07-01'),Y841000101:1/0},VR=2;
const err=[];
let R=vieux(D+'/eau-ref.json',30*J);
if(!R||R.vr!==VR){R={t:now,vr:VR,riv:[],nap:[]};
 const S=(await lire(H+'v2/hydrometrie/referentiel/stations?code_departement=2A,2B&en_service=true&size=200')).data;
 for(const s of S)try{const L=await tout(H+`v2/hydrometrie/obs_elab?code_entite=${s.code_site}&grandeur_hydro_elab=QmnJ&size=20000&fields=code_station,date_obs_elab,resultat_obs_elab`),M=new Map;
  for(const x of L)if(x.resultat_obs_elab>=0&&(x.code_station===s.code_station||!M.has(x.date_obs_elab)))M.set(x.date_obs_elab,x.resultat_obs_elab/1000);
  const V=[...M].map(([d,v])=>[Date.parse(d),v]).filter(x=>x[0]>=(DEPUIS[s.code_station]||-1/0));R.riv.push({c:s.code_station,n:s.libelle_station,r:s.libelle_cours_eau,v:s.libelle_commune,la:s.latitude_station,lo:s.longitude_station,ans:V.length?ans(V):0,j:V.length,de:V.length?jour(Math.min(...V.map(x=>x[0]).slice(0,5))):null,max:V.length?V.reduce((a,b)=>b[1]>a[1]?b:a):null,q:V.length>2500?quantiles(V):null})}catch(e){err.push(s.code_station+' '+e.message)}
 const N=(await lire(H+`v1/niveaux_nappes/stations?code_departement=2A,2B&date_recherche=${jour(now-25*J)}&size=100`)).data;
 for(const s of N)try{const L=await tout(H+`v1/niveaux_nappes/chroniques?code_bss=${encodeURIComponent(s.code_bss)}&size=20000&fields=date_mesure,niveau_nappe_eau`),V=L.filter(x=>x.niveau_nappe_eau!=null).map(x=>[Date.parse(x.date_mesure),x.niveau_nappe_eau]);
  R.nap.push({c:s.code_bss,n:s.libelle_pe,v:s.nom_commune,la:s.y,lo:s.x,alt:+s.altitude_station,m:(s.noms_masse_eau_edl||[])[0]||null,ans:V.length?ans(V):0,j:V.length,q:V.length>1800?quantiles(V):null})}catch(e){err.push(s.code_bss+' '+e.message)}
 if(R.riv.length>30&&R.nap.length>15)writeFileSync(D+'/eau-ref.json',JSON.stringify(R));
 console.log('normales :',R.riv.length,'rivieres dont',R.riv.filter(x=>x.q).length,'avec normale,',R.nap.length,'nappes dont',R.nap.filter(x=>x.q).length)}
const O={t:now,d:{riv:{},nap:{}}},per=t=>Math.min(35,Math.floor(rang(t)/10.15)),moy=L=>L.reduce((a,b)=>a+b,0)/L.length,ar=x=>+x.toPrecision(3);
// rivieres : la semaine ecoulee, une valeur par heure
const vus=new Set;
for(const s of R.riv){if(!s.j&&!DEPUIS[s.c]||vus.has(s.c.slice(0,8)))continue;try{
 const V=(await tout(H+`v2/hydrometrie/observations_tr?code_entite=${s.c}&grandeur_hydro=Q&date_debut_obs=${new Date(now-7.2*J).toISOString().slice(0,19)}Z&timestep=60&size=1000&fields=code_station,date_obs,resultat_obs`)).filter(x=>x.resultat_obs!=null).map(x=>[Date.parse(x.date_obs),x.resultat_obs/1000]).sort((a,b)=>a[0]-b[0]);if(!V.length)continue;vus.add(s.c.slice(0,8));
 const z=V.at(-1),a=h=>{const c=z[0]-h*36e5,x=V.reduce((p,v)=>Math.abs(v[0]-c)<Math.abs(p[0]-c)?v:p);return Math.abs(x[0]-c)<54e5?ar(x[1]):null},m=V.filter(v=>v[0]>z[0]-864e5).map(v=>v[1]),q=s.q?s.q[per(z[0])]:null,mj=moy(m),k=[];
 for(let h=168;h>=0;h-=3)k.push(a(h));
 O.d.riv[s.c]={t:z[0],v:ar(z[1]),h6:a(6),h24:a(24),m:ar(mj),e:q&&m.length>=12?q.filter(x=>mj>x).length:null,q,s:k}}catch(e){err.push(s.c+' '+e.message)}}
// nappes
for(const s of R.nap)try{const L=(await lire(H+`v1/niveaux_nappes/chroniques_tr?code_bss=${encodeURIComponent(s.c)}&date_debut_mesure=${jour(now-32*J)}&size=5000&sort=desc&fields=timestamp_mesure,niveau_eau_ngf`)).data.filter(x=>x.niveau_eau_ngf!=null).map(x=>[x.timestamp_mesure,x.niveau_eau_ngf]).sort((a,b)=>a[0]-b[0]);if(!L.length)continue;
 const z=L.at(-1),m=c=>{const V=L.filter(x=>Math.abs(x[0]-c)<432e5).map(x=>x[1]);return V.length?+moy(V).toFixed(2):null},v=m(z[0]-432e5),q=s.q?s.q[per(z[0])]:null,k=[];for(let d=30;d>=0;d--)k.push(m(z[0]-432e5-d*J));
 O.d.nap[s.c]={t:z[0],v,j7:m(z[0]-7.5*J),j30:k[0],e:q?q.filter(x=>v>x).length:null,q,s:k}}catch(e){err.push(s.c+' '+e.message)}
// restrictions d'eau par departement
try{O.d.eau=(await lire('https://api.vigieau.beta.gouv.fr/api/departements')).filter(x=>/^2[AB]$/.test(x.code)).map(x=>({c:x.code,n:x.niveauGraviteMax,ap:x.niveauGraviteAepMax}))}catch(e){err.push('vigieau '+e.message)}
// vigilance crues sur les troncons corses
try{const g=await lire('https://www.vigicrues.gouv.fr/services/1/InfoVigiCru.geojson'),xy=c=>Array.isArray(c[0])?xy(c[0]):c;
 O.d.crues=g.features.filter(f=>{const[x,y]=xy(f.geometry.coordinates);return x>8.3&&x<9.8&&y>41.2&&y<43.2}).map(f=>f.properties)}catch(e){err.push('vigicrues '+e.message)}
const av=vieux(D+'/eau.json',3*J);if(Object.keys(O.d.riv).length<10&&av&&Object.keys(av.d.riv).length){console.log('trop peu de rivieres, copie precedente gardee');console.log(err.join('\n'));process.exit(0)}
for(const k of['eau','crues'])if(!O.d[k]&&av?.d[k]&&now-av.t<J/4)O.d[k]=av.d[k];
O.err=err;writeFileSync(D+'/eau.json',JSON.stringify(O));
console.log('eau :',Object.keys(O.d.riv).length,'rivieres,',Object.keys(O.d.nap).length,'nappes,',err.length,'erreurs');err.slice(0,20).forEach(x=>console.log(x));
