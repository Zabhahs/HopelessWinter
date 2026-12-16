// Check the version switcher on the built page. Usage: node vcheck.js <index.html> <outdir>
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const file = 'file://' + path.resolve(process.argv[2]);
  const out = process.argv[3];
  const browser = await chromium.launch();
  for (const [name, width] of [['wide', 1200], ['narrow', 390]]) {
    const page = await browser.newPage({ viewport: { width, height: 900 } });
    const errors = [];
    page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    page.on('pageerror', e => errors.push(String(e)));
    await page.goto(file + '#script');
    const ids = await page.$$eval('.vchip', els => els.map(e => e.dataset.version));
    const report = { name, ids, steps: [] };
    for (const id of ids) {
      await page.click(`.vchip[data-version="${id}"]`);
      await page.waitForTimeout(100);
      report.steps.push(await page.evaluate(() => ({
        hash: location.hash,
        visible: [...document.querySelectorAll('#script .version')].filter(d => !d.hidden).map(d => d.dataset.version),
        pressed: [...document.querySelectorAll('.vchip[aria-pressed="true"]')].map(c => c.textContent.trim()),
        toc: [...document.querySelectorAll('#toc button')].map(b => b.textContent),
        tags: document.querySelectorAll('#script .version:not([hidden]) .tag').length,
        overflow: document.documentElement.scrollWidth > window.innerWidth,
      })));
      await page.screenshot({ path: `${out}/versions-${name}-${id}.png` });
    }
    // Source filter still works and does not touch the version chips.
    await page.click('.chip[data-filter="occ"]');
    report.filter = await page.evaluate(() => ({
      attr: document.getElementById('script').getAttribute('data-filter'),
      versionPressed: document.querySelectorAll('.vchip[aria-pressed="true"]').length,
    }));
    // Reload on a bare #script: the last picked version is remembered.
    await page.goto(file + '#guide'); await page.goto(file + '#script'); await page.reload();
    report.remembered = await page.evaluate(() => [...document.querySelectorAll('#script .version')].filter(d => !d.hidden).map(d => d.dataset.version));
    // Direct link to the first version.
    await page.goto(file + '#script/' + ids[0]); await page.reload();
    report.direct = await page.evaluate(() => [...document.querySelectorAll('#script .version')].filter(d => !d.hidden).map(d => d.dataset.version));
    report.errors = errors;
    console.log(JSON.stringify(report, null, 1));
    await page.close();
  }
  await browser.close();
})();
