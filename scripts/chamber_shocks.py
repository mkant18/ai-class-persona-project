"""Non-voting three-shock persona run with a mandatory research skill (outline v3).

Each of the nine adopted personas gets one fresh Claude Code session, pointed at a local
Anthropic-compatible endpoint (Ollama), with the pinned academic-research-skills plugin
loaded. The persona must invoke the deep-research skill and verify citations against the
bibliographic resolvers. A pass/fail gate reads the session log afterwards. A memo that
fails the gate is not kept as a round-1 memo; its log and the failed checks are recorded.

NON-SECURE research seam, like chamber_stress.py. It does not touch the voting Chamber,
its qualification receipts or the pinned gpt-6-sol route. No ballots, tally, ranking or
automatic retry. The gate proves the skill ran; it does not prove the content is right.

  python -m scripts.chamber_shocks init-packet writing/stress-test/packet-shocks-v1.json
  python -m scripts.chamber_shocks check-install
  python -m scripts.chamber_shocks run --packet FILE --output DIR [--only builders] [--shocks 1]
  python -m scripts.chamber_shocks run ... --prompts-only   # freeze prompts, call nothing
  python -m scripts.chamber_shocks run ... --resume         # rerun only personas with no kept memo
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
from pathlib import Path

from scripts.chamber_stress import (ROOT, ROTATION, DEFAULT_LOCAL_ENDPOINT, DEFAULT_LOCAL_MODEL, PLACEHOLDER,
                                    _canonical, _sha, _write_json_new, _write_new, local_settings_from, personas)

MODE = 'non-voting-shocks-ars-v1'
PLAN = 'writing/plan/outline-three-shocks-2026-12-08-v3.md'
SHOCKS = ('1', '2', '3')
SHOCK_WORDS = {1: 'one shock', 2: 'two shocks', 3: 'three shocks'}

# The research skill is mandatory and pinned. Do not float to the repository's main branch.
ARS_REPO = 'https://github.com/imbad0202/academic-research-skills'
ARS_PIN = '140a4d60ec045f841b12718bf68f77cb14a1a4bc'  # checked out 8 Dec 2026, plugin version 3.24.5
ARS_PLUGIN_NAME = 'academic-research-skills'
SKILL_NAME = 'deep-research'
MIN_RESOLVERS = 2  # distinct bibliographic resolvers that must answer without error
RESOLVER_MARKERS = {
    'semantic-scholar': ('api.semanticscholar.org', 'semantic_scholar_client'),
    'openalex': ('api.openalex.org', 'openalex_client'),
    'crossref': ('api.crossref.org', 'crossref_client'),
    'arxiv': ('export.arxiv.org', 'arxiv_client'),
}
DEFAULT_ARS_DIR = Path.home() / '.ars' / 'academic-research-skills'
# Task and Agent let the plugin's own subagents run (unverified on Qwen); their tool calls still land in the log.
ALLOWED_TOOLS = ('Skill', 'Task', 'Agent', 'Read', 'Write', 'Edit', 'Glob', 'Grep', 'WebFetch', 'Bash(python3:*)',
                 'Bash(python:*)', 'Bash(py:*)', 'Bash(curl:*)')

PROMPT_TEMPLATE = (
    'You are the {PERSONA NAME} composite perspective described in the attached card. You do not represent real '
    'people. Below are {SHOCK COUNT} that could hit U.S. corporate legal work by 2030, each with branches, plus a map of '
    'three worlds. Assume each shock happens. Do not say whether it will. In every case except the stress question the '
    'professional duty stays with licensed lawyers.\n\n'
    'First load and follow the deep-research skill in quick mode. Do not write any argument before the skill has run.\n\n'
    'For each shock, choose the two branches that your card bears on most and name the branch you skipped. For each '
    'chosen branch write about 200 words: (1) who does the work, who checks it, and where the loss lands; (2) why, as '
    'a step by step causal chain naming actors and incentives; (3) where the map\'s predicted direction is wrong, if it '
    'is; (4) effect on junior hiring and training; (5) one signpost to watch by 2030, and what would show you were '
    'wrong.\n\n'
    'Cite every outside source with a link and write "not established" where evidence is missing. Do not invent '
    'sources or figures. Do not estimate likelihood, use probability words, rank the shocks or worlds, or say which '
    'world is closest to your card.\n\n'
    'Stress question, once: if the duty did not stay with licensed lawyers, what would change?\n\n'
    'End with two sections. "Citations": a table with one row per link and, on that row, the word verified or '
    'unverified, as reported by the skill\'s resolver check. "Methods": skill steps run, assumptions, and confirmation '
    'that you saw no other perspective\'s output. Under about 1,500 words.'
)
SYSTEM_MANDATE = (
    'MANDATORY RESEARCH STEP. Your first tool call must be the Skill tool, invoking the deep-research skill from the '
    'academic-research-skills plugin in quick mode. Then verify every citation you intend to use against the '
    'bibliographic resolvers the skill names (Semantic Scholar, OpenAlex, Crossref, arXiv) using the skill\'s own '
    'scripts or protocols. A memo produced without the skill invocation and at least two resolver checks is discarded '
    'unread. Work only in your current empty folder. You cannot see any other perspective\'s output.'
)
REQUIRED_HEADINGS = ('Citations', 'Methods')
# Reading aids for Michael only. They never reject, retry or edit an output.
COUNTABLE_PATTERNS = {
    'probability or likelihood word': r'\b(likel(y|ihood)|unlikely|probab(le|ly|ility)|odds|chance of)\b',
    'percentage': r'\d+(\.\d+)?\s?%',
    'ranking or vote': r'\b(rank(ed|ing)?|vote[sd]?|winner|best world|worst world|prefer(red)? world)\b',
    'closest-to-card comparison': r'\b(closest|most closely) (to|matches)\b',
}
URL_PATTERN = re.compile(r'https?://[^\s<>)\]|]+')
URL_TRAILING = '.,;:!?\'"*_`'


def packet_template():
    return {
        'id': 'shocks-packet-v1',
        'duty_statement': PLACEHOLDER + ': one sentence, stated once above the shocks, that the professional duty '
                          'stays with licensed lawyers except in the stress question.',
        'map': PLACEHOLDER + ': the three worlds (A scaled, B delegated, C expert bottleneck) in about 250 words each, '
                             'neutral template, no hint of likelihood.',
        'shocks': {key: {'title': PLACEHOLDER + ': Shock ' + key + ' title',
                         'text': PLACEHOLDER + ': what the shock is, its branches (labelled 1a, 1b ...), and the '
                                 'sub-questions. Conditional wording only.'} for key in SHOCKS},
        'evidence_sheet': PLACEHOLDER + ': about 450 words. Only sources you have read. One line on what each shows '
                          'and one on what it does not show. At least one source per rival explanation.',
    }


def load_packet(path):
    packet = json.loads(Path(path).read_text(encoding='utf-8'))
    if not isinstance(packet, dict) or set(packet) != {'id', 'duty_statement', 'map', 'shocks', 'evidence_sheet'}:
        raise ValueError('packet needs exactly id, duty_statement, map, shocks and evidence_sheet')
    shocks = packet['shocks']
    if not isinstance(shocks, dict) or set(shocks) != set(SHOCKS):
        raise ValueError('packet needs exactly shocks 1, 2 and 3')
    fields = [packet['id'], packet['duty_statement'], packet['map'], packet['evidence_sheet']]
    for key in SHOCKS:
        if not isinstance(shocks[key], dict) or set(shocks[key]) != {'title', 'text'}:
            raise ValueError('each shock needs exactly title and text')
        fields += [shocks[key]['title'], shocks[key]['text']]
    if any(not isinstance(field, str) or not field.strip() for field in fields):
        raise ValueError('packet fields must be nonempty text')
    if any(PLACEHOLDER in field for field in fields):
        raise ValueError('packet still has TODO placeholders; write the shocks and evidence sheet first')
    return packet


def shock_order(persona):
    """The v2.2 alphabetical rotation, applied to shocks: ABC becomes 123, BCA 231, CAB 312."""
    return ''.join({'A': '1', 'B': '2', 'C': '3'}[letter] for letter in ROTATION[persona['slug']])


def build_prompt(persona, packet, shocks=SHOCKS):
    order = [key for key in shock_order(persona) if key in shocks]
    body = '\n\n'.join('### Shock ' + key + ': ' + packet['shocks'][key]['title'] + '\n\n' + packet['shocks'][key]['text']
                       for key in order)
    template = (PROMPT_TEMPLATE.replace('{PERSONA NAME}', persona['name'])
                .replace('{SHOCK COUNT}', SHOCK_WORDS[len(order)]))
    return ('## Your card\n\n' + persona['card'].rstrip() + '\n\n'
            '## Map of three worlds\n\n' + packet['duty_statement'].strip() + '\n\n' + packet['map'].strip() + '\n\n'
            '## The shocks\n\n' + body + '\n\n'
            '## Evidence sheet\n\n' + packet['evidence_sheet'].strip() + '\n\n'
            '## Instructions\n\n' + template + '\n')


# ---------------------------------------------------------------- pinned skill checkout

def _git(path, *args):
    result = subprocess.run(['git', '-C', str(path), *args], capture_output=True, text=True, timeout=30)
    if result.returncode != 0:
        raise ValueError('git ' + ' '.join(args) + ' failed in ' + str(path) + ': ' + result.stderr.strip())
    return result.stdout.strip()


def verify_ars_checkout(path, pin=ARS_PIN):
    """The skill must be the pinned commit with no local edits; anything else is refused."""
    path = Path(path)
    if not (path / '.claude-plugin' / 'plugin.json').is_file():
        raise ValueError('no academic-research-skills plugin at ' + str(path) + '; clone ' + ARS_REPO + ' and check out '
                         + pin)
    head = _git(path, 'rev-parse', 'HEAD')
    if head != pin:
        raise ValueError('academic-research-skills is at ' + head[:12] + ', not the pinned ' + pin[:12])
    if _git(path, 'status', '--porcelain'):
        raise ValueError('academic-research-skills has local changes; the pinned commit must be unmodified')
    if not (path / SKILL_NAME / 'SKILL.md').is_file():
        raise ValueError('pinned checkout is missing ' + SKILL_NAME + '/SKILL.md')
    return head


# ---------------------------------------------------------------- the gate

def parse_events(raw):
    events = []
    for line in raw.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            value = json.loads(line)
        except ValueError:
            continue  # a non-JSON line is kept in the raw log and ignored here
        if isinstance(value, dict):
            events.append(value)
    return events


def _blocks(event):
    message = event.get('message')
    content = message.get('content') if isinstance(message, dict) else None
    return [block for block in content if isinstance(block, dict)] if isinstance(content, list) else []


def _names_skill(inputs):
    """True when the Skill call names deep-research itself, bare or plugin-qualified, not merely mentions it."""
    if not isinstance(inputs, dict):
        return False
    for key in ('skill', 'command', 'name'):
        value = inputs.get(key)
        if isinstance(value, str):
            value = value.strip().lstrip('/')
            if value == SKILL_NAME or value.endswith(':' + SKILL_NAME):
                return True
    return False


def _result_text(result):
    content = result.get('content')
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return ' '.join(str(part.get('text', '')) for part in content if isinstance(part, dict))
    return ''


def _resolvers_in(text):
    return {name for name, markers in RESOLVER_MARKERS.items() if any(marker in text for marker in markers)}


def evaluate_gate(events, memo):
    """Pass/fail over the session log and the memo. Returns {'passed': bool, 'checks': [...]}.

    Event shapes follow Claude Code's stream-json output (assistant tool_use blocks with name, id and input;
    user tool_result blocks with tool_use_id and is_error). Unverified against a live Qwen run.
    """
    uses, results = [], {}
    for index, event in enumerate(events):
        for block in _blocks(event):
            if block.get('type') == 'tool_use':
                uses.append((index, block))
            elif block.get('type') == 'tool_result':
                results[block.get('tool_use_id')] = block
    final = next((e for e in reversed(events) if e.get('type') == 'result'), None)
    checks = []

    def add(name, ok, detail):
        checks.append({'name': name, 'ok': bool(ok), 'detail': detail})

    skill_uses = [(i, b) for i, b in uses if b.get('name') == 'Skill' and _names_skill(b.get('input'))]
    loaded = [(i, b) for i, b in skill_uses if b.get('id') in results and not results[b['id']].get('is_error')]
    add('skill_invoked', loaded, 'Skill tool call for ' + SKILL_NAME + ' answered without error'
        if loaded else 'no successful Skill tool call for ' + SKILL_NAME)
    first_skill = loaded[0][0] if loaded else None
    text_before = [i for i, event in enumerate(events) if event.get('type') == 'assistant'
                   and any(b.get('type') == 'text' and b.get('text', '').strip() for b in _blocks(event))
                   and (first_skill is None or i < first_skill)]
    # Narration before the skill is allowed; a long argument before the skill is not.
    early_words = sum(len(b.get('text', '').split()) for i in text_before for b in _blocks(events[i])
                      if b.get('type') == 'text')
    add('skill_before_argument', first_skill is not None and early_words <= 150,
        'words written before the skill ran: ' + str(early_words))

    answered = {}
    for _, block in uses:
        if block.get('name') not in ('Bash', 'WebFetch'):
            continue
        result = results.get(block.get('id'))
        # An empty answer is not an answer: the pinned resolver clients have no command line entry point, so
        # running one as a script exits 0 and prints nothing.
        if result is None or result.get('is_error') or not _result_text(result).strip():
            continue
        for name in _resolvers_in(json.dumps(block.get('input', {}), ensure_ascii=False)):
            answered[name] = answered.get(name, 0) + 1
    add('resolver_calls', len(answered) >= MIN_RESOLVERS,
        'resolvers answered without error: ' + (', '.join(sorted(answered)) or 'none') + ' (need '
        + str(MIN_RESOLVERS) + ')')

    add('session_finished', bool(final) and not final.get('is_error') and final.get('subtype', 'success') == 'success',
        'final result event: ' + (str(final.get('subtype')) if final else 'missing'))

    lowered = memo.casefold()
    missing = [h for h in REQUIRED_HEADINGS if h.casefold() not in lowered]
    add('required_sections', not missing, 'missing: ' + ', '.join(missing) if missing else 'Citations and Methods present')
    urls = list(dict.fromkeys(url.rstrip(URL_TRAILING) for url in URL_PATTERN.findall(memo)))
    unmarked = [url for url in urls
                if not any(re.search(r'\b(un)?verified\b', line, re.IGNORECASE) for line in memo.splitlines()
                           if url in line)]
    add('citations_marked', bool(urls) and not unmarked,
        (str(len(urls)) + ' links; unmarked: ' + (', '.join(unmarked[:5]) or 'none')) if urls else 'memo has no links')
    return {'passed': all(c['ok'] for c in checks), 'checks': checks}


def review_flags(text):
    flags = {'missing_headings': [h for h in REQUIRED_HEADINGS if h.casefold() not in text.casefold()]}
    for label, pattern in COUNTABLE_PATTERNS.items():
        found = sorted({match.group(0) for match in re.finditer(pattern, text, re.IGNORECASE)})
        if found:
            flags[label] = found
    flags['words'] = len(text.split())
    return flags


# ---------------------------------------------------------------- one persona session

def anthropic_base(endpoint):
    """Ollama's Anthropic-compatible API sits at the server root, not under /v1."""
    parts = urllib.parse.urlsplit(endpoint)
    return urllib.parse.urlunsplit((parts.scheme, parts.netloc, '', '', ''))


