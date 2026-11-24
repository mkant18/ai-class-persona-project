'use strict';

const $ = id => document.getElementById(id);
const terminal = new Set(['completed', 'complete', 'closed', 'deadlocked', 'failed', 'blocked', 'paused', 'interrupted', 'unknown']);
let state = null;
let selectedId = null;
let sourceSerial = 0;
let pendingSubmission = null;
let submitting = false;
let refreshing = false;
let pollTimer = null;
let detailSignature = '';
let resumeRequest = null;
let pendingJustice = null;

function node(tag, text, className) {
  const element = document.createElement(tag);
  if (text !== undefined) element.textContent = String(text ?? '');
  if (className) element.className = className;
  return element;
}

async function api(path, payload) {
  const options = {credentials: 'same-origin', cache: 'no-store', headers: {Accept: 'application/json'}};
  if (payload !== undefined) {
    options.method = 'POST';
    options.headers['Content-Type'] = 'application/json';
    options.headers['X-Chamber-Request'] = '1';
    options.body = JSON.stringify(payload);
  }
  let response;
  try { response = await fetch(path, options); }
  catch { throw new Error('The local server could not be reached. Your draft is retained. Reopen the launcher if it stopped.'); }
  let result;
  try { result = await response.json(); }
  catch { throw new Error('The server returned an unreadable response. No success has been assumed.'); }
  if (!response.ok) {
    const error = new Error(response.status === 401
      ? 'This browser is not signed in to the local workspace. Reopen the app using its launcher.'
      : typeof result.error === 'string' ? result.error : `Request failed (${response.status}).`);
    error.status = response.status;
    throw error;
  }
  return result;
}

function showError(message) {
  $('app-error').textContent = message;
  $('app-error').hidden = !message;
}

function sourceField(container, label, type, id, value) {
  const wrapper = node('div');
  const caption = node('label', label);
  caption.htmlFor = id;
  const input = document.createElement(type);
  input.id = id;
  input.required = true;
  if (type === 'textarea') input.rows = 7;
  input.value = value || '';
  wrapper.append(caption, input);
  container.append(wrapper);
  return input;
}

function addSource(source = {}) {
  const serial = ++sourceSerial;
  const group = node('fieldset', undefined, 'source');
  group.append(node('legend', `Source ${serial}`));
  const fields = node('div', undefined, 'source-fields');
  const title = sourceField(fields, 'Title', 'input', `source-title-${serial}`, source.title);
  title.dataset.field = 'title';
  title.maxLength = 2000;
  const url = sourceField(fields, 'URL or source locator', 'input', `source-url-${serial}`, source.url || source.locator);
  url.dataset.field = 'url';
  url.maxLength = 4000;
  group.append(fields);
  const readScope = sourceField(group, 'Captured scope', 'select', `source-scope-${serial}`);
  readScope.dataset.field = 'read_scope';
  for (const [value, label] of [['excerpt', 'Excerpt'], ['partial text', 'Partial text'], ['full text', 'Full text']]) {
    const option = node('option', label);
    option.value = value;
    readScope.append(option);
  }
  if (source.read_scope && !Array.from(readScope.options).some(option => option.value === source.read_scope)) {
    const recorded = node('option', source.read_scope);
    recorded.value = source.read_scope;
    readScope.append(recorded);
  }
  readScope.value = source.read_scope || 'excerpt';
  const text = sourceField(group, 'Captured text or clearly labeled source notes', 'textarea', `source-text-${serial}`, source.text);
  text.dataset.field = 'text';
  const actions = node('div', undefined, 'source-actions');
  const remove = node('button', 'Remove source');
  remove.type = 'button';
  remove.addEventListener('click', () => {
    group.remove();
    if (!$('sources').children.length) addSource();
  });
  actions.append(remove);
  group.append(actions);
  $('sources').append(group);
}

function draftSources() {
  return Array.from($('sources').children, group => Object.fromEntries(
    Array.from(group.querySelectorAll('[data-field]'), input => [input.dataset.field, input.value])));
}

function updateStart() {
  $('start').disabled = submitting || !state?.provider?.ready;
  $('start').textContent = submitting ? 'Starting…' : pendingSubmission ? 'Retry same submission' : 'Freeze inputs and start';
  $('draft-fields').disabled = submitting || Boolean(pendingSubmission);
  $('historical').disabled = submitting || Boolean(pendingSubmission);
}

function safeLocalLink(raw) {
  try {
    const url = new URL(raw, location.origin);
    return url.origin === location.origin && url.pathname.startsWith('/library/') ? url.pathname + url.search + url.hash : null;
  } catch { return null; }
}

