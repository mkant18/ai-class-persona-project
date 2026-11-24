/* Actual local research desk, read-only browser acceptance.
 * node tests/chamber_web_browser_checks.cjs <launch.json> <local-evidence-dir> [expected-run-id]
 * Never starts inference, submits a case, saves cookies or records the launch bearer. */
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const {spawnSync} = require('node:child_process');
const {chromium} = require('C:/Users/micha/.codex/tools/reel10/node_modules/playwright');

if (![4, 5].includes(process.argv.length)) {
  console.error('Usage: node tests/chamber_web_browser_checks.cjs <launch.json> <local-evidence-dir> [expected-run-id]');
  process.exit(2);
}
const project = path.resolve(__dirname, '..');
const output = path.resolve(process.argv[3]);
const expectedRunId = process.argv[4];
if (expectedRunId !== undefined && !/^[A-Za-z0-9_-]{1,100}$/.test(expectedRunId)) {
  console.error('Expected run ID must be a valid local run identifier.');
  process.exit(2);
}
const localRuntime = path.join(project, '.chamber-runtime');
const relative = path.relative(localRuntime, output);
if (!relative || relative.startsWith('..') || path.isAbsolute(relative)) {
  console.error('Evidence directory must be a child of this project’s .chamber-runtime.');
  process.exit(2);
}
const launch = JSON.parse(fs.readFileSync(path.resolve(process.argv[2]), 'utf8'));
const entry = new URL(launch.url);
assert.equal(entry.protocol, 'http:');
assert.equal(entry.hostname, '127.0.0.1');
assert.match(entry.pathname, /^\/launch\/[A-Za-z0-9_-]+$/);
const origin = entry.origin;
const scrub = text => String(text).replaceAll(launch.url, '[local launch]').replace(/\/launch\/[A-Za-z0-9_-]+/g, '/launch/[redacted]');
const sha = value => crypto.createHash('sha256').update(value).digest('hex');
const report = {
  status: 'running', checks: [], errors: [], blockedMutations: 0, expectedRunId,
  scope: 'Real local server and existing archived records; no new case or inference request.',
  limitations: ['Provider status is observed readiness metadata, not a new model call or secure-isolation qualification.', 'Automated Chromium checks do not establish screen-reader or mobile-device acceptance.']
};
fs.mkdirSync(output, {recursive: false});

