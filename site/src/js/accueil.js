// ---- accueil
$('i1').innerHTML=IC('voile',1);$('i3').innerHTML=mo_('#CDE7EA');
{const VL=__V__;
(async()=>{try{const W=await get(`https://api.open-meteo.com/v1/forecast?latitude=${VL.map(v=>v[2])}&longitude=${VL.map(v=>v[3])}&hourly=temperature_2m,weather_code,is_day,sunshine_duration&forecast_days=2${MF}`,'accueil'),M=await MES,rc=(direct(M),W.flatMap((w,k)=>recaler(w,M,VL[k][2],VL[k][3])?[VL[k][1]]:[])),i=Math.max(0,W[0].hourly.time.findLastIndex(t=>paris(t)<=Date.now()+18e5)),X=W.map(w=>({t:w.hourly.temperature_2m[i],g:ciel(w.hourly,i),j:w.hourly.is_day[i]}));
if(X.some(x=>x.t==null))throw 0;const g=X.map(x=>x.g),nb=k=>g.filter(x=>x===k).length,G=['orage','neige'].find(k=>g.includes(k))||[...new Set(g)].sort((a,b)=>nb(b)-nb(a))[0],o=X.map((x,k)=>k).sort((a,b)=>X[a].t-X[b].t),A=o[0],Z=o.at(-1),d=k=>`${Math.round(X[k].t)}° ${VL[k][1]}`;$('i1').innerHTML=IC(G,X[0].j);$('pm').textContent=phrase(g,!X[0].j,VL).replace(/\.$/,'');$('tm').textContent=(Math.round(X[A].t)===Math.round(X[Z].t)?`${Math.round(X[A].t)}° partout`:`${d(A)}, ${d(Z)}`)+'.';$('vd').textContent=`Prévisions de Météo-France pour ${heure(paris(W[0].hourly.time[i]))}, par Open-Meteo${rc.length?', recalées sur les mesures '+et(rc):''}. Vigilance transmise par MeteoAlarm.`}catch(_){$('pm').textContent='La météo de ta commune'}})()}
// vigilance : une seule phrase, le détail est sur la page météo
(async()=>{const v=await lireVigi();$('i2').innerHTML=dessinV(v||{hauteCorse:'gris',corseDuSud:'gris'},'ve');
if(!v){$('vx').textContent='Elle est indisponible pour le moment.';return}
const P=v.texte.match(/[^.]+\.?/g).map(s=>s.trim()).filter(Boolean),vert=/^vert/i.test(v.titre),av=/avalanches$/.test(v.titre)&&!/ et /.test(v.titre)&&P.find(s=>s.startsWith('Risque d’avalanche'));
$('vt_').textContent=vert?'Aucune vigilance en cours':'Vigilance '+v.titre[0].toLowerCase()+v.titre.slice(1);$('vx').textContent=vert?P[1]||'Toute la Corse est en vert.':av?av.replace('Risque d’avalanche','Risque'):P[0];
// orange ou rouge : bandeau tout en haut de la page
if(/^(orange|rouge)$/.test(v.couleur)&&!$('al').innerHTML)$('al').innerHTML=`<a href="/meteo/#vi" class="al" role="alert" style="display:block;text-decoration:none"><div class="w"><b>Vigilance ${h(v.titre[0].toLowerCase()+v.titre.slice(1))}</b><p>${h(P[0])}</p></div></a>`})();
(async()=>{const T=frais?rr.lignes.filter(l=>l.etat!=='ouvert').slice(0,2).map(l=>{const t=l.detail||ET[l.etat][0];return`${l.nom}, ${t[0].toLowerCase()+t.slice(1)}.`}):[];
try{const c=await lireCols();$('i3').innerHTML=DC[c.pire];T.push(c.texte)}catch(_){T.length||T.push(INDISPO)}$('rt').textContent=T.join(' ')})();
// brèves : le titre d'abord, le texte s'ouvre quand on appuie. Elles restent 2 jours, ou jusqu'à leur heure de fin
fetch('/breves.json',{cache:'no-cache'}).then(r=>r.json()).then(B=>{const j=d=>quand(d,{day:'numeric',month:'short'}),A=j(new Date),H=j(new Date(Date.now()-864e5)),L=B.filter(b=>{const a=Date.now()-paris(b.date);return a>=0&&a<1728e5&&(!b.fin||paris(b.fin)>Date.now())}).sort((a,b)=>a.date<b.date?1:-1).slice(0,4);
$('breves').hidden=!L.length;$('br').innerHTML=L.map(b=>{const d=paris(b.date),k=j(d);return`<li><details><summary><time datetime="${b.date}">${k===A?'Aujourd’hui à '+heure(d):k===H?'Hier à '+heure(d):'Le '+k}, ${h(b.source)}</time><h3>${h(b.titre)}</h3><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 1v14M1 8h14" stroke="#FF6B5A" stroke-width="2.6" stroke-linecap="round"/></svg></summary><p>${h(b.texte)}</p></details></li>`}).join('')}).catch(()=>{});
chercher(__POP__,n=>location.href='/communes/'+slug(n)+'/');

// les 3 prochaines courses officielles
{const a=quand(new Date,{year:'numeric',month:'2-digit',day:'2-digit'}).split('/').reverse().join('-');let n=0;[...$('cp3').children].forEach(l=>{l.hidden=l.dataset.d<a||n>2;if(!l.hidden)n++});if(!n)$('courses').hidden=true}
