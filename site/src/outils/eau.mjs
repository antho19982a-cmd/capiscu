// L'eau en Corse : debits des rivieres et niveaux des nappes (Hub'Eau, Eaufrance), restrictions (VigiEau), vigilance crues (Vigicrues).
// node outils/eau.mjs donnees      -> donnees/eau.json a chaque passage, donnees/eau-ref.json (normales de saison) une fois par mois
import{readFileSync,writeFileSync,existsSync}from'node:fs';import{gunzipSync}from'node:zlib';
const D=process.argv[2]||'donnees',H='https://hubeau.eaufrance.fr/api/',J=864e5,now=Date.now(),jour=t=>new Date(t).toISOString().slice(0,10);
const lire=async(u,n=4)=>{for(let i=1;;i++)try{const r=await fetch(u,{signal:AbortSignal.timeout(60000),headers:{'user-agent':'capiscu.fr'}});if(!r.ok)throw Error('HTTP '+r.status);return await r.json()}catch(e){if(i>=n)throw Error(e.message+' '+u.slice(0,150));await new Promise(o=>setTimeout(o,2000*i))}};
const tout=async u=>{let L=[],n=0;while(u&&n++<8){const r=await lire(u.replace(/^http:/,'https:'));L=L.concat(r.data);u=r.data.length&&L.length<r.count?r.next:null}return L};
const vieux=(f,max)=>{try{const c=JSON.parse(readFileSync(f));return now-c.t<max?c:null}catch(_){return null}};
// 36 periodes de 10 jours : pour chacune, les valeurs relevees les autres annees a 15 jours pres
const rang=t=>{const d=new Date(t),a=Date.UTC(d.getUTCFullYear(),0,1);return(t-a)/J},
quantiles=L=>{const P=[];for(let p=0;p<36;p++){const c=p*10.15+5,V=L.filter(x=>{const e=Math.abs(rang(x[0])-c);return Math.min(e,365-e)<=15}).map(x=>x[1]).sort((a,b)=>a-b),q=f=>V[Math.min(V.length-1,Math.round(f*(V.length-1)))];P.push(V.length<120?null:[.1,.25,.5,.75,.9].map(q))}return P},
ans=L=>new Set(L.map(x=>new Date(x[0]).getUTCFullYear())).size;
// barrage mis en service en 2013 en amont de Zoza : les annees d'avant ne sont pas comparables. Le debit a Tolla est regle par le barrage : pas de normale
const DEPUIS={Y881000101:Date.parse('2013-07-01'),Y841000101:1/0},VR=3;
const err=[];
let R=vieux(D+'/eau-ref.json',30*J);
if(!R||R.vr!==VR){R={t:now,vr:VR,riv:[],nap:[]};
 const S=(await lire(H+'v2/hydrometrie/referentiel/stations?code_departement=2A,2B&en_service=true&size=200')).data;
 for(const s of S)try{const L=await tout(H+`v2/hydrometrie/obs_elab?code_entite=${s.code_site}&grandeur_hydro_elab=QmnJ&size=20000&fields=code_station,date_obs_elab,resultat_obs_elab`),M=new Map;
  for(const x of L)if(x.resultat_obs_elab>=0&&(x.code_station===s.code_station||!M.has(x.date_obs_elab)))M.set(x.date_obs_elab,x.resultat_obs_elab/1000);
  const V=[...M].map(([d,v])=>[Date.parse(d),v]).filter(x=>x[0]>=(DEPUIS[s.code_station]||-1/0));R.riv.push({c:s.code_station,n:s.libelle_station,r:s.libelle_cours_eau,v:s.libelle_commune,la:s.latitude_station,lo:s.longitude_station,ans:V.length?ans(V):0,j:V.length,de:V.length?jour(Math.min(...V.map(x=>x[0]).slice(0,5))):null,max:V.length?V.reduce((a,b)=>b[1]>a[1]?b:a):null,q:V.length>2500?quantiles(V):null});
  // les plus fortes crues connues : pic de chaque mois, sans les mesures jugees douteuses
  const X=(await tout(H+`v2/hydrometrie/obs_elab?code_entite=${s.code_site}&grandeur_hydro_elab=QIXM&size=20000&fields=code_station,date_obs_elab,resultat_obs_elab,code_qualification,libelle_qualification`)),B=new Map;for(const x of X)if(x.resultat_obs_elab>0&&x.libelle_qualification!=='Douteuse')B.set(x.date_obs_elab.slice(0,7),Math.max(B.get(x.date_obs_elab.slice(0,7))||0,x.resultat_obs_elab/1000));
  const z=R.riv.at(-1);z.pn=B.size;z.pd=[...B.keys()].sort()[0]||null;z.p=[...B].sort((a,b)=>b[1]-a[1]).slice(0,40).map(([m,v])=>[m,+v.toPrecision(4)])}catch(e){err.push(s.code_station+' '+e.message)}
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
 let dq=null;try{const w=(await lire(H+`v2/hydrometrie/obs_elab?code_entite=${s.c}&grandeur_hydro_elab=QIXnJ&date_debut_obs_elab=${jour(now-7*J)}&size=30&fields=date_obs_elab,resultat_obs_elab,libelle_qualification`)).data.filter(x=>x.resultat_obs_elab>0).sort((a,b)=>b.resultat_obs_elab-a.resultat_obs_elab)[0];if(w)dq=[w.date_obs_elab,ar(w.resultat_obs_elab/1000),w.libelle_qualification]}catch(e){}
 O.d.riv[s.c]={px:dq,rec:(s.p||[]).filter(x=>x[0]!==jour(now).slice(0,7)),pd:s.pd,t:z[0],v:ar(z[1]),h6:a(6),h24:a(24),m:ar(mj),e:q&&m.length>=12?q.filter(x=>mj>x).length:null,q,s:k}}catch(e){err.push(s.c+' '+e.message)}}
