// Dessine la carte du jour (carte-du-jour.jpg) et écrit le texte qui va avec (carte-du-jour.json).
import fs from 'node:fs/promises';
import { createRequire } from 'node:module';
import path from 'node:path';
const OUT = path.resolve(process.argv[2]), { chromium } = createRequire(process.cwd() + '/')('playwright-core');
const D = {}; for (const n of ['carte', 'mer', 'vigilance', 'releves']) try { const x = JSON.parse(await fs.readFile(`${OUT}/${n}.json`, 'utf8')); if (Date.now() - x.t < 108e5) D[n] = x.d } catch { }
// les zones de Météo-France à l'intérieur des départements, quand elles ont été relevées (outils/zones.py)
try { D.zones = JSON.parse(await fs.readFile(process.env.ZONES || new URL('./zones.json', import.meta.url), 'utf8')) } catch { }
if (!D.carte) { console.log('pas de météo récente, pas de carte'); process.exit(1) }
const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : { channel: 'chrome' });
// MAINTENANT=2026-12-24T11:30:00Z permet de voir la carte d'un autre moment
const M = process.env.MAINTENANT ? Date.parse(process.env.MAINTENANT) : 0;
// la carte du jour, les jours de fête celle de la soirée ou du lendemain, et l'alerte en cas de vigilance orange ou rouge (sinon rien)
for (const [mode, nom] of [['', 'carte-du-jour'], ['soir', 'carte-soir'], ['demain', 'carte-demain'], ['alerte', 'alerte']]) {
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  p.on('pageerror', e => { console.log('erreur', nom, e.message); if (!mode) process.exitCode = 1 });
  if (M) await p.addInitScript(F => { const R = Date; window.Date = class extends R { constructor(...a) { a.length ? super(...a) : super(F) } static now() { return F } } }, M);
  await p.addInitScript(([d, m]) => { window.D = d; window.MODE = m }, [D, mode]);
  await p.goto(new URL(mode === 'alerte' ? './alerte.html' : './carte.html', import.meta.url).href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const r = await p.evaluate(() => window.TWEET);
  if (r && r.texte) {
    await p.screenshot({ path: `${OUT}/${nom}.jpg`, type: 'jpeg', quality: 90 });
    await fs.writeFile(`${OUT}/${nom}.json`, JSON.stringify({ t: Date.now(), ...r }, null, 1));
    console.log(nom, '\n' + r.texte, '\n', r.texte.length, 'caractères\n');
  } else if (mode) for (const x of ['jpg', 'json']) await fs.rm(`${OUT}/${nom}.${x}`, { force: true });
  await p.close();
}
await b.close();
