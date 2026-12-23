// ---- dossiers « Où en est-on ? »
document.documentElement.classList.add('js');
{const j=document.getElementById('jr');if(j){const n=Math.floor((Date.now()-new Date(j.dataset.d+'T00:00:00+01:00'))/864e5);if(n>0)j.textContent=n}}
document.querySelectorAll('[data-ong]').forEach(v=>{v.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{v.dataset.m=b.dataset.v;v.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b))}))});
{const b=document.getElementById('pt'),u=document.querySelector('link[rel=canonical]').href,t=document.title;b&&b.addEventListener('click',async()=>{try{if(navigator.share)await navigator.share({title:t,url:u});else{await navigator.clipboard.writeText(u);b.textContent='Lien copié'}}catch(e){if(e.name!=='AbortError')b.textContent=u.replace('https://','').replace(/\/$/,'')}})}
{const f=document.getElementById('frs');if(f){const d=new Date(),m=(d.getFullYear()-2024)*12+d.getMonth()-1+(d.getDate()-1)/30.4,e=m+2.3;[['f',23],['m',25],['t',m]].forEach(([k,v])=>f.style.setProperty('--'+k,(v/e*100).toFixed(2)+'%'))}}