function renderState(value) {
  state = value;
  const provider = value.provider || {};
  $('provider').textContent = [provider.ready ? 'Provider available' : 'Provider unavailable', provider.model, provider.status, provider.reason].filter(Boolean).join(' · ');
  $('connection-status').textContent = value.limitations || 'Connected to the local research workspace.';
  const archives = $('archives');
  archives.replaceChildren();
  for (const archive of value.archives || []) {
    const item = node('li');
    const path = safeLocalLink(archive.url);
    if (path) {
      const link = node('a', archive.title || archive.id);
      link.href = path;
      item.append(link);
    } else item.append(node('span', archive.title || archive.id), node('small', 'Reader link unavailable'));
    archives.append(item);
  }
  if (!archives.children.length) archives.append(node('li', 'No archived hearings are available.'));
  const runs = $('runs');
  runs.replaceChildren();
  for (const run of value.runs || []) {
    const item = node('li');
    const button = node('button', run.question || run.id);
    button.type = 'button';
    button.setAttribute('aria-current', String(run.id === selectedId));
    button.addEventListener('click', () => selectRun(run.id));
    item.append(button, node('small', [run.content_audit && run.state === 'complete' ? 'Protocol complete' : run.state,
      run.phase, Number.isInteger(run.completed_stages) ? `${run.completed_stages} accepted stages` : '',
      auditLabel(run.content_audit)].filter(Boolean).join(' · ')));
    runs.append(item);
  }
  if (!runs.children.length) runs.append(node('li', 'No runs started here yet.'));
  updateStart();
}

function textBody(body) {
  if (typeof body === 'string') return body;
  if (body === null || body === undefined) return '';
  if (!Array.isArray(body) && typeof body === 'object') {
    return Object.entries(body).map(([key, value]) => {
      const label = key.replaceAll('_', ' ');
      const text = typeof value === 'string' ? value : JSON.stringify(value, null, 2);
      return key === 'body' ? text : `${label}: ${text}`;
    }).join('\n\n');
  }
  return JSON.stringify(body, null, 2);
}

function auditLabel(audit) {
  if (!audit) return '';
  return audit.status === 'content-rejected' ? 'Content audit failed' : 'Content audit warning unverified';
}

function candidateAnswers(events) {
  return new Map(events.filter(event => (event.kind || event.operation) === 'candidate'
    && typeof event.body?.id === 'string' && typeof event.body?.answer === 'string')
    .map(event => [event.body.id, event.body.answer]));
}

function renderTally(tally, events) {
  const target = $('run-tally');
  target.replaceChildren();
  if (!tally) return;
  const box = node('div', undefined, 'tally');
  box.append(node('h3', tally.answer === null || tally.deadlock ? 'No strict majority' : 'Recorded selection'));
  const list = node('dl');
  for (const [label, value] of [['Answer', tally.answer ?? 'None'], ['Selected author', tally.author ?? 'None'], ['Counts', textBody(tally.counts)], ['Denominator', tally.denominator ?? 'Not recorded']]) {
    list.append(node('dt', label), node('dd', value));
  }
  box.append(list);
  if (tally.answer !== null && tally.answer !== undefined) {
    const answer = candidateAnswers(events).get(tally.answer);
    box.append(node('h4', 'Selected operative answer'), node('div',
      answer ?? 'The exact candidate text is not available in this released record.', 'record-body operative-answer'));
  }
  box.append(node('p', 'A majority selects an answer; it does not establish a shared rationale, a finding or a probability.', 'help'));
  target.append(box);
}

