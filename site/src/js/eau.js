// ===== l'eau en Corse : fleuves, nappes, restrictions
(async()=>{
const F=__F__.map(([c,n,a,v,x,y,e,l])=>({c,n,a,v,x:x*3.5,y:y*5.45,e,l:l.map(p=>[p[0]*3.5,p[1]*5.45])})),N=__N__,
ETAT=[['Très bas','#FF7F66'],['Bas','#FFC27D'],['Normal','#F1F5EE'],['Normal','#F1F5EE'],['Haut','#7FD8FF'],['Très haut','#4AA3FF']],GRIS='#8FA9AC',
LE=f=>f.a+(f.a==='l’'?'':' ')+f.n,vir=(x,n)=>x.toFixed(n).replace('.',',').replace(/,0$/,''),
// debit en m3 par seconde, en litres sous 1 m3
deb=q=>q<.0995?[Math.round(q*1000),'litres par seconde']:q<.9995?[Math.round(q*100)*10,'litres par seconde']:[q<9.95?vir(q,1):nb(Math.round(q)),'m³ par seconde'],db=q=>deb(q).join('\u00a0').replace(' par','\u00a0par'),
jr=t=>{const o={year:'numeric',month:'2-digit',day:'2-digit'},j=quand(new Date(t),o),n=Date.now();return j===quand(new Date(n),o)?'aujourd’hui':j===quand(new Date(n-864e5),o)?'hier':n-t<5184e5?quand(new Date(t),{weekday:'long'}):'le '+quand(new Date(t),{day:'numeric',month:'long'})},
hr=t=>quand(new Date(t),{hour:'numeric',hourCycle:'h23'}).replace(/\D/g,'').replace(/^0(?=\d)/,'')+'\u00a0h',
rate=()=>{$('ph').textContent='Les mesures sont indisponibles pour le moment.';$('ez').hidden=$('eb').hidden=true};
let O;try{O=await copie('eau',216e5)}catch(_){return rate()}
Object.values(O.riv).forEach(s=>s.t0=s.t);
// la derniere mesure de chaque fleuve, lue directement par le telephone. Sans reponse, la copie suffit
try{const a=new AbortController,z=setTimeout(()=>a.abort(),4000),r=await fetch('https://hubeau.eaufrance.fr/api/v2/hydrometrie/observations_tr?code_entite='+F.map(f=>f.c)+'&grandeur_hydro=Q&size=500&sort=desc&fields=code_station,date_obs,resultat_obs',{signal:a.signal}).then(r=>r.json());clearTimeout(z);
for(const x of r.data){const s=O.riv[x.code_station],t=Date.parse(x.date_obs);if(s&&t>s.t&&x.resultat_obs>=0){s.t=t;s.v=x.resultat_obs/1000}}}catch(_){}
F.forEach(f=>{const s=O.riv[f.c];f.s=s;f.muet=!s||Date.now()-s.t>864e5;f.k=f.muet||s.e==null?null:s.e;f.co=f.k==null?GRIS:ETAT[f.k][1]});
if(F.every(f=>f.muet))return rate();
// une phrase pour tout dire
{const K=F.filter(f=>f.k!=null),hi=K.filter(f=>f.k>3),lo=K.filter(f=>f.k<2),m=(L,s)=>L.length<5?maj(et(L.map(LE)))+(L.length>1?` sont ${s}`:` est ${s}`):`${L.length} sont ${s}`;
$('ph').textContent=hi.length>=lo.length&&hi.length?(hi.length>4?`${hi.length} cours d’eau sur ${K.length} sont plus hauts que la normale de saison.`:m(hi,'plus haut'+(hi.length>1?'s':''))+' que la normale de saison.')+(lo.length?` ${m(lo,'plus bas')}.`:''):lo.length?(lo.length>4?`${lo.length} cours d’eau sur ${K.length} sont plus bas que la normale de saison.`:m(lo,'plus bas')+' que la normale de saison.')+(hi.length?` ${m(hi,'plus haut'+(hi.length>1?'s':''))}.`:''):'Les cours d’eau sont à leur niveau normal pour la saison.'}
{const T=[],C=(O.crues||[]).map(c=>[c.LbEntCru.replace('Golo','Golu').replace('Tavignano','Tavignanu'),c.NivInfViCr]),mx=Math.max(0,...C.map(c=>c[1]));
if(mx>1)T.push(`<b style="color:${[,,'#FFD447','#FF9A3D','#FF5C5F'][mx]}">Vigilance crues ${[,,'jaune','orange','rouge'][mx]}</b> sur ${et(C.filter(c=>c[1]===mx).map(c=>(/^Gravona/.test(c[0])?'la ':'le ')+c[0]))}.`);else if(mx)T.push('Aucune vigilance crues sur le Golu, le Tavignanu et la Gravona.');
const Z={vigilance:'en vigilance sécheresse',alerte:'en alerte sécheresse',alerte_renforcee:'en alerte renforcée sécheresse',crise:'en crise sécheresse'},D=(O.eau||[]).filter(x=>Z[x.n]);
if(D.length)T.push(D.map(x=>`${x.c==='2A'?'La Corse-du-Sud':'La Haute-Corse'} est au moins en partie ${Z[x.n]}.`).join(' '));else if(O.eau&&O.eau.length>1)T.push('Aucune restriction d’eau signalée dans l’île.');
$('ea').innerHTML=T.join(' ');$('ea').hidden=!T.length}
// la carte : la couleur dit l'etat, l'epaisseur dit la quantite d'eau
const S=$('es'),ch=l=>'M'+l.map(p=>p.map(v=>v.toFixed(1))).join('L');
S.innerHTML=[...F].sort((a,b)=>(a.muet?0:a.s.v)-(b.muet?0:b.s.v)).map(f=>{const w=f.muet?1.6:1.8+2.1*Math.log10(1+f.s.v),d=ch(f.l),z=f.l.at(-1),e=f.e||null,t=e?[z[0]+e[0],z[1]+e[1],e[2]]:[f.x,f.y-9,'middle'];
return`<g data-c="${f.c}" role="button" tabindex="0" aria-label="${maj(LE(f))}"><path class="fv" d="${d}" stroke="transparent" stroke-width="17"/><path class="fv z" d="${d}" stroke="#06262B" stroke-width="${(w+2.4).toFixed(1)}"/><path class="fv" d="${d}" stroke="${f.co}" stroke-width="${w.toFixed(1)}"/>${f.muet?'':`<path class="fv cx" d="${d}" style="stroke:${f.k===2||f.k===3?'#5FA9B8':'#fff'};animation-duration:${(3.4-Math.min(2.2,.8*Math.log10(1+f.s.v*4))).toFixed(1)}s"/>`}<text x="${t[0].toFixed(1)}" y="${t[1].toFixed(1)}" text-anchor="${t[2]}"${e?'':' data-i style="display:none"'}>${f.n}</text></g>`}).join('');
// la liste, par etat
$('eg').innerHTML=[[[5],'Très haut'],[[4],'Haut'],[[2,3],'Normal pour la saison'],[[1],'Bas'],[[0],'Très bas'],[[null],'Sans comparaison possible']].map(([k,t])=>{const L=F.filter(f=>k.includes(f.k)).sort((a,b)=>a.n.localeCompare(b.n));return L.length?`<div style="--c:${L[0].co}"><i></i><h3>${t}</h3><p>${L.map(f=>`<button type="button" data-c="${f.c}">${f.n}</button>`).join('')}</p></div>`:''}).join('');
const courbe=(f,q)=>{const s=f.s.s,n=s.length,W=340,H=112,V=s.filter(v=>v!=null),mx=Math.max(...V,q?q[3]*1.15:0)*1.08||1,X=i=>i/(n-1)*W,Y=v=>H-v/mx*(H-16),P=[];let d='',a='';
s.forEach((v,i)=>{if(v==null)return;const n_=P.at(-1);d+=(n_&&i-n_[0]<5?'L':'M')+X(i).toFixed(1)+','+Y(v).toFixed(1);P.push([i,v])});
// surface sous la courbe, morceau par morceau
d.split('M').filter(Boolean).forEach(m=>{const p=m.split('L');if(p.length>1)a+=`M${p[0].split(',')[0]},${H}L${p.join('L')}L${p.at(-1).split(',')[0]},${H}Z`});
let j='';for(let k=0;k<7;k++){const t=f.s.t0-(6.5-k)*864e5;j+=`<text x="${(k+.5)/7*W}" y="${H+20}" text-anchor="middle">${quand(new Date(t),{weekday:'short'}).replace('.','')}</text>`}
return`<svg viewBox="0 0 ${W} ${H+24}" role="img" aria-label="Débit sur 7 jours">${q?`<rect x="0" y="${Y(q[3])}" width="${W}" height="${Math.max(2,Y(q[1])-Y(q[3]))}" fill="#F1F5EE" opacity=".2"/>`:''}<path d="${a}" fill="${f.co}" opacity=".2"/><path d="${d}" fill="none" stroke="${f.co}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M0 ${H}H${W}" stroke="#A3D3DA" stroke-opacity=".5"/>${j}</svg>`},
fiche=f=>{const s=f.s;document.querySelectorAll('#eg [data-c]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===f.c));S.querySelectorAll('g').forEach(g=>{const o=g.dataset.c===f.c;g.classList.toggle('on',o);const t=g.querySelector('[data-i]');if(t)t.style.display=o?'':'none';if(o)S.append(g)});
const tete=`<h2>${maj(LE(f))}</h2>`;if(f.muet){$('ef').innerHTML=tete+`<p class="eo">Capteur de ${h(f.v)}</p><p class="ep">Le capteur n’envoie plus de mesure${s?' depuis '+jr(s.t).replace(/^le /,'le '):''}.</p>`;return}
const[a,b]=deb(s.v),q=s.q,V=s.s,P=[],sec=2500/s.v,i=V.reduce((p,v,k)=>v!=null&&(p<0||v>V[p])?k:p,-1),pic=V[i],tp=s.t0-(V.length-1-i)*108e5,d=new Date(),j=+quand(d,{day:'numeric'}),mo=(j<11?'début ':j<21?'mi-':'fin ')+quand(d,{month:'long'});
if(s.h24>0){const r=s.v/s.h24;P.push(r>1.15?`Il monte. Hier à la même heure, il était à ${db(s.h24)}.`:r<.87?`Il baisse. Hier à la même heure, il était à ${db(s.h24)}.`:'Il n’a presque pas bougé depuis hier.')}
if(pic>s.v*2&&(!q||pic>q[4])&&V.length-1-i>3)P.push(`Il est monté à ${db(pic)} ${jr(tp)} vers ${hr(tp)}.`);
if(q)P.push(`${maj(mo)}, il coule le plus souvent entre ${deb(q[1])[1]===deb(q[3])[1]?deb(q[1])[0]:db(q[1])} et ${db(q[3])}.`);else P.push(f.n==='Prunelli'?'À cet endroit, le barrage de Tolla règle son débit. Impossible de le comparer à la normale.':'Le capteur est trop récent pour comparer avec les autres années.');
P.push(`À ce rythme, il remplit une piscine olympique en ${sec<55?Math.max(1,Math.round(sec/5)*5||Math.round(sec))+' secondes':sec<5400?(Math.round(sec/60)<2?'1 minute':Math.round(sec/60)+' minutes'):Math.round(sec/3600)+' heures'}.`);
const fem=f.a==='la';$('ef').innerHTML=tete+`<p class="eo">Mesuré à ${heure(new Date(s.t))}${jr(s.t)==='aujourd’hui'?'':' '+jr(s.t)}, ${h(f.v)}</p><p class="eq"><b>${a}</b> ${b}</p>${f.k==null?'':`<span class="et_" style="color:${f.co}">${ETAT[f.k][0]==='Normal'?'Normal pour la saison':ETAT[f.k][0]+' pour la saison'}</span>`}<p class="ep">${P.map(x=>fem?x.replace(/^Il /,'Elle ').replace(/([ ,])il /g,'$1elle ').replace('Elle est monté ','Elle est montée '):x).join(' ')}</p>${courbe(f,q)}<p class="s">Débit sur 7 jours.${q?' La bande claire montre le niveau normal pour la saison.':''}</p>`};
const choisir=e=>{const b=e.target.closest('[data-c]');if(!b)return;fiche(F.find(f=>f.c===b.dataset.c));if(e.currentTarget===$('eg')&&innerWidth<960)$('ef').scrollIntoView({behavior:'smooth',block:'center'})};
S.addEventListener('click',choisir);$('eg').addEventListener('click',choisir);S.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();choisir(e)}});
fiche(F.find(f=>f.n==='Golu'&&!f.muet)||F.find(f=>!f.muet));
// les nappes
const NOM=['Très basse','Basse','Normale','Normale','Haute','Très haute'],NV=[1,2,3,3,4,5],G=N.map(([r,L])=>[r,L.map(([c,n])=>({n,s:O.nap[c]})).filter(x=>x.s&&x.s.e!=null&&Date.now()-x.s.t<1728e6)]).filter(g=>g[1].length);
if(G.length){const med=L=>{const a=L.map(x=>NV[x.s.e]).sort((a,b)=>a-b);return a[(a.length-1)>>1]},fa=G.filter(g=>g[1].filter(x=>x.s.e<2).length>g[1].length/2).map(g=>g[0]),ha=G.filter(g=>g[1].filter(x=>x.s.e>3).length>g[1].length/2).map(g=>g[0]),DS={'Cap Corse et Nebbiu':['le Cap Corse','le Nebbiu'],'Bastia et Casinca':['la région de Bastia'],'Balagne':['la Balagne'],'Plaine orientale':['la plaine orientale'],'Côte ouest':['l’ouest de l’île'],'Valincu et Taravu':['le Valincu','le Taravu'],'Extrême Sud':['l’Extrême Sud']},ou=L=>'dans '+et(L.flatMap(x=>DS[x]));
$('np').textContent=(fa.length?`L’eau sous terre est basse ${ou(fa)}.`:'')+(ha.length?` Elle est haute ${ou(ha)}.`:'')||'L’eau sous terre est proche de son niveau normal dans l’île.';if(!fa.length&&ha.length)$('np').textContent=`L’eau sous terre est haute ${ou(ha)}.`;
$('nl').innerHTML=G.map(([r,L])=>`<div><h3>${r}</h3><ul>${L.map(x=>`<li style="--c:${ETAT[x.s.e][1]}"><b>${x.n}</b><span class="jg" aria-hidden="true">${[1,2,3,4,5].map(k=>`<i${k<=NV[x.s.e]?' class="o"':''}></i>`).join('')}</span><span>${NOM[x.s.e]}</span></li>`).join('')}</ul></div>`).join('');$('e2').hidden=false}
})();
