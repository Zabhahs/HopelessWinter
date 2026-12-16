// Check the Live call tab. Usage: node livecheck.js <index.html> <outdir>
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
    const report = { name };
    for (const v of ['v1', 'v2', 'v3', 'v4']) {
      await page.goto(file + '#live/' + v); await page.reload();
      const flows = await page.evaluate(() => JSON.parse(document.getElementById('flow-data').textContent));
      const f = flows[v];
      // Static: every step reachable, every step that is not an end has options.
      const seen = new Set([f.start]); const queue = [f.start, ...f.objections.map(o => o.goto)];
      f.objections.forEach(o => seen.add(o.goto));
      while (queue.length) { const n = f.nodes[queue.pop()]; (n.options || []).forEach(o => { if (!seen.has(o.goto)) { seen.add(o.goto); queue.push(o.goto); } }); }
      const unreachable = Object.keys(f.nodes).filter(id => !seen.has(id));
      const deadEnds = Object.keys(f.nodes).filter(id => !f.nodes[id].end && !(f.nodes[id].options || []).length);
      const untagged = []; Object.entries(f.nodes).forEach(([id, n]) => (n.say || []).forEach(l => { if (!l.tags.length) untagged.push(id + ': ' + l.t.slice(0, 40)); }));
      // Walk: first option each time until an end step, by keyboard.
      const trail = [];
      for (let i = 0; i < 30; i++) {
        trail.push(await page.textContent('#l-title'));
        if (!(await page.$$('#l-opts .opt')).length) break;
        await page.keyboard.press('1');
      }
      // New call, then jump to an objection, then "Back to where I was".
      await page.click('#l-new');
      await page.click('#l-opts .opt'); await page.click('#l-opts .opt');
      const before = await page.textContent('#l-title');
      await page.click('#l-objbar .chip >> nth=2');
      const obj = await page.textContent('#l-title');
      const stage = await page.textContent('#l-rail [aria-current]');
      await page.screenshot({ path: `${out}/live-${name}-${v}.png` });
      await page.click('#l-resume');
      const after = await page.textContent('#l-title');
      // Notes persist per version across a reload; typing digits does not trigger options.
      await page.fill('#l-words', '');
      await page.type('#l-words', 'takes 4 days 123');
      await page.reload();
      const words = await page.inputValue('#l-words');
      const kept = await page.textContent('#l-title');
      await page.keyboard.press('Backspace');
      const back = await page.textContent('#l-title');
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
      report[v] = { steps: Object.keys(f.nodes).length, unreachable, deadEnds, untagged, trail, before, obj, stage, after, words, kept, back, overflow };
    }
    // A version switch inside the Live tab keeps you in the Live tab.
    await page.click('#live .vchip[data-version="v1"]');
    report.switch = await page.evaluate(() => ({ hash: location.hash, liveVisible: !document.getElementById('live').hidden }));
    report.media = await page.evaluate(() => document.querySelectorAll('audio, video').length);
    report.errors = errors;
    console.log(JSON.stringify(report, null, 1));
    await page.close();
  }
  await browser.close();
})();
