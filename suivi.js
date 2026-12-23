// ---- dossiers « Où en est-on ? »
document.documentElement.classList.add('js');
{const j=document.getElementById('jr');if(j){const n=Math.floor((Date.now()-new Date(j.dataset.d+'T00:00:00+01:00'))/864e5);if(n>0)j.textContent=n}}
document.querySelectorAll('[data-ong]').forEach(v=>{v.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{v.dataset.m=b.dataset.v;v.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b))}))});
{const b=document.getElementById('pt'),u=document.querySelector('link[rel=canonical]').href,t=document.title;b&&b.addEventListener('click',async()=>{try{if(navigator.share)await navigator.share({title:t,url:u});else{await navigator.clipboard.writeText(u);b.textContent='Lien copié'}}catch(e){if(e.name!=='AbortError')b.textContent=u.replace('https://','').replace(/\/$/,'')}})}
{const f=document.getElementById('frs');if(f){const d=new Date(),m=(d.getFullYear()-2024)*12+d.getMonth()-1+(d.getDate()-1)/30.4,e=m+2.3;[['f',23],['m',25],['t',m]].forEach(([k,v])=>f.style.setProperty('--'+k,(v/e*100).toFixed(2)+'%'))}}

// portraits des élus : affichés seulement si /img/portraits/credits.json en contient (voir le script portraits_capiscu.py)
{const q=document.querySelector('.qv'),el=(t,x)=>{const e=document.createElement(t);if(x)e.textContent=x;return e},
sl=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,''),
li=(x,u)=>{if(!/^https?:\/\//.test(u||''))return document.createTextNode(x);const a=el('a',x);a.href=u;return a};
if(q)fetch('/img/portraits/credits.json',{cache:'no-cache'}).then(r=>r.ok?r.json():{}).then(C=>q.querySelectorAll('[data-p]').forEach(p=>{
const D=[...p.querySelectorAll('dt[data-n]')],ok=D.filter(d=>C[sl(d.dataset.n)]);if(!ok.length)return;
p.querySelector('dl').classList.add('qi');
D.forEach(d=>{const c=C[sl(d.dataset.n)],b=el('div');b.append(...d.childNodes);let v;
const ini=()=>{const i=el('i',d.dataset.n.split(/[\s-]+/).map(m=>m[0]).filter((_,k,a)=>k===0||k===a.length-1).join(''));i.setAttribute('aria-hidden','true');return i};
if(c){v=el('img');v.alt=d.dataset.n;v.width=v.height=240;v.loading='lazy';v.onerror=()=>v.replaceWith(ini());v.src='/img/portraits/'+c.fichier}else v=ini();d.append(v,b)});
const s=el('p','Portraits recadrés. ');s.className='s cpo';
ok.forEach((d,k)=>{const c=C[sl(d.dataset.n)];s.append(k?', ':'',li(c.nom,c.page),' par '+c.auteur+' (',li(c.licence,c.licence_url),')')});p.append(s)})).catch(()=>{})}