// nappes
for(const s of R.nap)try{const L=(await lire(H+`v1/niveaux_nappes/chroniques_tr?code_bss=${encodeURIComponent(s.c)}&date_debut_mesure=${jour(now-32*J)}&size=5000&sort=desc&fields=timestamp_mesure,niveau_eau_ngf`)).data.filter(x=>x.niveau_eau_ngf!=null).map(x=>[x.timestamp_mesure,x.niveau_eau_ngf]).sort((a,b)=>a[0]-b[0]);if(!L.length)continue;
 const z=L.at(-1),m=c=>{const V=L.filter(x=>Math.abs(x[0]-c)<432e5).map(x=>x[1]);return V.length?+moy(V).toFixed(2):null},v=m(z[0]-432e5),q=s.q?s.q[per(z[0])]:null,k=[];for(let d=30;d>=0;d--)k.push(m(z[0]-432e5-d*J));
 O.d.nap[s.c]={t:z[0],v,j7:m(z[0]-7.5*J),j30:k[0],e:q?q.filter(x=>v>x).length:null,q,s:k}}catch(e){err.push(s.c+' '+e.message)}
// pluie mesuree par Meteo-France depuis le 1er septembre, comparee a la moyenne 1991-2020 (donnees ouvertes, data.gouv.fr). 4 fois par jour au plus
const avp=vieux(D+'/eau-pluie.json',6*36e5);
if(avp&&avp.d?.length)O.d.pluie=avp.d;else try{
 const res=(await lire('https://www.data.gouv.fr/api/1/datasets/donnees-climatologiques-de-base-quotidiennes/')).resources.filter(x=>/departement_20_.*RR-T-Vent$/.test(x.title)),
 csv=async u=>{const r=await fetch(u,{signal:AbortSignal.timeout(180000)});if(!r.ok)throw Error('HTTP '+r.status);return gunzipSync(Buffer.from(await r.arrayBuffer())).toString('latin1').split('\n')},
 lit=async(u,garde)=>{const P={};let c;for(const l of await csv(u)){const x=l.split(';');if(!c){c=x.map(v=>v.trim());continue}if(x.length<7)continue;const o=k=>x[c.indexOf(k)],d=o('AAAAMMJJ');if(!garde(d)||o('RR')==='')continue;const k=o('NUM_POSTE').trim();(P[k]=P[k]||{n:o('NOM_USUEL').trim(),la:+o('LAT'),lo:+o('LON'),alt:+o('ALTI'),v:{}}).v[d]=+o('RR')}return P},
 an=new Date(now).getUTCMonth()>7?new Date(now).getUTCFullYear():new Date(now).getUTCFullYear()-1,deb=Date.UTC(an,8,1),cl=t=>jour(t).replace(/-/g,'');
 let N=null;try{N=JSON.parse(readFileSync(D+'/eau-pluie-ref.json'));if(N.v!==1||now-N.t>120*J)N=null}catch(_){}
 if(!N){const P=await lit(res.find(x=>/_1950-/.test(x.title)).url,d=>d>='19910901'&&d<'20210901');N={v:1,t:now,s:{}};
  for(const[k,p]of Object.entries(P)){const A=[];for(let y=1991;y<2021;y++){const c=[];let s=0,m=0;for(let j=0;j<366;j++){const v=p.v[cl(Date.UTC(y,8,1)+j*J)];if(v==null)m++;else s+=v;c.push(s)}if(m<=8)A.push(c)}if(A.length>=20)N.s[k]={a:A.length,c:A[0].map((_,j)=>+(A.reduce((s,c)=>s+c[j],0)/A.length).toFixed(1))}}
  writeFileSync(D+'/eau-pluie-ref.json',JSON.stringify(N));console.log('normales de pluie :',Object.keys(N.s).length,'stations')}
 const L=await lit(res.find(x=>!/_1950-|avant/.test(x.title)).url,d=>d>=cl(deb)),S=[];
 for(const[k,p]of Object.entries(L)){const j=Object.keys(p.v).sort().at(-1),n=Math.round((Date.UTC(+j.slice(0,4),+j.slice(4,6)-1,+j.slice(6))-deb)/J)+1,ok=Object.keys(p.v).length;if(ok<n*.97||now-Date.UTC(+j.slice(0,4),+j.slice(4,6)-1,+j.slice(6))>6*J)continue;const mm=Object.values(p.v).reduce((a,b)=>a+b,0),r=N.s[k];S.push({k,n:p.n,la:p.la,lo:p.lo,alt:p.alt,j,mm:Math.round(mm),nm:r?Math.round(r.c[n-1]):null,a:r?r.a:0})}
 O.d.pluie=S;writeFileSync(D+'/eau-pluie.json',JSON.stringify({t:now,d:S}));console.log('pluie :',S.length,'stations dont',S.filter(x=>x.nm).length,'avec normale')}catch(e){err.push('pluie '+e.message);const v=vieux(D+'/eau-pluie.json',5*J);if(v)O.d.pluie=v.d}
