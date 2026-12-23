// Dessine la carte du jour (carte-du-jour.jpg) et écrit le texte qui va avec (carte-du-jour.json).
import fs from 'node:fs/promises';
import { createRequire } from 'node:module';
import path from 'node:path';
const OUT = path.resolve(process.argv[2]), { chromium } = createRequire(process.cwd() + '/')('playwright-core');
const D = {}; for (const n of ['carte', 'mer', 'vigilance', 'releves']) try { const x = JSON.parse(await fs.readFile(`${OUT}/${n}.json`, 'utf8')); if (Date.now() - x.t < 108e5) D[n] = x.d } catch { }
if (!D.carte) { console.log('pas de météo récente, pas de carte'); process.exit(1) }
const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : { channel: 'chrome' });
const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
p.on('pageerror', e => { console.log('erreur', e.message); process.exitCode = 1 });
await p.addInitScript(d => { window.D = d }, D);
await p.goto(new URL('./carte.html', import.meta.url).href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
const r = await p.evaluate(() => window.TWEET);
await p.screenshot({ path: OUT + '/carte-du-jour.jpg', type: 'jpeg', quality: 90 });
await fs.writeFile(OUT + '/carte-du-jour.json', JSON.stringify({ t: Date.now(), ...r }, null, 1));
console.log(r.texte, '\n', r.texte.length, 'caractères'); await b.close();