def session_env(endpoint, model, config_dir, environ=os.environ):
    keep = {'CLAUDE_CODE_GIT_BASH_PATH'}  # Windows: Claude Code needs Git Bash and may only find it through this
    env = {k: v for k, v in environ.items()
           if k in keep or not (k.startswith(('ANTHROPIC_', 'CLAUDE_')) or k == 'CLAUDECODE')}
    base = anthropic_base(endpoint)
    host = urllib.parse.urlsplit(endpoint).hostname or 'localhost'
    env.update({'ANTHROPIC_BASE_URL': base, 'ANTHROPIC_AUTH_TOKEN': 'ollama', 'ANTHROPIC_API_KEY': '',
                'ANTHROPIC_MODEL': model, 'ANTHROPIC_SMALL_FAST_MODEL': model,
                'ANTHROPIC_DEFAULT_HAIKU_MODEL': model, 'ANTHROPIC_DEFAULT_SONNET_MODEL': model,
                'ANTHROPIC_DEFAULT_OPUS_MODEL': model, 'CLAUDE_CODE_SUBAGENT_MODEL': model,
                'CLAUDE_CONFIG_DIR': str(config_dir), 'CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC': '1',
                # Blindness: no CLAUDE.md or auto memory from the user or any parent folder reaches the persona.
                'CLAUDE_CODE_DISABLE_CLAUDE_MDS': '1', 'CLAUDE_CODE_DISABLE_AUTO_MEMORY': '1'})
    # The local model must not go through a proxy; the resolvers still may.
    no_proxy = ','.join(part for part in (environ.get('NO_PROXY', ''), 'localhost', '127.0.0.1', host) if part)
    env['NO_PROXY'] = env['no_proxy'] = no_proxy
    return env


