// Récupère la météo et la vigilance, puis les range dans le dossier donné en argument.
// Si une source ne répond pas, la version précédente est gardée : le site voit son âge et s'adapte.
import fs from 'node:fs/promises';
const OUT = process.argv[2], S = JSON.parse(await fs.readFile(new URL('./sources.json', import.meta.url), 'utf8'));
const dodo = ms => new Promise(r => setTimeout(r, ms));
const prendre = async (u, type = 'json') => {
  for (let n = 0; ; n++) try {
    const r = await fetch(u, { signal: AbortSignal.timeout(25000), headers: { 'user-agent': 'capiscu.fr' } });
    if (!r.ok) throw Error('réponse ' + r.status);
    return await r[type]();
  } catch (e) { if (n > 2) throw e; await dodo(5000 * 3 ** n) }
};
const lire = async f => { try { return JSON.parse(await fs.readFile(`${OUT}/${f}.json`, 'utf8')) } catch { return null } };
const ranger = async (f, d) => fs.writeFile(`${OUT}/${f}.json`, JSON.stringify({ t: Date.now(), d }));
const complet = d => { for (const w of [d].flat()) if (w.hourly && !(w.hourly.temperature_2m || w.hourly.wind_speed_10m).slice(0, 30).every(x => x != null)) throw Error('données incomplètes'); return d };
let ok = 0, rates = [];
const essai = async (nom, f) => { try { await f(); ok++ } catch (e) { rates.push(nom + ', ' + e.message) } };
await fs.mkdir(OUT + '/communes', { recursive: true });

// 1. les cartes, une fois par heure. Le 2e passage de l'heure ne prend que les mesures et la vigilance, pour respecter les limites d'Open-Meteo
for (const [nom, u] of Object.entries(S.cartes)) { const v = await lire(nom); if (v && Date.now() - v.t < 27e5) continue; await essai(nom, async () => ranger(nom, complet(await prendre(u)))) }

// 2. la vigilance de Météo-France, transmise par MeteoAlarm
const DEP = { FR832: '2B', FR831: '2A' }, COUL = { Yellow: 'jaune', Orange: 'orange', Red: 'rouge' };
const PH = [[/avalanche/i, 'les avalanches'], [/snow|ice/i, 'la neige et le verglas'], [/thunder/i, 'les orages'], [/rain.?flood/i, 'la pluie et les inondations'], [/flood/i, 'les crues'], [/rain/i, 'la pluie'], [/coast/i, 'les vagues'], [/high.?temp/i, 'la canicule'], [/low.?temp/i, 'le grand froid'], [/fire/i, 'les feux de forêt'], [/wind/i, 'le vent']];
const paris = (d, o) => new Intl.DateTimeFormat('fr-CA', { timeZone: 'Europe/Paris', ...o }).format(d);
const jour = d => paris(d, { year: 'numeric', month: '2-digit', day: '2-digit' });
export const lireVigilance = (xml, now) => {
  const tag = (e, n) => (e.match(new RegExp(`<${n}>([^<]*)</${n}>`)) || [])[1];
  const L = xml.split('<entry>').slice(1).map(e => { const m = (tag(e, 'title') || '').match(/^(Yellow|Orange|Red) (.+?) Warning issued/); return m && { d: DEP[tag(e, 'value')] || (m[0] && { 'Haute-Corse': '2B', 'Corse-du-Sud': '2A' }[(tag(e, 'title').match(/ - (.+)$/) || [])[1]]), c: COUL[m[1]], p: (PH.find(x => x[0].test(m[2])) || [])[1] || null, debut: tag(e, 'cap:onset'), fin: tag(e, 'cap:expires'), emise: tag(e, 'cap:sent'), type: tag(e, 'cap:message_type'), st: tag(e, 'cap:status') } }).filter(x => x && x.type !== 'Cancel' && x.st === 'Actual');
  if (!/<feed/.test(xml)) throw Error('flux illisible');
  // dernier bulletin national, quelle que soit l'heure (6 h et 16 h, mais aussi 8 h ou 22 h quand le temps se gâte) : il remplace les précédents.
  // un envoi partiel, bien plus petit que les autres, complète le bulletin sans effacer le reste
  const T = L.map(x => Date.parse(x.emise)).sort((a, b) => a - b), lots = [];
  for (const t of T) { const k = lots.at(-1); if (k && t - k.t < 12e5) k.n++; else lots.push({ t, n: 1 }) }
  const gros = Math.max(0, ...lots.map(k => k.n)), plein = lots.filter(k => k.n * 4 >= gros), bul = plein.length ? plein.at(-1).t : 0;
  const neuf = x => Date.parse(x.emise) >= bul, dem = jour(new Date(now + 864e5)), NV = { jaune: 1, orange: 2, rouge: 3 };
  const C = L.filter(x => x.d && neuf(x) && Date.parse(x.fin) > now), vu = {};
  // même phénomène, même jour, même département : l'envoi le plus récent, et dans un même envoi toujours le niveau le plus fort
  for (const x of C) {
    const k = x.d + x.p + jour(new Date(Date.parse(x.fin) - 1)), v = vu[k], dt = v && Date.parse(x.emise) - Date.parse(v.emise);
    if (!v || dt >= 12e5 || Math.abs(dt) < 12e5 && NV[x.c] > NV[v.c]) vu[k] = x;
  }
  return { emise: bul ? new Date(bul).toISOString() : null, demain: L.some(x => neuf(x) && jour(new Date(x.debut)) === dem), l: Object.values(vu).map(({ d, c, p, debut, fin }) => ({ d, c, p, debut, fin })) };
};
// risque d'avalanche par massif, bulletins de Météo-France diffusés au format européen (EAWS)
const MASSIF = { 'FR-40': 'Cinto-Rotondo', 'FR-41': 'Renoso-Incudine' }, NIV = { low: 1, moderate: 2, considerable: 3, high: 4, very_high: 5 };
export const lireAvalanches = j => Object.entries(MASSIF).map(([id, m]) => {
  const R = (j.bulletins || []).filter(b => (b.regions || []).some(r => r.regionID === id)).flatMap(b => b.dangerRatings || []);
  const n = Math.max(0, ...R.map(r => NIV[r.mainValue] || 0)), bas = R.filter(r => NIV[r.mainValue] === n).map(r => +(r.elevation && r.elevation.lowerBound) || 0);
  return { m, n, alt: bas.length ? Math.min(...bas) : 0 };
}).filter(x => x.n);
let av = null; const auj = jour(new Date());
await essai('avalanches', async () => { av = { jour: auj, l: lireAvalanches(await prendre(S.avalanches.replaceAll('JOUR', auj))) } });
await essai('vigilance', async () => ranger('vigilance', { ...lireVigilance(await prendre(S.vigilance, 'text'), Date.now()), av }));

