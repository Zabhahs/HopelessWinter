const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const file = 'file://' + path.resolve(process.argv[2]);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  await p.goto(file + '#live/v3'); await p.reload();
  await p.click('#l-new'); await p.click('#l-opts .opt:nth-child(1)'); await p.click('#l-opts .opt:nth-child(1)');
  await p.click('#l-src-go');
  for (const ms of [50, 300, 1000]) {
    await p.waitForTimeout(ms);
    console.log(ms, await p.evaluate(() => { const t = document.getElementById(document.getElementById('l-src-go').dataset.at); return { y: Math.round(scrollY), top: Math.round(t.getBoundingClientRect().top), docH: document.documentElement.scrollHeight, id: t.id, count: document.querySelectorAll('[id="' + t.id + '"]').length }; }));
  }
  await b.close();
})();
