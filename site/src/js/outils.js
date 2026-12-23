// ---- outils communs
const $=i=>document.getElementById(i),nb=n=>n.toLocaleString('fr-FR').replace(/\s/g,' '),h=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),maj=s=>s[0].toUpperCase()+s.slice(1),
quand=(d,o)=>new Intl.DateTimeFormat('fr-FR',{timeZone:'Europe/Paris',...o}).format(d),heure=d=>quand(d,{hour:'2-digit',minute:'2-digit'}).replace(/^0/,'').replace(':','\u00a0h\u00a0').replace(/\u00a000$/,''),
paris=s=>{const u=new Date(s.slice(0,16)+':00Z'),p=quand(u,{hour:'2-digit',hourCycle:'h23'}).replace(/\D/g,'');return new Date(u-((+p-u.getUTCHours()+24)%24)*36e5)},
sa=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z]+/g,' ').trim(),deg=t=>String(Math.round(t)||0).replace('-','−')+'°',et=a=>a.length<2?a[0]:a.slice(0,-1).join(', ')+' et '+a.at(-1);
