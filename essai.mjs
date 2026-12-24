import fs from 'node:fs';import zlib from 'node:zlib';fs.mkdirSync('res',{recursive:true});
const get=async u=>{for(let n=0;;n++)try{const r=await fetch(u,{signal:AbortSignal.timeout(60000)});if(!r.ok)throw Error(r.status+' '+(await r.text()).slice(0,200));return await r.json()}catch(e){if(n>3)throw e;await new Promise(r=>setTimeout(r,25000))}};
const C=JSON.parse(fs.readFileSync('communes.json')),O={};
for(let i=0;i<C.length;i+=92){const P=C.slice(i,i+92);const R=await get(`https://api.open-meteo.com/v1/forecast?latitude=${P.map(p=>p[1])}&longitude=${P.map(p=>p[2])}&hourly=temperature_2m,cloud_cover,wind_speed_10m&forecast_days=3&timezone=Europe%2FParis&models=meteofrance_seamless,italia_meteo_arpae_icon_2i,icon_seamless,ecmwf_ifs`);R.forEach((r,k)=>O[P[k][0]]={e:r.elevation,h:r.hourly});await new Promise(r=>setTimeout(r,20000))}
fs.writeFileSync('res/noel.json.gz',zlib.gzipSync(JSON.stringify(O)));console.log(Object.keys(O).length,Object.keys(O.corte.h));