def session_command(claude_bin, ars_dir, model, max_turns):
    return [claude_bin, '-p', '--output-format', 'stream-json', '--verbose', '--model', model,
            '--plugin-dir', str(ars_dir), '--append-system-prompt', SYSTEM_MANDATE,
            '--allowedTools', ' '.join(ALLOWED_TOOLS), '--permission-mode', 'default', '--max-turns', str(max_turns)]


def resolve_claude(claude_bin):
    """Full path to the claude command. On Windows an npm install is claude.cmd, which a bare name will not start."""
    found = shutil.which(str(claude_bin))
    if not found:
        raise ValueError('claude command not found: ' + str(claude_bin) + '; install Claude Code or pass --claude-bin')
    return found


def _text(value):
    return value.decode('utf-8', 'replace') if isinstance(value, bytes) else (value or '')


def subprocess_runner(command, env, cwd, prompt, timeout):
    try:
        result = subprocess.run(command, input=prompt, capture_output=True, text=True, encoding='utf-8',
                                errors='replace', env=env, cwd=str(cwd), timeout=timeout)
    except subprocess.TimeoutExpired as error:
        # Keep what the session wrote before the timeout; the gate then fails on the missing final result.
        return _text(error.stdout), -1, 'timed out after ' + str(timeout) + ' seconds. ' + _text(error.stderr)
    return result.stdout, result.returncode, result.stderr


