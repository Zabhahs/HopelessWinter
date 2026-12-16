// A browser that last picked v1 must land on v3 once v3 exists. Usage: node newest.js <index.html> <outdir>
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const file = 'file://' + path.resolve(process.argv[2]);
  const out = process.argv[3];
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 800 }, deviceScaleFactor: 2 });
  const errors = [];
  p.on('pageerror', e => errors.push(String(e)));
  await p.goto(file + '#guide');
  // Simulate an old visit: v1 picked, no record of v3.
  await p.evaluate(() => localStorage.setItem('bhprep.v1', JSON.stringify({ known: {}, drills: {}, deck: 'products', onlyOpen: false, version: 'v1', live: {} })));
  await p.reload();
  await p.click('#tab-live');
  await p.waitForTimeout(150);
  const live = await p.evaluate(() => ({ hash: location.hash, pressed: [...document.querySelectorAll('#live .vchip[aria-pressed="true"]')].map(c => c.textContent.trim()) }));
  await p.screenshot({ path: out + '/live-v3-default.png' });
  await p.click('#tab-script');
  await p.waitForTimeout(150);
  const script = await p.evaluate(() => ({ hash: location.hash, visible: [...document.querySelectorAll('#script .version')].filter(d => !d.hidden).map(d => d.dataset.version) }));
  // Picking v1 by hand still sticks across a reload.
  await p.click('#script .vchip[data-version="v1"]');
  await p.waitForTimeout(150);
  await p.goto(file + '#script'); await p.reload();
  const sticky = await p.evaluate(() => [...document.querySelectorAll('#script .version')].filter(d => !d.hidden).map(d => d.dataset.version));
  console.log(JSON.stringify({ live, script, sticky, errors }));
  await b.close();
})();
