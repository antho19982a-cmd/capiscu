// Les brèves de l'accueil (breves.json). Utilisation, depuis la racine du dépôt :
//   node outils/breves.mjs lister
//   node outils/breves.mjs ajouter nouvelle.json     (une brève, ou une liste de brèves)
//   node outils/breves.mjs retirer <id>
// Champs : date et fin (heure de Paris, "2026-12-23T08:19"), titre, texte, source, lien. « fin » est facultatif.
// Si « lien » est un tweet de @Capiscu, l'heure de la brève est celle du tweet.
import { readFileSync, writeFileSync } from 'node:fs';
const F = 'breves.json', L = JSON.parse(readFileSync(F, 'utf8')), [, , quoi, arg] = process.argv;
const local = d => new Intl.DateTimeFormat('sv-SE', { timeZone: 'Europe/Paris', dateStyle: 'short', timeStyle: 'short' }).format(d).replace(' ', 'T');
const utc = s => { const u = new Date(s + ':00Z'); return new Date(2 * u - new Date(local(u) + ':00Z')); };
const tweet = l => (/^https:\/\/x\.com\/Capiscu\/status\/(\d{15,20})/i.exec(l || '') || [])[1];
const mots = s => new Set(s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().match(/[a-z0-9]{4,}/g) || []);
const proche = (a, b) => { const A = mots(a), B = mots(b), n = [...A].filter(x => B.has(x)).length; return n / Math.min(A.size, B.size) >= .6; };
const range = l => l.sort((a, b) => a.date < b.date ? 1 : -1);
const ecrire = l => writeFileSync(F, '[\n' + range(l).map(b => JSON.stringify(b)).join(',\n') + '\n]\n');
const garder = l => l.filter(b => Date.now() - utc(b.date) < 4 * 864e5 && (!b.fin || utc(b.fin) > Date.now()));
const fautes = b => { const e = [], t = (k, a, z) => { const v = b[k]; if (typeof v !== 'string' || v !== v.trim() || v.length < a || v.length > z) e.push(`« ${k} » doit faire entre ${a} et ${z} caractères (${v?.length ?? 0} ici)`); };
  t('titre', 20, 95); t('texte', 30, 240); t('source', 2, 45);
  for (const k of ['titre', 'texte', 'source']) { const v = String(b[k] || ''); if (/[<>{}\[\]\n]|https?:|www\.|undefined|NaN|null/.test(v)) e.push(`« ${k} » contient un signe ou un mot interdit`); if (/\p{Extended_Pictographic}/u.test(v)) e.push(`« ${k} » contient un emoji`); }
  if (/:|FLASH|\.$/.test(b.titre || '')) e.push('le titre ne prend ni deux-points, ni « FLASH », ni point final'); if (!/[.?»]$/.test(b.texte || '')) e.push('le texte doit finir par un point');
  for (const k of ['date', 'fin']) if (b[k] !== undefined && !(/^\d{4}-\d\d-\d\dT\d\d:\d\d$/.test(b[k]) && !isNaN(utc(b[k])))) e.push(`« ${k} » doit s'écrire 2026-12-23T08:19`);
  if (!e.length) { const a = (Date.now() - utc(b.date)) / 36e5; if (a > 48) e.push('la brève a plus de 2 jours'); if (a < -24) e.push('la date est trop loin dans le futur'); if (b.fin && b.fin <= b.date) e.push('« fin » doit être après « date »'); if (b.fin && utc(b.fin) < Date.now()) e.push('la brève est déjà finie'); }
  if (!/^https:\/\/\S+$/.test(b.lien || '')) e.push('« lien » doit être l’adresse de la source ou du tweet'); return e; };
if (quoi === 'lister') { for (const b of L) console.log(b.id, '|', b.date, b.fin ? '→ ' + b.fin : '', '|', b.titre, '|', b.source, '|', b.lien || ''); }
else if (quoi === 'ajouter') { const N = [].concat(JSON.parse(readFileSync(arg, 'utf8'))); let l = garder(L), mal = 0, plus = 0;
  for (const x of N) { const id = tweet(x.lien), b = { id: '', date: id ? local(new Date(Number((BigInt(id) >> 22n) + 1288834974657n))) : x.date || local(new Date()) }; for (const k of ['fin', 'titre', 'texte', 'source', 'lien']) if (x[k] !== undefined) b[k] = x[k];
    const e = fautes(b), dbl = l.find(y => (id && tweet(y.lien) === id) || (y.titre && b.titre && proche(y.titre, b.titre)));
    if (dbl) { console.log(`DÉJÀ LÀ : ${b.titre} (${dbl.id})`); continue; } if (e.length) { mal++; console.log(`REFUSÉE : ${b.titre}\n  - ${e.join('\n  - ')}`); continue; }
    b.id = (b.date.slice(5, 16).replace(/\D/g, '') + '-' + [...mots(b.titre)].slice(0, 3).join('-')).slice(0, 48); l.push(b); plus++; console.log(`AJOUTÉE : ${b.id} | ${b.date} | ${b.titre}`); }
  if (plus) ecrire(l); if (mal) process.exit(1); }
else if (quoi === 'retirer') { const l = L.filter(b => b.id !== arg); if (l.length === L.length) { console.log('Aucune brève avec cet identifiant.'); process.exit(1); } ecrire(l); console.log('RETIRÉE : ' + arg); }
else { console.log('lister, ajouter <fichier> ou retirer <id>'); process.exit(1); }
