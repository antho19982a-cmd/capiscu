// ---- dossiers « Où en est-on ? »
document.documentElement.classList.add('js');
{const j=document.getElementById('jr');if(j){const n=Math.floor((Date.now()-new Date(j.dataset.d+'T00:00:00+01:00'))/864e5);if(n>0)j.textContent=n}}
{const v=document.getElementById('vo');if(v)v.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{v.dataset.m=b.dataset.v;v.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b))}))}
{const b=document.getElementById('pt'),u=document.querySelector('link[rel=canonical]').href,t=document.title;b&&b.addEventListener('click',async()=>{try{if(navigator.share)await navigator.share({title:t,url:u});else{await navigator.clipboard.writeText(u);b.textContent='Lien copié'}}catch(e){if(e.name!=='AbortError')b.textContent=u.replace('https://','').replace(/\/$/,'')}})}