// baignades en eau douce : classement officiel, une fois par mois
if(!vieux(D+'/eau-bain.json',30*J))try{const B={};for(const ds of['qualite-des-sites-de-baignade-1','donnees-de-rapportage-de-la-saison-balneaire-1']){const R_=(await lire('https://www.data.gouv.fr/api/1/datasets/'+ds+'/')).resources.filter(x=>/csv/i.test(x.format)&&(ds[0]==='q'||/2026|2025/.test(x.title)));
  for(const x of R_){const T=(await(await fetch(x.url,{signal:AbortSignal.timeout(90000)})).arrayBuffer()),t=new TextDecoder(/\ufffd/.test(new TextDecoder().decode(T))?'latin1':'utf-8').decode(T).split(/\r?\n/);B[x.title]={maj:x.last_modified,tete:t[0],l:t.slice(1).filter(l=>/CORSE/i.test(l)||/(^|[;,"])0?2[AB][;,"0-9]/.test(l)).slice(0,300)};console.log(ds,x.title,t.length,B[x.title].l.length)}}
 writeFileSync(D+'/eau-bain.json',JSON.stringify({t:now,d:B}))}catch(e){err.push('baignade '+e.message)}
// restrictions d'eau par departement
try{O.d.eau=(await lire('https://api.vigieau.beta.gouv.fr/api/departements')).filter(x=>/^2[AB]$/.test(x.code)).map(x=>({c:x.code,n:x.niveauGraviteMax,ap:x.niveauGraviteAepMax}))}catch(e){err.push('vigieau '+e.message)}
// vigilance crues sur les troncons corses
try{const g=await lire('https://www.vigicrues.gouv.fr/services/1/InfoVigiCru.geojson'),xy=c=>Array.isArray(c[0])?xy(c[0]):c;
 O.d.crues=g.features.filter(f=>{const[x,y]=xy(f.geometry.coordinates);return x>8.3&&x<9.8&&y>41.2&&y<43.2}).map(f=>f.properties)}catch(e){err.push('vigicrues '+e.message)}
const av=vieux(D+'/eau.json',3*J);if(Object.keys(O.d.riv).length<10&&av&&Object.keys(av.d.riv).length){console.log('trop peu de rivieres, copie precedente gardee');console.log(err.join('\n'));process.exit(0)}
for(const k of['eau','crues'])if(!O.d[k]&&av?.d[k]&&now-av.t<J/4)O.d[k]=av.d[k];
O.err=err;writeFileSync(D+'/eau.json',JSON.stringify(O));
console.log('eau :',Object.keys(O.d.riv).length,'rivieres,',Object.keys(O.d.nap).length,'nappes,',err.length,'erreurs');err.slice(0,20).forEach(x=>console.log(x));
