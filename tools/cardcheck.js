// Works every flashcard in every deck: solves each activity card by clicking, and flips each flip card.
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
    await p.goto('file://' + path.resolve(process.argv[2]) + '#cards');
    await p.waitForTimeout(300);
    const decks = await p.evaluate(() => JSON.parse(document.getElementById('card-data').textContent).decks);
    const res = { name, kinds: {}, failed: [], overflow: [], missChecks: 0, missFailed: [] };
    const state = () => p.textContent('#act .state');
    const clickPick = async (scope, text) => {
      const ok = await p.evaluate(([scope, text]) => {
        const bs = [...document.querySelectorAll(scope + ' .pick')].filter(x => !x.disabled && x.lastChild.textContent === text);
        if (!bs.length) return false; bs[0].click(); return true;
      }, [scope, text]);
      if (!ok) throw new Error('no button: ' + text.slice(0, 40));
    };
    for (let di = 0; di < decks.length; di++) {
      await p.locator('#decks .chip').nth(di).click();
      for (const c of decks[di].cards) {
        const kind = c.match ? 'match' : c.order ? 'order' : c.choice ? 'choice' : c.cloze ? 'cloze' : 'flip';
        res.kinds[kind] = (res.kinds[kind] || 0) + 1;
        try {
          if (kind === 'flip') {
            if (await p.isHidden('#card') || await p.isVisible('#act')) throw new Error('flip card not shown');
            await p.click('#card');
            if (!(await p.$('#card.back'))) throw new Error('did not flip');
          } else {
            if (await p.isHidden('#act') || await p.isVisible('#card')) throw new Error('activity not shown');
            // One deliberate wrong click first, to see a miss counted.
            if (kind === 'match') {
              await clickPick('#act .col:first-child', c.match[0][0]);
              await clickPick('#act .col:last-child', c.match[1][1]);
            } else if (kind === 'order') await clickPick('#act', c.order[c.order.length - 1]);
            else if (kind === 'choice') await clickPick('#act', c.choice.options[(c.choice.answer + 1) % c.choice.options.length]);
            else {
              const blanks = [...c.cloze.text.matchAll(/\{\{(.+?)\}\}/g)].map(m => m[1]);
              const other = blanks.concat(c.cloze.extra || []).find(x => x !== blanks[0]);
              if (other) await clickPick('#act .bank', other);
            }
            res.missChecks++;
            if (!/Not that one/.test(await state())) res.missFailed.push(c.id);
            // Now solve it.
            if (kind === 'match') for (const [l, r] of c.match) { await clickPick('#act .col:first-child', l); await clickPick('#act .col:last-child', r); }
            else if (kind === 'order') for (const t of c.order) await clickPick('#act', t);
            else if (kind === 'choice') await clickPick('#act', c.choice.options[c.choice.answer]);
            else for (const m of c.cloze.text.matchAll(/\{\{(.+?)\}\}/g)) await clickPick('#act .bank', m[1]);
            const s = await state();
            if (!/^Done\. 1 miss/.test(s)) throw new Error('not done: ' + s);
            if (!(await p.$('#act .a'))) throw new Error('answer not shown when done');
          }
          if (await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1)) res.overflow.push(c.id);
        } catch (e) { res.failed.push(c.id + ': ' + e.message); }
        await p.click('#next');
      }
    }
    // Start again and Show answer on the first activity card; Got it marks it known.
    const first = decks.flatMap(d => d.cards.map(c => [d, c])).find(([d, c]) => c.match);
    if (first) {
      await p.locator('#decks .chip').nth(decks.indexOf(first[0])).click();
      for (let i = 0; i < first[0].cards.indexOf(first[1]); i++) await p.click('#next');
      await p.locator('#act .btn', { hasText: 'Show answer' }).click();
      res.showAnswer = !!(await p.$('#act .a'));
      await p.locator('#act .btn', { hasText: 'Start again' }).click();
      res.restart = /^0 of/.test(await state());
      await p.click('#know'); await p.click('#prev');
      res.known = !!(await p.$('#act .known'));
      await p.click('#again');
      if (name === 'wide') { await p.click('#prev'); await p.screenshot({ path: process.argv[3] }); }
    }
    res.media = await p.$$eval('audio,video', xs => xs.length);
    res.errors = errors;
    out.push(res);
    await p.close();
  }
  console.log(JSON.stringify(out, null, 1));
  await b.close();
})();