(async () => {
  const browser = await chromium.launch({headless: true});
  report.browser = browser.version();
  const context = await browser.newContext({viewport: {width: 1440, height: 1000}, reducedMotion: 'reduce'});
  await context.route(/^https?:/, async route => {
    const request = route.request();
    const url = new URL(request.url());
    if (url.origin !== origin || !['GET', 'HEAD'].includes(request.method())) {
      report.blockedMutations += request.method() === 'POST' ? 1 : 0;
      report.errors.push(url.origin !== origin ? 'Unexpected external request blocked' : 'Unexpected mutation blocked');
      return route.abort();
    }
    return route.continue();
  });
  const page = await context.newPage();
  page.on('pageerror', error => report.errors.push(scrub(error.message)));
  page.on('console', message => { if (message.type() === 'error') report.errors.push(scrub(message.text())); });
  page.on('requestfailed', request => report.errors.push(scrub(`Request failed: ${new URL(request.url()).pathname}`)));
  const check = async (name, action) => {
    try { report.checks.push({name, status: 'pass', detail: await action()}); }
    catch (error) { report.checks.push({name, status: 'fail', error: scrub(error.message)}); }
  };
  let state;
  try {
    await check('API requires launch session', async () => {
      const response = await context.request.get(origin + '/api/state');
      assert.equal(response.status(), 401);
    });
    await check('Native launch signs in and exposes actual readiness', async () => {
      await page.goto(launch.url, {waitUntil: 'networkidle'});
      assert.equal(new URL(page.url()).pathname, '/');
      const response = await context.request.get(origin + '/api/state');
      assert.equal(response.status(), 200);
      state = await response.json();
      assert.equal(state.mode, 'non-secure-research');
      assert.equal(typeof state.provider.ready, 'boolean');
      await page.waitForFunction(() => document.querySelector('#provider').textContent.includes('Provider '));
      assert.ok((await page.locator('#provider').textContent()).includes(state.provider.model));
      assert.equal(await page.locator('#start').isDisabled(), !state.provider.ready);
      assert.equal(state.provider.ready, true, 'Configured provider is not ready for a real run');
      return {model: state.provider.model, ready: state.provider.ready, status: state.provider.status};
    });
    await check('Keyboard skip link reaches main', async () => {
      await page.goto(origin + '/', {waitUntil: 'networkidle'});
      await page.keyboard.press('Tab');
      assert.equal(await page.locator(':focus').textContent(), 'Skip to research desk');
      await page.keyboard.press('Enter');
      assert.equal(await page.locator(':focus').getAttribute('id'), 'main');
    });
    await check('Required question, source fields and explicit NON-SECURE choice', async () => {
      for (const selector of ['#question', '#source-title-1', '#source-url-1', '#source-text-1', '#acknowledge']) {
        assert.equal(await page.locator(selector).evaluate(element => element.required), true);
      }
      assert.equal(await page.locator('#run-form').evaluate(form => form.checkValidity()), false);
      assert.equal(await page.locator('#acknowledge').isChecked(), false);
      await page.getByRole('button', {name: 'Use archived source packet', exact: true}).click();
      await page.waitForFunction(() => !document.querySelector('#packet-notice').hidden);
      const packetResponse = await context.request.get(origin + '/api/historical-packet');
      assert.equal(packetResponse.status(), 200);
      const packet = await packetResponse.json();
      assert.equal(await page.locator('#question').inputValue(), packet.question);
      assert.equal(await page.locator('#sources > fieldset').count(), packet.sources.length);
      assert.equal(await page.locator('#source-text-1').inputValue(), packet.sources[0].text);
      assert.match(await page.locator('#packet-notice').textContent(), /not been refreshed/);
      assert.equal(await page.locator('#run-form').evaluate(form => form.checkValidity()), false);
      // Native validation must prevent submission when the only missing field is consent.
      if (state?.provider?.ready) await page.locator('#start').click();
      assert.equal(report.blockedMutations, 0);
      return {sourceCount: packet.sources.length, questionSha256: sha(packet.question), sourceTextSha256: sha(packet.sources[0].text)};
    });
    await check('Research desk layouts at 1440px and 320px', async () => {
      for (const width of [1440, 320]) {
        await page.setViewportSize({width, height: 1000});
        await page.evaluate(() => scrollTo(0, 0));
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), `Horizontal overflow at ${width}px`);
        await page.screenshot({path: path.join(output, `desk-${width}.png`)});
      }
    });
    await check('Real archive overview and complete paired brief', async () => {
      assert.ok(state?.archives?.length, 'No real archive found');
      const archive = state.archives[0];
      assert.match(archive.id, /^[A-Za-z0-9_-]+$/);
      assert.equal(await page.locator('#archives a').first().textContent(), archive.title);
      await page.locator('#archives a').first().click();
      assert.equal(await page.locator('h1').textContent(), 'Chamber archive');
      await page.locator('main').getByRole('link', {name: `${archive.id} · open offline run overview`, exact: true}).click();
      assert.equal(await page.locator('h1').textContent(), 'Run overview');
      assert.equal(await page.locator('.question p').textContent(), archive.title);
      assert.equal(await page.locator('tbody tr').count(), 9);
      const actorLink = page.locator('tbody tr').first().getByRole('link').first();
      const actor = await actorLink.textContent();
      await actorLink.click();
      assert.equal(await page.locator('h1').textContent(), actor);
      const exported = spawnSync('python', ['-c', 'import hashlib,json,sys;from scripts.run_library import load_run;m=load_run(sys.argv[1]);e=m["briefs"][sys.argv[2]];b=e["body"];t=next(b[k] for k in ("text","rationale","content","answer") if isinstance(b.get(k),str));print(json.dumps({"sha256":hashlib.sha256(t.encode()).hexdigest(),"characters":len(t)}))', path.join(project, 'process', 'runs', archive.id), actor], {cwd: project, encoding: 'utf8'});
      assert.equal(exported.status, 0, 'Could not independently load the source archive');
      const expected = JSON.parse(exported.stdout);
      const actual = (await page.locator('.pair p[id^="brief-"]').allTextContents()).join('\n\n');
      assert.equal(sha(actual), expected.sha256);
      assert.equal(Array.from(actual).length, expected.characters);
      await page.getByRole('link', {name: 'Jump to brief', exact: true}).click();
      assert.equal(new URL(page.url()).hash, '#brief');
      await page.setViewportSize({width: 1440, height: 1000});
      await page.screenshot({path: path.join(output, 'archive-paired-brief.png')});
      return {archiveId: archive.id, actor, briefCharacters: expected.characters, briefSha256: expected.sha256};
    });
    const completedRun = expectedRunId
      ? state?.runs?.find(run => run.id === expectedRunId)
      : state?.runs?.find(run => ['complete', 'completed'].includes(run.state));
    if (expectedRunId || completedRun) await check('Complete live run preserves every ballot and full brief in paired reading', async () => {
      assert.ok(completedRun, `Expected run ${expectedRunId} is absent from the actual server`);
      assert.ok(['complete', 'completed'].includes(completedRun.state), `Selected run is not complete: ${completedRun.state}`);
      assert.ok(['closed', 'deadlocked'].includes(completedRun.phase), `Selected run is not terminal: ${completedRun.phase}`);
      const response = await context.request.get(origin + '/api/runs/' + encodeURIComponent(completedRun.id));
      assert.equal(response.status(), 200);
      const run = await response.json();
      assert.equal(run.id, expectedRunId || completedRun.id);
      assert.ok(['complete', 'completed'].includes(run.state), `Selected run detail is not complete: ${run.state}`);
      assert.ok(['closed', 'deadlocked'].includes(run.phase), `Selected run detail is not terminal: ${run.phase}`);
      const tally = run.tally || run.result?.tally;
      const ballots = tally.ballots;
      const actors = Object.keys(ballots);
      assert.equal(actors.length, 9);
      const briefs = new Map(run.events.filter(event => event.kind === 'brief').map(event => [event.actor, event.body]));
      await page.goto(origin + '/#run=' + encodeURIComponent(run.id), {waitUntil: 'networkidle'});
      await page.waitForSelector('#paired-reading:not([hidden])');
      assert.equal(await page.locator('.justice-pair').count(), actors.length);
      if (tally.author) assert.equal(await page.locator('.justice-pair').first().getAttribute('data-actor'), tally.author);
      const checks = [];
      for (const actor of actors) {
        assert.match(actor, /^[A-Za-z0-9_-]+$/);
        const pair = page.locator(`[data-actor="${actor}"]`);
        assert.equal(await pair.locator('.ballot-rationale').textContent(), ballots[actor].rationale);
        if (briefs.has(actor)) {
          assert.equal(await pair.locator('.brief-text').textContent(), briefs.get(actor).text);
          assert.equal(await pair.locator('.brief-text').isVisible(), true);
        }
        checks.push({actor, rationaleSha256: sha(ballots[actor].rationale), briefSha256: briefs.has(actor) ? sha(briefs.get(actor).text) : null});
      }
      if (run.phase === 'deadlocked') {
        assert.equal(briefs.size, 0);
        assert.equal(await page.locator('.brief-text').count(), 0);
        assert.match(await page.locator('#paired-notice').textContent(), /No winning answer or winning brief/);
      } else {
        assert.equal(briefs.size, 9);
        const candidate = run.events.find(event => event.kind === 'candidate' && event.body.id === tally.answer);
        assert.equal(await page.locator('.operative-answer').textContent(), candidate.body.answer);
      }
      assert.equal(await page.locator('#chronological-record').getAttribute('open'), null);
      assert.equal(await page.locator('#run-events article').count(), run.events.length);
      await page.locator('#paired-heading').scrollIntoViewIfNeeded();
      await page.screenshot({path: path.join(output, 'live-paired-reading.png')});
      return {runId: run.id, phase: run.phase, pairs: checks};
    });
    const auditedRuns = (state?.runs || []).filter(run => run.content_audit);
    if (auditedRuns.length) await check('Saved coordinator audit warnings preserve affected editions for inspection', async () => {
      const checked = [];
      for (const saved of auditedRuns) {
        assert.match(saved.id, /^live-[a-f0-9]{32}$/);
        const response = await context.request.get(origin + '/api/runs/' + saved.id);
        assert.equal(response.status(), 200);
        const run = await response.json();
        const audit = run.content_audit;
        assert.deepEqual(audit, saved.content_audit);
        if (audit.status === 'content-rejected') {
          const exportPath = path.join(path.dirname(path.resolve(process.argv[2])), 'runs', saved.id, 'export.json');
          assert.equal(sha(fs.readFileSync(exportPath)), audit.export_sha256);
        }
        await page.goto(origin + '/?audit-view=' + encodeURIComponent(saved.id) + '#run=' + encodeURIComponent(saved.id), {waitUntil: 'networkidle'});
        await page.waitForSelector('#run-audit:not([hidden])');
        const label = audit.status === 'content-rejected' ? 'Content audit failed' : 'Content audit warning unverified';
        assert.ok((await page.locator('#run-audit').textContent()).includes(audit.reason));
        assert.ok((await page.locator('#run-audit').textContent()).includes(label));
        assert.equal(await page.locator('#run-audit > *').count(), 0);
        assert.ok((await page.locator('#runs button[aria-current="true"]').locator('..').textContent()).includes(label));
        if (run.state === 'complete') assert.match(await page.locator('#run-status').textContent(), /^Protocol complete/);
        for (const [actor, ballot] of Object.entries(run.tally?.ballots || {})) {
          assert.match(actor, /^[A-Za-z0-9_-]+$/);
          assert.equal(await page.locator(`[data-actor="${actor}"] .ballot-rationale`).textContent(), ballot.rationale);
        }
        await page.locator('#run-audit').scrollIntoViewIfNeeded();
        await page.screenshot({path: path.join(output, `audit-${saved.id}.png`)});
        checked.push({runId: run.id, status: audit.status, exportSha256: audit.export_sha256 || null});
      }
      return checked;
    });
    await check('No browser errors or inference mutations', async () => {
      assert.equal(report.blockedMutations, 0);
      assert.deepEqual(report.errors, []);
    });
    report.status = report.checks.every(item => item.status === 'pass') ? 'passed' : 'failed';
  } finally {
    await browser.close();
    fs.writeFileSync(path.join(output, 'report.json'), JSON.stringify(report, null, 2) + '\n');
  }
  console.log(JSON.stringify({status: report.status, checks: report.checks.length, evidence: output}));
  if (report.status !== 'passed') process.exitCode = 1;
})().catch(error => { console.error(scrub(error.message)); process.exitCode = 1; });