function renderPairs(run, tally) {
  const terminalRun = ['closed', 'deadlocked'].includes(run.phase) || ['complete', 'completed'].includes(run.state);
  const ballots = tally?.ballots;
  const actors = ballots && typeof ballots === 'object' && !Array.isArray(ballots) ? Object.keys(ballots) : [];
  const section = $('paired-reading');
  section.hidden = !terminalRun || !actors.length;
  $('justice-links').replaceChildren();
  $('justice-pairs').replaceChildren();
  if (section.hidden) return;
  const deadlocked = run.phase === 'deadlocked' || tally.answer === null;
  $('paired-notice').textContent = deadlocked
    ? 'The hearing deadlocked. No winning answer or winning brief was produced. Every released ballot rationale is preserved below.'
    : 'Read each actual ballot alongside its complete separate brief. The selected author appears first. Agreement on the answer does not imply agreement on the rationale.';
  const briefs = new Map((run.events || []).filter(event => (event.kind || event.operation) === 'brief')
    .map(event => [event.actor, event]));
  const ordered = tally.author && actors.includes(tally.author)
    ? [tally.author, ...actors.filter(actor => actor !== tally.author)] : actors;
  for (const actor of ordered) {
    const ballot = ballots[actor];
    const brief = briefs.get(actor);
    const article = node('article', undefined, 'record justice-pair');
    article.id = `pair-${encodeURIComponent(actor)}`;
    article.dataset.actor = actor;
    article.tabIndex = -1;
    const link = node('a', actor);
    link.href = `#run=${encodeURIComponent(run.id)}&justice=${encodeURIComponent(actor)}`;
    link.addEventListener('click', event => {
      event.preventDefault();
      history.replaceState(null, '', link.getAttribute('href'));
      article.scrollIntoView({block: 'start'});
      article.focus({preventScroll: true});
    });
    $('justice-links').append(link);
    article.append(node('h4', actor), node('p',
      [actor === tally.author ? 'Selected author' : '', typeof brief?.body?.kind === 'string' ? `${brief.body.kind} brief` : ''].filter(Boolean).join(' · '), 'record-meta'));
    const vote = node('section', undefined, 'paired-ballot');
    vote.append(node('h5', 'Ballot'), node('p', `Answer: ${ballot.answer ?? 'Abstention'} · Author nomination: ${ballot.nomination ?? 'None'}`, 'record-meta'),
      node('h5', 'Ballot rationale'), node('div', ballot.rationale, 'record-body ballot-rationale'));
    article.append(vote);
    if (typeof brief?.body?.text === 'string') {
      const opinion = node('section', undefined, 'paired-brief');
      opinion.append(node('h5', `Full ${brief.body.kind || 'recorded'} brief`),
        node('div', brief.body.text, 'record-body brief-text'));
      article.append(opinion);
    } else if (!deadlocked) article.append(node('p', 'No corresponding brief is available in the released record.', 'empty'));
    $('justice-pairs').append(article);
  }
}

function renderDetail(run) {
  $('run-detail').hidden = false;
  $('run-heading').textContent = run.id;
  $('run-question').textContent = run.question;
  $('run-status').textContent = [run.content_audit && run.state === 'complete' ? 'Protocol complete' : run.state,
    run.phase, Number.isInteger(run.completed_stages) ? `${run.completed_stages} accepted stages` : ''].filter(Boolean).join(' · ');
  $('run-error').hidden = !run.error;
  $('run-error').textContent = run.error || '';
  $('run-audit').hidden = !run.content_audit;
  $('run-audit').textContent = run.content_audit
    ? `${auditLabel(run.content_audit)}. ${run.content_audit.reason} Original records remain available below; this is a coordinator audit, not Michael’s claim disposition.` : '';
  $('resume').hidden = !(run.can_resume === true || (run.can_resume !== false && ['paused', 'interrupted'].includes(run.state)));
  const tally = run.tally || run.result?.tally;
  renderTally(tally, run.events || []);
  renderPairs(run, tally);
  const sources = $('run-sources');
  sources.replaceChildren();
  for (const source of run.sources || []) {
    const record = node('article', undefined, 'source-record');
    record.append(node('h4', [source.id, source.title].filter(Boolean).join(' · ')),
      node('p', [source.url || source.locator, source.read_scope].filter(Boolean).join(' · '), 'record-meta'),
      node('div', source.text, 'record-body'));
    sources.append(record);
  }
  if (!sources.children.length) sources.append(node('p', 'No source records are available.', 'empty'));
  const attempts = node('ol', undefined, 'attempt-list');
  for (const attempt of run.attempts || []) {
    const details = [attempt.stage, attempt.state, attempt.model];
    for (const key of ['failure', 'live_failure']) {
      if (typeof attempt[key] === 'string' && /^[A-Za-z0-9_-]{1,100}$/.test(attempt[key])) {
        details.push(`${key === 'failure' ? 'Failure' : 'Live validation'}: ${attempt[key]}`);
      }
    }
    if (Number.isSafeInteger(attempt.output_bytes) && attempt.output_bytes >= 0) {
      details.push(`Output: ${attempt.output_bytes} bytes`);
    }
    attempts.append(node('li', details.filter(Boolean).join(' · ')));
  }
  $('run-attempts').replaceChildren(attempts.children.length ? attempts : node('p', 'No stage attempts recorded yet.', 'empty'));
  const events = $('run-events');
  events.replaceChildren();
  for (const event of run.events || []) {
    const record = node('article', undefined, 'record');
    record.append(node('h4', [event.id !== undefined ? `Record ${event.id}` : '', event.actor, event.operation || event.kind].filter(Boolean).join(' · ')),
      node('p', [event.phase, event.round !== undefined ? `Round ${event.round}` : '', event.channel].filter(Boolean).join(' · '), 'record-meta'),
      node('div', textBody(event.body), 'record-body'));
    events.append(record);
  }
  if (!events.children.length) events.append(node('p', 'No released records yet. This page will update as the saved run advances.', 'empty'));
}

