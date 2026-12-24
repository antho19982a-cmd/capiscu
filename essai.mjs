import fs from 'node:fs'; import zlib from 'node:zlib';
fs.mkdirSync('res',{recursive:true});
const get=async(u,b)=>{for(let n=0;;n++)try{const r=await fetch(u,{signal:AbortSignal.timeout(90000)});if(!r.ok)throw Error(r.status+' '+(await r.text()).slice(0,200));return b?Buffer.from(await r.arrayBuffer()):await r.json()}catch(e){if(n>1)throw e;await new Promise(r=>setTimeout(r,15000))}};
const ds=await get('https://www.data.gouv.fr/api/1/datasets/donnees-climatologiques-de-base-horaires/');
const L=ds.resources.filter(r=>/H_20_/.test(r.url)).map(r=>r.url);console.log(L);
const u=L.find(x=>/latest/.test(x)&&!/previous/.test(x));console.log(u);
const csv=zlib.gunzipSync(await get(u,1)).toString().split('\n');const H=csv[0].split(';').map(s=>s.trim());
const ix=n=>H.indexOf(n),deb=new Date(Date.now()-90*864e5).toISOString().slice(0,10).replace(/-/g,'')+'00';
const S={};for(const l of csv.slice(1)){const c=l.split(';');if(c.length<9)continue;const d=c[ix('AAAAMMJJHH')].trim(),t=(c[ix('T')]||'').trim();if(d<deb||!t)continue;const id=c[0].trim();(S[id]??={nom:c[1].trim(),la:+c[2],lo:+c[3],al:+c[4],o:{}}).o[d]=+t}
const ids=Object.keys(S);console.log(ids.length,'stations\n'+ids.map(i=>[S[i].nom,S[i].al,S[i].la,S[i].lo,Object.keys(S[i].o).length,Object.keys(S[i].o).sort().at(-1)].join(' ')).join('\n'));
fs.writeFileSync('res/s.json.gz',zlib.gzipSync(JSON.stringify({S,P:{}})));
const M=['meteofrance_seamless','meteofrance_arome_france_hd','meteofrance_arome_france','meteofrance_arpege_europe','ecmwf_ifs025','ecmwf_ifs','icon_seamless','icon_eu','italia_meteo_arpae_icon_2i','gfs_seamless','ukmo_seamless','best_match'];
const P={};for(const m of M){try{const q=`https://previous-runs-api.open-meteo.com/v1/forecast?latitude=${ids.map(i=>S[i].la)}&longitude=${ids.map(i=>S[i].lo)}&elevation=${ids.map(i=>S[i].al)}&hourly=temperature_2m,temperature_2m_previous_day1,temperature_2m_previous_day2${m==='meteofrance_seamless'?',cloud_cover,wind_speed_10m':''}&past_days=90&forecast_days=1&models=${m}`;
let r=[await get(q)].flat();P[m]=Object.fromEntries(r.map((x,k)=>[ids[k],x.hourly]));console.log(m,'ok',Object.keys(r[0].hourly).map(k=>k+' '+r[0].hourly[k].filter(x=>x!=null).length).join(', '))}catch(e){console.log(m,'raté',e.message)}await new Promise(r=>setTimeout(r,15000))}
fs.writeFileSync('res/s.json.gz',zlib.gzipSync(JSON.stringify({S,P})));
