/* Run: node prototype/browser-checks.cjs [http://127.0.0.1:8765]
 * Use a disposable server state directory: this drives synthetic phases/reviews.
 * Pinned installed Playwright; no downloads, models or broker calls.
 */
const assert = require('node:assert/strict');
const os = require('node:os');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require(process.env.CHAMBER_PLAYWRIGHT || 'C:/Users/micha/.codex/tools/reel10/node_modules/playwright');
const base = process.argv[2] || 'http://127.0.0.1:8765';
const output = process.argv[3];
if(output) fs.mkdirSync(output,{recursive:true});
const phases = ['initial', 'memoranda', 'round1', 'round2', 'round3', 'ballots', 'release', 'briefs'];

(async () => {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({ viewport: { width: 1440, height: 1000 }, reducedMotion: 'reduce' });
  const page = await context.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  const api = async (path, payload) => {
    const response = await context.request.fetch(base + path, {
      method: payload ? 'POST' : 'GET',
      headers: payload ? { Origin: base, 'Content-Type': 'application/json' } : {},
      data: payload,
    });
    assert.equal(response.status(), 200, await response.text());
    return response.json();
  };
  const report = { synthetic: true, browser: browser.version(), device:{hostname:os.hostname(),os:os.type()+' '+os.release(),cpu:os.cpus()[0]?.model,node:process.version},timings_ms:{}, checks: [], limitations: [
    'Synthetic browser key events do not establish native keyboard focus order.',
    'No real screen reader, human comprehension, mobile virtual keyboard or production security verification.',
    'No real broker or model integration; local synthetic adapter only.'
  ] };
  try {
    await page.goto(base);
    await page.locator('#case-title').filter({ hasText: 'SYN' }).waitFor();
    const preparationStart=performance.now();
    await page.locator('.simulation summary').click();
    await page.locator('[data-phase="initial"]').click();
    await page.locator('#trigger-status').filter({hasText:'Acknowledged initial'}).waitFor();
    assert.deepEqual((await api('/api/projection')).completed,['initial'],'Use disposable unprocessed state');
    for (const phase of phases.slice(1, 6)) await api('/api/trigger', { phase, request_id: 'browser-' + phase, variant: 'standard' });
    report.timings_ms.six_phase_durable_preparation=performance.now()-preparationStart;
    const sealed = await context.request.get(base + '/api/artifacts/ballot-j5/v1');
    assert.equal(sealed.status(), 404);
    await page.reload();
    await page.locator('#notice').filter({ hasText: 'Prepared records loaded' }).waitFor();
    assert.equal(await page.locator('#decision').isVisible(), false);
    const projection = await api('/api/projection');
    assert.equal(projection.artifacts.filter(a => a.kind === 'clerk note').length, 18);
    assert.equal(projection.pins.length, 27);
    assert.ok(projection.annotations.some(a => a.id === 'j5-turn-v1'));
    report.checks.push('Phase completion populates 54,000-word fixture and prepared records; ballots stay sealed.');

    await page.locator('[data-view="ledger"]').click();
    const searchStart=performance.now();
    await page.locator('#search').fill('j8-round1');
    await page.locator('#view-content a').filter({hasText:'Read J8: round 1'}).waitFor();
    report.timings_ms.search=performance.now()-searchStart;
    const readerStart=performance.now();
    await page.locator('#view-content a').filter({ hasText: /Read/ }).first().click();
    await page.locator('#reader-text').filter({ hasText: '<img src=x' }).waitFor();
    report.timings_ms.reader_open=performance.now()-readerStart;
    assert.equal(await page.locator('#reader-text img, #reader-text script').count(), 0);
    assert.equal(await page.evaluate(() => window.fixtureInjected), undefined);
    report.checks.push('Exact reader displays hostile fixture text literally; no injected DOM.');
    await page.locator('#close-reader').click();
    await page.locator('#clear-filters').click();

    for (const pin of projection.pins) {
      await page.goto(base + '/#view=ledger&artifact=' + pin.artifact_id + '&version=' + pin.version + '&pin=' + pin.id);
      await page.locator('#anchor-status').filter({hasText:'Exact passage matched'}).waitFor();
      assert.equal(await page.locator('#reader-text mark').textContent(),pin.quote);
    }
    report.checks.push('All 27 browser passage highlights match exact quotes, including astral Unicode, CRLF and non-first repeated anchor.');
    await page.locator('#close-reader').click();

    await page.locator('[data-view="board"]').click();
    const replayStart=performance.now();
    await page.getByRole('button',{name:'Next review step',exact:true}).click();
    assert.equal(await page.locator('#step-jump').inputValue(),'1');
    report.timings_ms.manual_replay_next=performance.now()-replayStart;
    if(output) await page.screenshot({path:path.join(output,'browser-board-v0.2.png')});
    await page.getByRole('link', {name: 'Compare prepared J5 pair'}).first().click();
    await page.locator('#reader-heading').filter({hasText:'earlier–later'}).waitFor();
    assert.match(await page.locator('#reader-text').innerText(), /I choose B/);
    assert.match(await page.locator('#reader-text').innerText(), /rejecting A.s cost rationale/);
    assert.match(await page.locator('#reader-sources').innerText(), /not in source/);
    if(output) await page.locator('#reader').screenshot({path:path.join(output,'browser-j5-comparison-v0.2.png')});
    await page.getByRole('link', {name: 'Review proposed J5 turn'}).click();
    await page.locator('#review-action').selectOption('correct');
    await page.locator('#review-value').fill('Answer changed; cost remains reserved.');
    await page.locator('#review-reason').fill('Read both pinned passages.');
    await page.locator('#save-review').click();
    await page.locator('#review-error').filter({hasText:'Review acknowledged'}).waitFor();
    await page.reload();
    await page.locator('#review-history').filter({hasText:'Answer changed; cost remains reserved.'}).waitFor();
    assert.match(await page.locator('#annotation-detail').innerText(),/Human-corrected annotation/);
    assert.match(await page.locator('#annotation-detail').innerText(),/Answer changed; cost remains reserved\./);
    await page.locator('#annotation-detail summary').click();
    assert.match(await page.locator('#annotation-detail').innerText(),/J5 expressly moves B/);
    assert.match(await page.locator('#annotation-detail').innerText(),/Original status: proposed/);
    const unreviewedBefore=await page.locator('#record-count').innerText();
    await page.locator('#reviewed-only').check();
    assert.match(await page.locator('#record-count').innerText(),/1 visible steps/);
    assert.equal((await page.locator('#record-count').innerText()).match(/\d+ unreviewed prepared items/)[0],unreviewedBefore.match(/\d+ unreviewed prepared items/)[0]);
    assert.match(await page.locator('#view-content').innerText(),/Answer changed; cost remains reserved\./);
    await page.locator('#reviewed-only').uncheck();
    report.checks.push('Reload exposes current corrected overlay plus retained superseded original; reviewed-only limits trail while unreviewed count remains visible.');
    const saved = await api('/api/projection');
    assert.ok(saved.reviews.some(r=>r.value==='Answer changed; cost remains reserved.'));
    assert.equal(saved.annotations.find(a=>a.id==='j5-turn-v1').status,'proposed');
    report.checks.push('Prepared J5 comparison/source gap → correction → reload/history persists without changing original annotation.');
    await page.locator('#cancel-review').click();
    await page.locator('#close-reader').click();

    // Force HTTP failure in the real browser and assert recovery, not merely no crash.
    await page.getByRole('link', {name:'Compare prepared J5 pair'}).first().click();
    await page.getByRole('link', {name:'Review proposed J5 turn'}).click();
    await page.locator('#review-action').selectOption('correct');
    await page.locator('#review-value').fill('Retained failure draft');
    await page.locator('#review-reason').fill('Failure recovery check');
    await page.route('**/api/reviews', route=>route.fulfill({status:503,contentType:'application/json',body:JSON.stringify({error:'Synthetic unavailable'})}));
    await page.locator('#save-review').click();
    await page.locator('#review-error').filter({hasText:'draft is retained'}).waitFor();
    assert.equal(await page.locator('#review-value').inputValue(),'Retained failure draft');
    assert.equal((await api('/api/projection')).reviews.length,saved.reviews.length);
    await page.unroute('**/api/reviews');
    await page.locator('#save-review').click();
    await page.locator('#review-error').filter({hasText:'Review acknowledged'}).waitFor();
    assert.ok((await api('/api/projection')).reviews.some(r=>r.value==='Retained failure draft'));
    report.checks.push('Forced review HTTP 503 shows error, retains draft, leaves durable state unchanged; retry acknowledges actual server save. Mock removed.');

    const current = await api('/api/projection');
    const lastReview = current.reviews.filter(r=>r.annotation_id==='j5-turn-v1').at(-1);
    await api('/api/reviews',{annotation_id:'j5-turn-v1',base_version:'v1',action:'confirm',value:'',reason:'Competing synthetic client',previous_event_id:lastReview.id});
    await page.locator('#review-reason').fill('Draft after competing write');
    await page.locator('#save-review').click();
    await page.locator('#review-error').filter({hasText:'Stale review'}).waitFor();
    assert.equal(await page.locator('#review-reason').inputValue(),'Draft after competing write');
    await page.locator('#refresh').click();
    await page.locator('#review-history').filter({hasText:'Competing synthetic client'}).waitFor();
    assert.equal(await page.locator('#review-reason').inputValue(),'Draft after competing write');
    report.checks.push('Competing real API write yields visible 409; refresh reconciles history and retains browser draft.');
    await page.locator('#cancel-review').click();
    await page.locator('#close-reader').click();

    await page.locator('#regenerate').click();
    await page.locator('#prepare-status').filter({hasText:'Preparation acknowledged'}).waitFor();
    const regenerated=await api('/api/projection');
    assert.notEqual(regenerated.manifest.version,current.manifest.version);
    assert.ok(regenerated.history.some(h=>h.version===current.manifest.version));
    assert.equal(regenerated.reviews.length,current.reviews.length+1);
    report.checks.push('Regenerate UI preserves previous manifest and durable review history.');
    await page.locator('[data-view="ledger"]').click();

    for (const width of [1440, 1024, 768, 390, 320]) {
      await page.setViewportSize({ width, height: 1000 });
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), 'Page overflow at ' + width);
      assert.ok(await page.locator('#search').isVisible());
    }
    report.checks.push('Ledger retains controls without page overflow at 1440/1024/768/390/320 CSS px.');
    await page.setViewportSize({ width: 1440, height: 1000 });
    await api('/api/trigger', { phase: 'release', request_id: 'browser-release' });
    await api('/api/trigger', { phase: 'briefs', request_id: 'browser-briefs' });
    await page.reload();
    await page.locator('#decision').waitFor({ state: 'visible' });
    assert.match(await page.locator('#decision-content').innerText(), /5/);
    assert.match(await page.locator('#decision').innerText(), /rationale|reason/i);
    const released = await api('/api/projection');
    assert.equal(released.decision.winner, 'A');
    assert.equal(released.decision.denominator, 9);
    assert.equal(released.decision.counts.A, 5);
    assert.equal(released.decision.counts.B, 4);
    report.checks.push('Explicit release displays A5/B4 result with full denominator and reasoning caveat.');
    if(output) await page.locator('#decision').screenshot({path:path.join(output,'browser-decision-v0.2.png')});
    await page.locator('[data-view="matrix"]').click();
    await page.locator('#dimension').selectOption('reservations');
    assert.match(await page.getByRole('row').filter({has:page.getByRole('rowheader',{name:'J5',exact:true})}).innerText(),/cost judgment reserved/);
    await page.locator('#dimension').selectOption('rationale');
    assert.match(await page.getByRole('row').filter({has:page.getByRole('rowheader',{name:'J1',exact:true})}).innerText(),/omitted-clause risk/);
    await page.locator('#dimension').selectOption('scope');
    assert.match(await page.getByRole('row').filter({has:page.getByRole('rowheader',{name:'J3',exact:true})}).innerText(),/exceptional contracts/);
    report.checks.push('Final matrix retains J5 cost reservation, J1 rationale and J3 narrow scope after brief publication.');
    for (const phase of phases.slice(0,7)) await api('/api/trigger',{phase,request_id:'deadlock-'+phase,variant:'deadlock'});
    await page.locator('.simulation summary').click();
    await page.locator('#variant').selectOption('deadlock');
    await page.locator('#decision-content').filter({hasText:'Deadlock A4/B4'}).waitFor();
    assert.equal((await api('/api/projection?variant=deadlock')).decision.winner,null);
    report.checks.push('Separate deadlock attempt renders A4/B4/approved abstention with no winner.');
    for (const phase of phases.slice(0,4)) await api('/api/trigger',{phase,request_id:'partial-'+phase,variant:'partial'});
    await page.locator('#variant').selectOption('partial');
    await page.locator('#manifest').filter({hasText:'missing contribution'}).waitFor();
    const partial=await api('/api/projection?variant=partial');
    await page.locator('#retry-prepare').click();
    await page.locator('#prepare-status').filter({hasText:'Preparation acknowledged'}).waitFor();
    const retried=await api('/api/projection?variant=partial');
    assert.equal(retried.manifest.status,'partial');
    assert.deepEqual(retried.completed,partial.completed);
    assert.equal(retried.manifest.version,partial.manifest.version);
    report.checks.push('Partial retry stays honestly partial, reuses frozen manifest and never advances phase.');
    assert.deepEqual(errors, [], 'Uncaught browser exceptions');
    const serialized=JSON.stringify(report, null, 2)+'\n';
    if(output) fs.writeFileSync(path.join(output,'browser-report-v0.2.json'),serialized);
    process.stdout.write(serialized);
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