async function loadDetail(focus = false) {
  if (!selectedId) return;
  const id = selectedId;
  const run = await api(`/api/runs/${encodeURIComponent(id)}`);
  if (id !== selectedId) return;
  const signature = JSON.stringify(run);
  if (signature !== detailSignature) {
    renderDetail(run);
    detailSignature = signature;
  }
  const justice = pendingJustice && document.getElementById(`pair-${encodeURIComponent(pendingJustice)}`);
  if (justice) { justice.focus(); pendingJustice = null; }
  else if (focus) $('run-heading').focus();
}

async function selectRun(id) {
  selectedId = id;
  detailSignature = '';
  resumeRequest = null;
  pendingJustice = null;
  history.replaceState(null, '', `#run=${encodeURIComponent(id)}`);
  if (state) renderState(state);
  try { await loadDetail(true); showError(''); schedulePoll(); }
  catch (error) { clearTimeout(pollTimer); showError(error.message); }
}

function schedulePoll() {
  clearTimeout(pollTimer);
  if ((state?.runs || []).some(run => !terminal.has(run.state))) pollTimer = setTimeout(() => refresh(), 3000);
}

async function refresh() {
  if (refreshing) return;
  refreshing = true;
  clearTimeout(pollTimer);
  $('refresh').disabled = true;
  try {
    renderState(await api('/api/state'));
    await loadDetail();
    showError('');
    schedulePoll();
  } catch (error) {
    showError(error.message);
    $('connection-status').textContent = 'Updates paused. Refresh to reconnect.';
    if (state?.provider) state.provider.ready = false;
    updateStart();
  } finally { refreshing = false; $('refresh').disabled = false; }
}

$('add-source').addEventListener('click', () => addSource());
$('refresh').addEventListener('click', refresh);
$('historical').addEventListener('click', async () => {
  $('historical').disabled = true;
  try {
    const packet = await api('/api/historical-packet');
    if (typeof packet.question !== 'string' || !Array.isArray(packet.sources) || !packet.sources.length) throw new Error('The recorded source packet is unavailable. Your draft has been retained.');
    $('question').value = packet.question;
    $('sources').replaceChildren();
    sourceSerial = 0;
    for (const source of packet.sources) addSource(source);
    $('acknowledge').checked = false;
    $('packet-notice').textContent = 'Loaded captured historical material. Sources have not been refreshed; preserve their recorded dates and read limits. Starting creates a new run and leaves the archive unchanged.';
    $('packet-notice').hidden = false;
    $('question').focus();
    showError('');
  } catch (error) { showError(error.message); }
  finally { updateStart(); }
});

$('run-form').addEventListener('submit', async event => {
  event.preventDefault();
  if (submitting || !state?.provider?.ready) return;
  if (!pendingSubmission) {
    if (!$('run-form').reportValidity()) return;
    pendingSubmission = {question: $('question').value, sources: draftSources(), acknowledge_non_secure: $('acknowledge').checked, request_id: crypto.randomUUID()};
  }
  submitting = true;
  updateStart();
  $('submit-status').textContent = 'Saving the frozen inputs and requesting the run…';
  try {
    const result = await api('/api/runs', pendingSubmission);
    if (typeof result.id !== 'string' || !result.id) throw new Error('The server did not return a run ID. Retry the same submission to check its saved outcome.');
    pendingSubmission = null;
    $('acknowledge').checked = false;
    $('submit-status').textContent = `Run ${result.id} saved. Follow the persisted status below.`;
    await selectRun(result.id);
    await refresh();
  } catch (error) {
    if ([400, 422].includes(error.status)) pendingSubmission = null;
    $('submit-status').textContent = error.message + (pendingSubmission ? ' Inputs remain frozen; Retry same submission reuses its request ID.' : ' Correct the inputs and try again.');
  } finally { submitting = false; updateStart(); }
});

$('resume').addEventListener('click', async () => {
  if (!selectedId) return;
  const id = selectedId;
  resumeRequest ||= {request_id: crypto.randomUUID()};
  $('resume').disabled = true;
  try {
    await api(`/api/runs/${encodeURIComponent(id)}/resume`, resumeRequest);
    resumeRequest = null;
    await refresh();
  } catch (error) { showError(error.message); }
  finally { $('resume').disabled = false; }
});

addSource();
if (location.hash.startsWith('#run=')) {
  const fragment = new URLSearchParams(location.hash.slice(1));
  selectedId = fragment.get('run');
  pendingJustice = fragment.get('justice');
}
refresh();
