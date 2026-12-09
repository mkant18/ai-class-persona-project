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
  python -m scripts.chamber_shocks run ... --pass 2 --pass1 DIR   # self-revision of each kept pass-1 memo
  python -m scripts.chamber_shocks run ... --checkpoint-push BRANCH --stop-on-fail

Pass 2 is a self-revision, not a Round 2: each persona, in a fresh session, sees only its own
pass-1 memo (never another perspective's), reruns the skill to check its own citations and
causal claims, and returns a corrected memo with a "What changed" section. Nothing is ranked
or compared. --checkpoint-push commits and pushes the output folder after every persona so a
crash loses at most one session; push failures are logged, never fatal.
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
    'semantic-scholar': ('api.semanticscholar.org', 'semantic_scholar_client', 'SemanticScholarClient'),
    'openalex': ('api.openalex.org', 'openalex_client', 'OpenAlexClient'),
    'crossref': ('api.crossref.org', 'crossref_client', 'CrossrefClient'),
    'arxiv': ('export.arxiv.org', 'arxiv_client', 'ArxivClient'),
}
# A script the persona wrote counts for a resolver only if it imports that resolver's client AND its output holds
# that resolver's own answer. Added 9 Dec 2026 after Builders attempt 2: Qwen called the skill's own clients from a
# script it wrote, which the command-text check could not see. Evidence per resolver, read from the printed JSON:
#   crossref        an object with index crossref-* and "hit": true and a DOI
#   openalex        an OpenAlex work id (openalex.org/W...) that is not typed into the script itself
#   semantic-scholar "matched": true with a real paperId that is not typed into the script itself
# Unrelated failures in the same output (a dead web link, another index rate-limited) do not cancel a resolver's own
# answer. arXiv has no script path: only a direct command counts for it.
SCRIPT_EVIDENCE = {
    'crossref': re.compile(r'"index"\s*:\s*"crossref[\w-]*"\s*,\s*"hit"\s*:\s*true.{0,400}?"DOI"\s*:\s*"10\.\d{4,9}/[^"]+"',
                           re.DOTALL),
    'openalex': re.compile(r'openalex\.org/(W\d{6,})'),
    'semantic-scholar': re.compile(r'"matched"\s*:\s*true\s*,\s*"paperId"\s*:\s*"([0-9a-f]{20,})"'),
}
SCRIPT_NAME = re.compile(r'([\w.\-]+\.py)\b')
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
REVISION_TEMPLATE = (
    'This is a second pass on your own memo, not a debate. Below is the memo you, the {PERSONA NAME} composite '
    'perspective, wrote in a first pass on the same packet. You see no other perspective\'s output, and you must not '
    'guess at one.\n\n'
    'First load and follow the deep-research skill in quick mode again. Use it to check every outside source and every '
    'figure in your first-pass memo against the resolvers. Then revise the memo under the same instructions as before: '
    'correct or cut anything the check does not support, mark gaps "not established", tighten each causal chain, and '
    'add the strongest objection to your own argument for each branch with your answer to it. Keep the same branches '
    'unless the check shows one cannot be argued from your card and the evidence; if you switch, say why.\n\n'
    'Do not estimate likelihood, use probability words, rank the shocks or worlds, or say which world is closest to '
    'your card. End with three sections: "What changed" (each change and the reason), "Citations" (one row per link, '
    'verified or unverified as the skill\'s resolver check reports) and "Methods". Under about 1,500 words.'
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


def build_revision_prompt(persona, packet, first_memo, shocks=SHOCKS):
    """Pass 2: the same packet and instructions, the persona's own pass-1 memo, and the revision request."""
    base = build_prompt(persona, packet, shocks)
    return (base + '\n## Your first-pass memo\n\n' + first_memo.rstrip() + '\n\n## Second-pass instructions\n\n'
            + REVISION_TEMPLATE.replace('{PERSONA NAME}', persona['name']) + '\n')


def git_checkpoint(out, branch, log=print):
    """Commit and push the output folder. Best effort: a failure is logged and the run continues."""
    out = Path(out).resolve()

    def git(*args):
        return subprocess.run(['git', *args], cwd=str(out), capture_output=True, text=True, timeout=120)

    def checkpoint(message):
        try:
            top = git('rev-parse', '--show-toplevel')
            if top.returncode != 0:
                raise RuntimeError(top.stderr.strip() or 'not a git repository')
            added = git('add', '--', str(out))
            if added.returncode != 0:
                raise RuntimeError(added.stderr.strip())
            if git('diff', '--cached', '--quiet').returncode == 0:
                return
            committed = git('commit', '-m', message)
            if committed.returncode != 0:
                raise RuntimeError(committed.stderr.strip() or committed.stdout.strip())
            pushed = git('push', 'origin', 'HEAD:' + branch)
            if pushed.returncode != 0:
                raise RuntimeError('push failed: ' + pushed.stderr.strip()[-300:])
            log(json.dumps({'checkpoint': message, 'pushed_to': branch}))
        except (OSError, subprocess.SubprocessError, RuntimeError) as error:
            log(json.dumps({'checkpoint': message, 'warning': str(error)}))
    return checkpoint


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


LABELLED_LINE = re.compile(
    r'^[\s>*\-]*(openalex|crossref|arxiv|s2|semantic[-_ ]?scholar)\s*(?:->|=>|:)\s*(.+)$', re.IGNORECASE)
NEGATIVE_PAYLOAD = re.compile(r'^(none|null|nan|err\w*|error\w*|unavailable|not found|\{\s*\}|\[\s*\])\b|'
                              r'"(?:hit|matched)"\s*:\s*false|"paperId"\s*:\s*null', re.IGNORECASE)
DOI_VALUE = re.compile(r'"DOI"\s*:\s*"(10\.\d{4,9}/[^"]+)"')
OPENALEX_ID = re.compile(r'openalex\.org/(W\d{6,})')
S2_ID = re.compile(r'"paperId"\s*:\s*"([0-9a-f]{20,})"')
FILLED_TITLE = re.compile(r'"title"\s*:\s*(?:\[\s*)?"[^"]{8,}"')
JOURNAL_FIELD = re.compile(r'"(?:container-title|short-container-title|publisher)"\s*:\s*(?:\[\s*)?"([^"]{3,})"')


def _labelled_evidence(name, payload, script_text):
    """True when one printed `<resolver> -> <payload>` line holds that resolver's own answer, not text the persona typed."""
    if NEGATIVE_PAYLOAD.search(payload.strip()):
        return False
    if name == 'openalex':
        match = OPENALEX_ID.search(payload)
        return bool(match and match.group(1) not in script_text)
    if name == 'semantic-scholar':
        match = S2_ID.search(payload)
        return bool(match and match.group(1) not in script_text)
    if name == 'crossref':
        doi = DOI_VALUE.search(payload)
        if doi:
            return doi.group(1) not in script_text
        journal = JOURNAL_FIELD.search(payload)
        return bool(FILLED_TITLE.search(payload) and journal and journal.group(1) not in script_text)
    if name == 'arxiv':
        # arXiv answers carry a title and a year. The title is usually the query, so the line as a whole must be new.
        return bool(FILLED_TITLE.search(payload) and re.search(r'"year"\s*:\s*(?:19|20)\d\d', payload)
                    and payload.strip() not in script_text)
    return False


def script_answers(output, script_text):
    """Resolvers whose own answer is printed by a script that imports their client.

    Two shapes count: `index: crossref-* hit: true` objects (SCRIPT_EVIDENCE), and one printed line per resolver that
    starts with the resolver's name and an arrow (`crossref -> {...}`). Null, ERR, and not-matched lines never count,
    and an error on one line cannot cancel another resolver's real answer.
    """
    imported = _resolvers_in(script_text)
    answered = set()
    for name, pattern in SCRIPT_EVIDENCE.items():
        if name not in imported:
            continue
        for match in pattern.finditer(output):
            typed_by_persona = match.groups() and match.group(1) in script_text
            if not typed_by_persona:
                answered.add(name)
                break
    for line in output.splitlines():
        match = LABELLED_LINE.match(line)
        if not match:
            continue
        label = match.group(1).lower()
        name = 'semantic-scholar' if label == 's2' or 'scholar' in label else label
        if name in imported and name not in answered and _labelled_evidence(name, match.group(2), script_text):
            answered.add(name)
    return answered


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

    written = {}  # basename -> text of scripts the persona wrote in this session (Write, then any Edit text)
    for _, block in uses:
        inputs = block.get('input') if isinstance(block.get('input'), dict) else {}
        path = inputs.get('file_path') or inputs.get('path')
        if block.get('name') in ('Write', 'Edit') and isinstance(path, str) and path.endswith('.py'):
            name = re.split(r'[\\/]', path)[-1]
            text = inputs.get('content') if block.get('name') == 'Write' else inputs.get('new_string')
            written[name] = (written.get(name, '') + '\n' + text) if isinstance(text, str) else written.get(name, '')
    answered = {}
    for _, block in uses:
        if block.get('name') not in ('Bash', 'WebFetch'):
            continue
        result = results.get(block.get('id'))
        # An empty answer is not an answer: the pinned resolver clients have no command line entry point, so
        # running one as a script exits 0 and prints nothing.
        if result is None or result.get('is_error') or not _result_text(result).strip():
            continue
        found = _resolvers_in(json.dumps(block.get('input', {}), ensure_ascii=False))
        output = _result_text(result)
        command = block['input'].get('command') if isinstance(block.get('input'), dict) else None
        if isinstance(command, str):
            for script in SCRIPT_NAME.findall(command):
                if script in written:
                    found |= script_answers(output, written[script])
        for name in found:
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
    # Every call, including background and subagent calls, goes to the local server; the fresh config folder holds
    # no cloud sign-in, so a stray cloud model name fails there and the only_local_model gate check rejects the memo.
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


def _kill_tree(process):
    """Stop the session and every child it started. On Windows a plain kill reaches only the claude.cmd wrapper."""
    try:
        if os.name == 'nt':
            subprocess.run(['taskkill', '/PID', str(process.pid), '/T', '/F'], capture_output=True, timeout=30)
        else:
            import signal
            os.killpg(os.getpgid(process.pid), signal.SIGKILL)
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        process.kill()
    except OSError:
        pass


def subprocess_runner(command, env, cwd, prompt, timeout):
    options = {'creationflags': getattr(subprocess, 'CREATE_NEW_PROCESS_GROUP', 0)} if os.name == 'nt' \
        else {'start_new_session': True}
    process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               text=True, encoding='utf-8', errors='replace', env=env, cwd=str(cwd), **options)
    try:
        stdout, stderr = process.communicate(prompt, timeout=timeout)
    except subprocess.TimeoutExpired as error:
        # Kill the whole tree, then keep what the session wrote before the timeout; the gate fails on the missing
        # final result.
        partial_out, partial_err = _text(error.stdout), _text(error.stderr)
        _kill_tree(process)
        try:
            more_out, more_err = process.communicate(timeout=30)
        except (subprocess.TimeoutExpired, OSError, ValueError):
            more_out, more_err = '', ''
        return (_text(more_out) or partial_out), -1, 'timed out after ' + str(timeout) + ' seconds. ' + (_text(more_err) or partial_err)
    return stdout, process.returncode, stderr


