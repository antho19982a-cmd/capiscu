// ---- compteur : dernière estimation de l'Insee, puis le rythme de 2025 (naissances - décès + arrivées - départs)
const BASE=365636,T0=Date.UTC(2025,11,31,23),AN_S=31557600,NAI=2300,DEC=3500,MIG=4583,PAR=(NAI-DEC+MIG)/AN_S/1000,
compteur=()=>{const x=BASE+(Date.now()-T0)*PAR,s=Math.floor((1-x%1)/PAR/1000);$('c').textContent=nb(Math.floor(x));$('nx').textContent=(s>=3600?Math.floor(s/3600)+' h ':'')+String(Math.floor(s/60)%60).padStart(2,'0')+' min '+String(s%60).padStart(2,'0')+' s'};
compteur();setInterval(compteur,1000);
