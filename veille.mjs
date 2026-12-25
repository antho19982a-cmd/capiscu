// Titres des médias corses, lus dans leurs flux RSS publics, pour la veille de Capiscu.
// Utilisation : node outils/veille.mjs donnees     (écrit donnees/titres.json)
// On ne garde que le titre, la date, le lien et le nom du média. Jamais le texte des articles.
import { writeFileSync } from 'node:fs';
const FLUX = [['Corse Net Infos', 'https://www.corsenetinfos.corsica/xml/syndication.rss'], ['France 3 Corse', 'https://france3-regions.franceinfo.fr/corse/rss'], ['ICI RCFM', 'https://www.ici.fr/rss/rcfm/a-la-une.xml'], ['Alta Frequenza', 'https://www.alta-frequenza.corsica/feed'], ['Revue de presse corse', 'https://www.revuedepressecorse.org/feed/'], ['Isula.corsica', 'https://www.isula.corsica/xml/syndication.rss']];
const E = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ' }, brut = s => s.replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, '$1');
const net = s => { for (let i = 0; i < 2; i++) s = s.replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16))).replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n)).replace(/&(\w+);/g, (m, n) => E[n] ?? m); return s.replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim(); };
const champ = (x, n) => brut((new RegExp(`<${n}[^>]*>([\\s\\S]*?)</${n}>`, 'i').exec(x) || [])[1] || '');
const lire = async ([media, url]) => { try {
  const r = await fetch(url, { headers: { 'User-Agent': 'CapiscuVeille/1.0 (+https://capiscu.fr)' }, signal: AbortSignal.timeout(25000) }); if (!r.ok) throw new Error('HTTP ' + r.status);
  const l = ((await r.text()).match(/<item[\s>][\s\S]*?<\/item>/gi) || []).map(x => { const d = Date.parse(champ(x, 'pubDate')); return { media, titre: net(champ(x, 'title')).slice(0, 220), d, lien: net(champ(x, 'link')).split('?at_medium')[0], afp: /\bAFP\b/.test(x) }; }).filter(a => a.titre && a.d && /^https:\/\//.test(a.lien));
  return { media, lus: l.length, l }; } catch (e) { return { media, erreur: String(e.message || e).slice(0, 80), l: [] }; } };
const R = await Promise.all(FLUX.map(lire)), t = Date.now(), vus = new Set(), heure = d => new Intl.DateTimeFormat('sv-SE', { timeZone: 'Europe/Paris', dateStyle: 'short', timeStyle: 'short' }).format(d);
const titres = R.flatMap(r => r.l).filter(a => t - a.d < 36 * 36e5 && a.d < t + 9e5).sort((a, b) => b.d - a.d).filter(a => !vus.has(a.lien) && vus.add(a.lien)).map(({ d, ...a }) => ({ heure: heure(d), ...a, afp: a.afp || undefined }));
writeFileSync((process.argv[2] || '.') + '/titres.json', JSON.stringify({ t, maj: heure(t), medias: R.map(({ l, ...r }) => r), titres }, null, 1) + '\n');
console.log(R.map(r => `${r.media} : ${r.erreur || r.lus}`).join('\n'), '\n' + titres.length + ' titres de moins de 36 heures');
