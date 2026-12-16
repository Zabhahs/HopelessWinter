// Check the links between Live call steps and script sections. Usage: node linkcheck.js <index.html> <outdir>
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const file = 'file://' + path.resolve(process.argv[2]);
  const out = process.argv[3];
  const b = await chromium.launch();
  for (const [name, width, scale] of [['wide', 1280, 2], ['narrow', 390, 1]]) {
    const p = await b.newPage({ viewport: { width, height: 900 }, deviceScaleFactor: scale });
    const errors = [];
    p.on('pageerror', e => errors.push(String(e)));
    p.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    const r = { name };
    await p.goto(file + '#live/v4'); await p.reload();
    await p.click('#l-new');
    r.startPreviews = await p.$$eval('#l-opts .prev', els => els.map(e => e.textContent.slice(0, 50)));
    await p.click('#l-opts .opt:nth-child(1)');           // Ian picks up
    r.openerPreviews = await p.$$eval('#l-opts .prev', els => els.map(e => e.textContent.slice(0, 60)));
    await p.screenshot({ path: `${out}/link-${name}-opener-choice.png` });
    await p.click('#l-opts .opt:nth-child(1)');           // Opener 2
    r.step = await p.evaluate(() => ({
      title: document.getElementById('l-title').textContent,
      lines: document.querySelectorAll('#l-lines .line').length,
      src: document.getElementById('l-src').hidden ? null : document.getElementById('l-src-go').textContent,
    }));
    await p.screenshot({ path: `${out}/link-${name}-step.png` });
    // Step -> script section
    await p.click('#l-src-go'); await p.waitForTimeout(1500);
    r.toScript = await p.evaluate(() => {
      const at = document.getElementById('l-src-go').dataset.at, t = document.getElementById(at);
      return { hash: location.hash, scriptShown: !document.getElementById('script').hidden, heading: t && t.textContent, top: t && Math.round(t.getBoundingClientRect().top) };
    });
    await p.screenshot({ path: `${out}/link-${name}-script.png` });
    // Script heading -> step
    await p.click('#script .version:not([hidden]) .go-live[data-node="obj-notetaker"]'); await p.waitForTimeout(200);
    r.toLive = await p.evaluate(() => ({ hash: location.hash, liveShown: !document.getElementById('live').hidden, title: document.getElementById('l-title').textContent, lines: document.querySelectorAll('#l-lines .line').length }));
    // Every practice button of the visible version lands on a step that has lines
    const nodes = await p.$$eval('#script .version[data-version="v4"] .go-live', els => els.map(e => e.dataset.node));
    r.practiceButtons = nodes.length; r.practiceEmpty = [];
    for (const n of nodes) {
      await p.goto(file + '#script/v4'); await p.waitForTimeout(60);
      await p.click(`#script .version:not([hidden]) .go-live[data-node="${n}"]`); await p.waitForTimeout(80);
      const ok = await p.evaluate(() => !document.getElementById('live').hidden && document.querySelectorAll('#l-lines .line').length > 0);
      if (!ok) r.practiceEmpty.push(n);
    }
    // Step map
    await p.click('#l-mapbox summary');
    r.mapChips = await p.$$eval('#l-map .chip', els => els.length);
    await p.click('#l-map .chip:has-text("Stage 6: lock it")'); await p.waitForTimeout(80);
    r.mapJump = await p.evaluate(() => document.getElementById('l-title').textContent);
    await p.click('#l-back'); await p.waitForTimeout(60);
    r.backAfterJump = await p.evaluate(() => document.getElementById('l-title').textContent);
    r.overflow = await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
    r.media = await p.evaluate(() => document.querySelectorAll('audio,video').length);
    r.errors = errors;
    console.log(JSON.stringify(r));
    await p.close();
  }
  await b.close();
})();