// 2 bis. les vrais relevés des aéroports (messages METAR), toutes les 30 minutes à la source
const AERO = { LFKJ: 'à Ajaccio', LFKB: 'à Bastia', LFKC: 'à Calvi', LFKF: 'à Figari', LFKS: 'à Solenzara' };
export const lireReleves = (txt, now) => {
  const R = {};
  for (const m of txt.matchAll(/(LFK[JBCFS]) (\d\d)(\d\d)(\d\d)Z([^\n]*)/g)) {
    const t = m[5].match(/ (M?)(\d\d)\/(?:M?\d\d|\/\/)?(?= |$)/); if (!t) continue;
    const d = new Date(now); d.setUTCDate(+m[2]); d.setUTCHours(+m[3], +m[4], 0, 0); if (d - now > 864e5) d.setUTCMonth(d.getUTCMonth() - 1);
    if (now - d > 72e5 || d - now > 6e5) continue;
    if (!R[m[1]] || +d > R[m[1]].t) R[m[1]] = { n: AERO[m[1]], t: +d, c: (t[1] ? -1 : 1) * +t[2] };
  }
  const L = Object.values(R); if (!L.length) throw Error('aucun relevé récent'); return L;
};
await essai('releves', async () => ranger('releves', lireReleves(await prendre(S.releves, 'text'), Date.now())));

// 2 ter. le journal des écarts : ce que le site prévoyait, et ce que le thermomètre a mesuré
await essai('ecarts', async () => {
  const PRES = { 'à Ajaccio': 'ajaccio', 'à Bastia': 'lucciana', 'à Calvi': 'calvi', 'à Figari': 'figari', 'à Solenzara': 'solenzara' };
  const J = (await lire('ecarts'))?.d || [], R = (await lire('releves'))?.d || [], vus = new Set(J.map(x => x.n + x.t));
  for (const { n, t, c } of R) {
    const p = PRES[n] && await lire('communes/' + PRES[n]); if (!p || vus.has(n + t) || p.t > t) continue;
    const k = p.d.hourly.time.indexOf(paris(t, { year: 'numeric', month: '2-digit', day: '2-digit' }) + 'T' + paris(t, { hour: '2-digit', hourCycle: 'h23' }).replace(/\D/g, '').padStart(2, '0') + ':00'), a = p.d.hourly.temperature_2m;
    if (k < 0 || a[k] == null || a[k + 1] == null) continue;
    J.push({ n, t, c, p: Math.round((a[k] + (a[k + 1] - a[k]) * (t % 36e5) / 36e5) * 10) / 10 });
  }
  await ranger('ecarts', J.slice(-3000));
});

// 3. les 368 pages de communes, toutes les 3 heures et par paquets pour respecter les limites d'Open-Meteo
const der = await lire('communes'), ex = await lire('communes/corte');
if (!der || !ex || ex.d.elevation == null || Date.now() - der.t > 98e5) await essai('communes', async () => {
  const N = 80; let n = 0;
  for (let i = 0; i < S.communes.length; i += N) {
    const P = S.communes.slice(i, i + N); if (i) await dodo(16000);
    const R = complet(await prendre(S.commune.replace('LAT', P.map(p => p[1])).replace('LON', P.map(p => p[2]))));
    if (R.length !== P.length) throw Error('paquet incomplet');
    for (let k = 0; k < P.length; k++, n++) { const { elevation, hourly, minutely_15, daily } = R[k]; await ranger('communes/' + P[k][0], { elevation, hourly, minutely_15, daily }) }
  }
  await ranger('communes', n);
});
console.log(ok, 'sources à jour'); rates.forEach(r => console.log('raté :', r));
if (!ok) process.exit(1);