def models_seen(events):
    """Every model name the session log reports, from init, assistant and result events."""
    seen = set()
    for event in events:
        for holder in (event, event.get('message') if isinstance(event.get('message'), dict) else {}):
            name = holder.get('model')
            if isinstance(name, str) and name:
                seen.add(name)
        usage = event.get('modelUsage')
        if isinstance(usage, dict):
            seen.update(str(name) for name in usage)
    return seen


def only_model_check(events, model):
    """Gate check: the log names the local model and no other (Michael, 8 Dec: Ollama Qwen 4 only)."""
    seen = models_seen(events)
    others = sorted(seen - {model})
    return {'name': 'only_local_model', 'ok': bool(seen) and not others,
            'detail': ('models in log: ' + ', '.join(sorted(seen))) if seen else 'no model named in the log'}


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
        shocks=SHOCKS, runner=subprocess_runner, root=ROOT, log=print, verify_ars=True, work_root=None,
        pass_number=1, pass1_dir=None, checkpoint=None, stop_on_fail=False):
    packet = load_packet(packet_path)
    checkpoint = checkpoint or (lambda message: None)
    memo_folder = 'round1' if pass_number == 1 else 'pass2'
    first = {}
    if pass_number not in (1, 2):
        raise ValueError('--pass takes 1 or 2')
    if pass_number == 2:
        if not pass1_dir:
            raise ValueError('pass 2 needs --pass1, the finished pass-1 output folder')
        pass1_dir = Path(pass1_dir)
        pass1_manifest = json.loads((pass1_dir / 'manifest.json').read_text(encoding='utf-8'))
        if pass1_manifest.get('packet_sha256') != _sha(_canonical(packet)):
            raise ValueError('pass 2 must use the same packet as pass 1')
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
    if pass_number == 2:
        for p in people:
            memo = pass1_dir / 'round1' / (p['slug'] + '.md')
            if memo.is_file():
                first[p['slug']] = memo.read_text(encoding='utf-8')
        people = [p for p in people if p['slug'] in first]
        if not people:
            raise ValueError('pass 1 has no kept memos to revise')
        prompts = {p['slug']: build_revision_prompt(p, packet, first[p['slug']], shocks) for p in people}
    else:
        prompts = {p['slug']: build_prompt(p, packet, shocks) for p in people}
    manifest = {
        'mode': MODE, 'plan': PLAN, 'pass': pass_number, 'packet_id': packet['id'], 'packet_sha256': _sha(_canonical(packet)),
        'shocks': list(shocks), 'model': model, 'endpoint': endpoint,
        'skill': {'repo': ARS_REPO, 'commit': pin, 'plugin': ARS_PLUGIN_NAME, 'skill': SKILL_NAME,
                  'min_resolvers': MIN_RESOLVERS, 'allowed_tools': list(ALLOWED_TOOLS), 'max_turns': max_turns},
        'prompt_template_sha256': _sha(PROMPT_TEMPLATE), 'system_mandate_sha256': _sha(SYSTEM_MANDATE),
        'personas': [{'slug': p['slug'], 'name': p['name'], 'card_sha256': p['card_sha256'],
                      'shock_order': ''.join(k for k in shock_order(p) if k in shocks),
                      'prompt_sha256': _sha(prompts[p['slug']])} for p in people],
        'rules': 'One blind round. Fresh Claude Code session, config folder and empty working folder per persona. '
                 'The deep-research skill is mandatory and checked by a gate on the session log. A failed gate keeps '
                 'no memo, records the checks, and never retries automatically. No ballots, tally, ranking or Round 2.'
                 + (' Pass 2 is a self-revision: each persona sees only its own pass-1 memo.' if pass_number == 2 else ''),
    }
    if pass_number == 2:
        manifest['pass1'] = {'manifest_sha256': _sha(_canonical(pass1_manifest)),
                             'memo_sha256': {slug: _sha(text) for slug, text in sorted(first.items())}}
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
        checkpoint('Freeze shocks pass ' + str(pass_number) + ' prompts in ' + out.name)
        return {'manifest': manifest, 'failed': []}
    checkpoint('Freeze shocks pass ' + str(pass_number) + ' prompts in ' + out.name)
    failed = []
    for p in people:
        slug = p['slug']
        memo_path = out / memo_folder / (slug + '.md')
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
        model_check = only_model_check(events, model)
        gate['checks'].append(model_check)
        gate['passed'] = gate['passed'] and model_check['ok']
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
        checkpoint('Shocks pass ' + str(pass_number) + ' ' + slug + ' attempt ' + str(attempt) + ': gate '
                   + ('passed' if gate['passed'] else 'failed') + ' (' + out.name + ')')
        if failed and stop_on_fail:
            log(json.dumps({'stopped': 'gate failed for ' + slug + '; --stop-on-fail set, later personas not run'}))
            break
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
    go.add_argument('--pass', dest='pass_number', type=int, choices=(1, 2), default=1,
                    help='2 = self-revision of each persona\'s own kept pass-1 memo (needs --pass1)')
    go.add_argument('--pass1', type=Path, help='finished pass-1 output folder, for --pass 2')
    go.add_argument('--checkpoint-push', metavar='BRANCH',
                    help='after every persona, commit the output folder and push it to this branch')
    go.add_argument('--stop-on-fail', action='store_true', help='stop at the first failed gate')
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
                          shocks=tuple(args.shocks), pass_number=args.pass_number, pass1_dir=args.pass1,
                          checkpoint=git_checkpoint(args.output, args.checkpoint_push) if args.checkpoint_push else None,
                          stop_on_fail=args.stop_on_fail)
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
