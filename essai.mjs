import fs from 'node:fs';fs.mkdirSync('res',{recursive:true});
for(const n of['N41E008','N41E009','N42E008','N42E009','N43E009']){const r=await fetch(`https://s3.amazonaws.com/elevation-tiles-prod/skadi/${n.slice(0,3)}/${n}.hgt.gz`);console.log(n,r.status);if(r.ok)fs.writeFileSync(`res/${n}.hgt.gz`,Buffer.from(await r.arrayBuffer()))}
