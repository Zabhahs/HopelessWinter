const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve(process.argv[2]) + '#cards');
  await p.waitForTimeout(300);
  await p.locator('#decks .chip', { hasText: 'Objection drill' }).click();
  // Fill the first two blanks of the first cloze card, with one wrong click.
  for (let i = 0; i < 12 && !(await p.$('#act .cloze')); i++) await p.click('#next');
  const data = await p.evaluate(() => JSON.parse(document.getElementById('card-data').textContent).decks.find(d => d.key === 'objections').cards);
  const q = await p.textContent('#act .q');
  const c = data.find(x => x.cloze && x.q === q);
  const blanks = [...c.cloze.text.matchAll(/\{\{(.+?)\}\}/g)].map(m => m[1]);
  const click = t => p.evaluate(t => [...document.querySelectorAll('#act .bank .pick')].find(x => !x.disabled && x.lastChild.textContent === t).click(), t);
  await click(blanks[0]); await click(blanks[2]);
  await p.locator('#act').screenshot({ path: process.argv[3] });
  await b.close();
})();