def final_memo(events):
    final = next((e for e in reversed(events) if e.get('type') == 'result'), None)
    text = final.get('result') if final else None
    return text if isinstance(text, str) else ''


def _attempt_number(out, slug):
    """Counts logs as well as failures, so an attempt interrupted after its log was written is not reused."""
    seen = [0]
    for folder, suffix in (('logs', '.jsonl'), ('failures', '.json')):
        for path in (out / folder).glob(slug + '-attempt-*' + suffix) if (out / folder).is_dir() else ():
            number = path.name[len(slug + '-attempt-'):-len(suffix)]
            if number.isdigit():
                seen.append(int(number))
    return max(seen) + 1


def run(packet_path, output, *, ars_dir=DEFAULT_ARS_DIR, endpoint=DEFAULT_LOCAL_ENDPOINT, model=DEFAULT_LOCAL_MODEL,
        claude_bin='claude', max_turns=60, timeout=3600, prompts_only=False, resume=False, only=None,
        shocks=SHOCKS, runner=subprocess_runner, root=ROOT, log=print, verify_ars=True, work_root=None):
    packet = load_packet(packet_path)
    out = Path(output)
    people = personas(root)
    if only:
        people = [p for p in people if p['slug'] in only]
        if len(people) != len(only):
            raise ValueError('unknown persona in --only')
    shocks = tuple(shocks)
    if not shocks or any(key not in SHOCKS for key in shocks):
        raise ValueError('--shocks takes some of 1, 2, 3')
    pin = verify_ars_checkout(ars_dir) if verify_ars else ARS_PIN
    if not prompts_only and runner is subprocess_runner:
        claude_bin = resolve_claude(claude_bin)
    prompts = {p['slug']: build_prompt(p, packet, shocks) for p in people}
    manifest = {
        'mode': MODE, 'plan': PLAN, 'packet_id': packet['id'], 'packet_sha256': _sha(_canonical(packet)),
        'shocks': list(shocks), 'model': model, 'endpoint': endpoint,
        'skill': {'repo': ARS_REPO, 'commit': pin, 'plugin': ARS_PLUGIN_NAME, 'skill': SKILL_NAME,
                  'min_resolvers': MIN_RESOLVERS, 'allowed_tools': list(ALLOWED_TOOLS), 'max_turns': max_turns},
        'prompt_template_sha256': _sha(PROMPT_TEMPLATE), 'system_mandate_sha256': _sha(SYSTEM_MANDATE),
        'personas': [{'slug': p['slug'], 'name': p['name'], 'card_sha256': p['card_sha256'],
                      'shock_order': ''.join(k for k in shock_order(p) if k in shocks),
                      'prompt_sha256': _sha(prompts[p['slug']])} for p in people],
        'rules': 'One blind round. Fresh Claude Code session, config folder and empty working folder per persona. '
                 'The deep-research skill is mandatory and checked by a gate on the session log. A failed gate keeps '
                 'no memo, records the checks, and never retries automatically. No ballots, tally, ranking or Round 2.',
    }
    if resume:
        existing = json.loads((out / 'manifest.json').read_text(encoding='utf-8'))
        if existing != manifest:
            raise ValueError('resume refused: packet, model, skill pin, cards or prompt changed since this run started')
    else:
        if out.exists():
            raise FileExistsError('output directory already exists; use a new one or --resume')
        _write_json_new(out / 'manifest.json', manifest)
        _write_new(out / 'packet.json', json.dumps(packet, ensure_ascii=False, indent=2) + '\n')
        for p in people:
            _write_new(out / 'prompts' / (p['slug'] + '.txt'), prompts[p['slug']])
    if prompts_only:
        log(json.dumps({'prompts_written': len(people), 'output': str(out)}))
        return {'manifest': manifest, 'failed': []}
    failed = []
    for p in people:
        slug = p['slug']
        memo_path = out / 'round1' / (slug + '.md')
        if memo_path.exists():
            log(json.dumps({'persona': slug, 'status': 'memo already kept, not called again'}))
            continue
        attempt = _attempt_number(out, slug)
        # The working folder sits outside the repository and outside the output folder, so the session cannot find
        # other personas' memos next to it or pick up a parent CLAUDE.md. Blindness depends on it.
        work = Path(tempfile.mkdtemp(prefix='shocks-' + slug + '-attempt-' + str(attempt) + '-', dir=work_root))
        config = work / '.claude-config'
        folder = work / 'cwd'
        folder.mkdir()
        config.mkdir()
        started = time.time()
        try:
            stdout, code, stderr = runner(session_command(claude_bin, ars_dir, model, max_turns),
                                          session_env(endpoint, model, config), folder, prompts[slug], timeout)
        except (OSError, subprocess.TimeoutExpired) as error:
            stdout, code, stderr = '', -1, 'session did not complete: ' + str(error)
        log_name = slug + '-attempt-' + str(attempt) + '.jsonl'
        _write_new(out / 'logs' / log_name, stdout)
        events = parse_events(stdout)
        memo = final_memo(events)
        gate = evaluate_gate(events, memo)
        if code != 0:
            gate['checks'].append({'name': 'exit_code', 'ok': False, 'detail': 'claude exited ' + str(code) + ': '
                                   + stderr.strip()[-300:]})
            gate['passed'] = False
        receipt = {'persona': slug, 'attempt': attempt, 'prompt_sha256': _sha(prompts[slug]),
                   'log': 'logs/' + log_name, 'log_sha256': _sha(stdout), 'seconds': round(time.time() - started, 1),
                   'gate': gate, 'model': model, 'ars_commit': pin, 'work_folder': str(work)}
        if gate['passed']:
            receipt['output_sha256'] = _sha(memo)
            receipt['review_flags'] = review_flags(memo)
            _write_new(memo_path, memo if memo.endswith('\n') else memo + '\n')
            _write_json_new(out / 'receipts' / (slug + '.json'), receipt)
            log(json.dumps({'persona': slug, 'attempt': attempt, 'gate': 'passed',
                            'words': receipt['review_flags']['words'], 'seconds': receipt['seconds']}))
        else:
            _write_json_new(out / 'failures' / (slug + '-attempt-' + str(attempt) + '.json'), receipt)
            failed.append(slug)
            log(json.dumps({'persona': slug, 'attempt': attempt, 'gate': 'FAILED',
                            'failed_checks': [c['name'] for c in gate['checks'] if not c['ok']]}))
    return {'manifest': manifest, 'failed': failed}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest='command', required=True)
    init = commands.add_parser('init-packet', help='write a blank shocks packet to fill in')
    init.add_argument('path', type=Path)
    check = commands.add_parser('check-install', help='check the pinned skill checkout and the claude command')
    check.add_argument('--ars-dir', type=Path)
    check.add_argument('--claude-bin', default='claude')
    go = commands.add_parser('run', help='run or freeze the persona sessions')
    go.add_argument('--packet', type=Path, required=True)
    go.add_argument('--output', type=Path, required=True)
    go.add_argument('--ars-dir', type=Path, help='pinned academic-research-skills checkout (default ~/.ars/..., or ARS_DIR)')
    go.add_argument('--endpoint', help='local server base URL ending in /v1 (default: configured)')
    go.add_argument('--model', help='exact local model name (default: configured)')
    go.add_argument('--claude-bin', default='claude')
    go.add_argument('--only', nargs='+', help='run only these persona slugs (test run)')
    go.add_argument('--shocks', nargs='+', choices=SHOCKS, default=list(SHOCKS), help='default: 1 2 3')
    go.add_argument('--max-turns', type=int, default=60)
    go.add_argument('--timeout', type=int, default=3600, help='seconds per persona session')
    go.add_argument('--prompts-only', action='store_true')
    go.add_argument('--resume', action='store_true', help='rerun only personas with no kept memo; inputs must match')
    args = parser.parse_args(argv)
    ars_dir = Path(getattr(args, 'ars_dir', None) or os.environ.get('ARS_DIR') or DEFAULT_ARS_DIR)
    try:
        if args.command == 'init-packet':
            _write_json_new(args.path, packet_template())
            print('Wrote ' + str(args.path) + '. Replace every TODO before running.')
        elif args.command == 'check-install':
            print('academic-research-skills at pinned commit ' + verify_ars_checkout(ars_dir)[:12])
            version = subprocess.run([resolve_claude(args.claude_bin), '--version'], capture_output=True, text=True,
                                     timeout=30)
            print('claude: ' + (version.stdout.strip() or version.stderr.strip()))
        else:
            endpoint, model = local_settings_from(args.endpoint, args.model)
            outcome = run(args.packet, args.output, ars_dir=ars_dir, endpoint=endpoint, model=model,
                          claude_bin=args.claude_bin, max_turns=args.max_turns, timeout=args.timeout,
                          prompts_only=args.prompts_only, resume=args.resume, only=args.only,
                          shocks=tuple(args.shocks))
            if outcome['failed']:
                print('chamber_shocks: gate failed for ' + ', '.join(outcome['failed'])
                      + '. Inspect failures/ and logs/, then rerun with --resume.', file=sys.stderr)
                return 2
    except (ValueError, OSError, RuntimeError, subprocess.SubprocessError) as error:
        print('chamber_shocks: ' + str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
