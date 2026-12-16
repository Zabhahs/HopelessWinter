// Checks the A, B and C calls of version 5 in the Live call tab.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const out = [];
  for (const [name, w] of [['wide', 1200], ['narrow', 390]]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1 });
    const errors = [];
    p.on('pageerror', e => errors.push(String(e)));
    p.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    await p.goto('file://' + path.resolve(process.argv[2]) + '#live/v6');
    await p.waitForTimeout(300);
    const title = () => p.textContent('#l-title');
    const lines = () => p.$$eval('#l-lines .line', ps => ps.map(x => x.textContent));
    const routes = await p.$$eval('#l-routes .chip', cs => cs.map(c => c.textContent));
    const res = { name, routes, calls: {} };
    for (const label of routes) {
      const r = {};
      await p.locator('#l-routes .chip', { hasText: label }).click();
      r.pressed = await p.$$eval('#l-routes .chip[aria-pressed="true"]', cs => cs.map(c => c.textContent));
      r.start = await title();
      // Walk: Ian picks up, opener 1, never heard of you, go to the problem.
      for (const pick of ['Ian picks up', 'Opener 1', 'No, never heard', 'Go to the problem']) await p.locator('#l-opts .opt', { hasText: pick }).first().click();
      r.problem = await title(); r.problemLines = (await lines()).map(l => l.slice(0, 70));
      r.problemOpts = await p.$$eval('#l-opts .opt .what > span:first-child', xs => xs.map(x => x.textContent));
      // Objections on this call.
      r.obj = {};
      for (const o of ['No budget','Not interested','Have a notetaker','Send an email','Barely hiring','Legal and AI','In a meeting','How much?']) {
        await p.locator('#l-objbar .chip', { hasText: o }).click();
        const first = (await lines()).map(l => l.slice(0, 95));
        const steps = [first];
        for (let i = 0; i < 2; i++) {
          const a = p.locator('#l-opts .opt', { hasText: /They answer|They want to read/ }).first();
          if (!(await a.count())) break;
          await a.click(); steps.push((await lines()).map(l => l.slice(0, 120)));
        }
        r.obj[o] = steps;
      }
      await p.locator('#l-resume').click();
      r.resumed = await title();
      // "What is it?" leads to this call's discovery.
      await p.locator('#l-opts .opt', { hasText: 'what is it' }).first().click();
      r.what = (await lines()).map(l => l.slice(0, 60));
      await p.locator('#l-back').click();
      await p.locator('#l-opts .opt', { hasText: 'start describing' }).first().click();
      r.q1 = (await lines())[0].slice(0, 110);
      await p.locator('#l-opts .opt', { hasText: 'answered' }).first().click();
      await p.locator('#l-opts .opt', { hasText: 'right' }).first().click();
      r.show = (await lines())[1].slice(0, 80);
      await p.locator('#l-new').click();
      for (const pick of ['Ian picks up', 'Opener 2', 'No, or', 'They answer', 'Yes to a look']) await p.locator('#l-opts .opt', { hasText: pick }).first().click();
      r.no30 = (await lines()).map(l => l.slice(0, 50));
      await p.locator('#l-objbar .chip', { hasText: 'Not interested' }).click();
      await p.locator('#l-opts .opt', { hasText: 'A real no' }).first().click();
      r.realNo = (await lines()).map(l => l.slice(0, 60));
      await p.evaluate(() => { document.getElementById('l-mapbox').open = true; });
      r.mapChips = await p.$$eval('#l-map .chip', cs => cs.length);
      r.mapProblem = await p.$$eval('#l-map .chip', cs => cs.map(c => c.textContent).filter(t => /^(A\.|B\.|C\.|Switch)/.test(t)));
      // Walk first options to an ending from a new call.
      await p.locator('#l-new').click();
      const trail = [];
      for (let i = 0; i < 30; i++) {
        trail.push(await title());
        const first = p.locator('#l-opts .opt').first();
        if (!(await first.count())) break;
        await first.click();
      }
      r.end = trail[trail.length - 1]; r.walk = trail.length;
      r.overflow = await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
      res.calls[label] = r;
    }
    // Reload keeps the chosen call.
    await p.reload(); await p.waitForTimeout(300);
    res.afterReload = await p.$$eval('#l-routes .chip[aria-pressed="true"]', cs => cs.map(c => c.textContent));
    // Practice button on B heading in the script opens the B call.
    await p.goto('file://' + path.resolve(process.argv[2]) + '#script/v6'); await p.waitForTimeout(300);
    const btn = p.locator('.version:not([hidden]) h3', { hasText: 'C. The fake candidate' }).locator('xpath=following-sibling::p[1]//button');
    await btn.click(); await p.waitForTimeout(300);
    res.practiceC = { title: await title(), pressed: await p.$$eval('#l-routes .chip[aria-pressed="true"]', cs => cs.map(c => c.textContent)) };
    // An older version shows no call tabs.
    await p.goto('file://' + path.resolve(process.argv[2]) + '#live/v3'); await p.waitForTimeout(300);
    res.v3RoutesHidden = await p.$eval('#l-routes', e => e.hidden);
    res.media = await p.$$eval('audio,video', xs => xs.length);
    res.errors = errors;
    out.push(res);
    if (name === 'wide') {
      await p.goto('file://' + path.resolve(process.argv[2]) + '#live/v6'); await p.waitForTimeout(300);
      await p.locator('#l-routes .chip', { hasText: 'B ·' }).click();
      await p.locator('#l-objbar .chip', { hasText: 'Have a notetaker' }).click();
      await p.locator('#l-opts .opt', { hasText: 'They answer' }).first().click();
      await p.screenshot({ path: process.argv[3] });
    }
    await p.close();
  }
  console.log(JSON.stringify(out, null, 1));
  await b.close();
})();
