import fs from 'node:fs';import zlib from 'node:zlib';
const get=async u=>{for(let n=0;;n++)try{const r=await fetch(u,{signal:AbortSignal.timeout(60000)});if(!r.ok)throw Error(r.status+' '+(await r.text()).slice(0,200));return await r.json()}catch(e){if(n>3)throw e;await new Promise(r=>setTimeout(r,30000))}};
const S=JSON.parse(zlib.gunzipSync(fs.readFileSync('res/s.json.gz'))).S;
const L=[...Object.entries(S).map(([i,s])=>['s'+i,s.la,s.lo]),...JSON.parse(fs.readFileSync('communes.json')).map(c=>['c'+c[0],c[1],c[2]])];
const Q=[];for(const[n,la,lo]of L){Q.push([la,lo]);for(const r of[.5,1.2,2.5,5])for(let a=0;a<8;a++)Q.push([la+r/111.2*Math.cos(a*Math.PI/4),lo+r/111.2/Math.cos(la*Math.PI/180)*Math.sin(a*Math.PI/4)])}
const E=[];for(let i=0;i<Q.length;i+=100){const P=Q.slice(i,i+100);E.push(...(await get(`https://api.open-meteo.com/v1/elevation?latitude=${P.map(p=>p[0].toFixed(5))}&longitude=${P.map(p=>p[1].toFixed(5))}`)).elevation);await new Promise(r=>setTimeout(r,2500))}
fs.writeFileSync('res/relief.json',JSON.stringify(Object.fromEntries(L.map(([n],k)=>[n,E.slice(k*33,k*33+33)]))));console.log(E.length)
