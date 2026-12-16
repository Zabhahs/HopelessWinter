const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1100, height: 900 }, deviceScaleFactor: 1 });
  const errors = [];
  p.on('pageerror', e => errors.push(String(e)));
  await p.goto('file://' + path.resolve(process.argv[2]) + '#live/v4');
  await p.waitForTimeout(300);
  await p.evaluate(() => { document.getElementById('l-mapbox').open = true; });
  const chip = p.locator('#l-map button', { hasText: 'Switch to B' }).first();
  await chip.click();
  await p.waitForTimeout(300);
  const lines = await p.$$eval('#l-lines .line', ps => ps.map(x => ({ cls: x.className, text: x.textContent.slice(0, 90) })));
  console.log(JSON.stringify({ title: await p.textContent('#l-title'), lines, errors }, null, 1));
  await p.locator('.step').first().screenshot({ path: process.argv[3] });
  await b.close();
})();
