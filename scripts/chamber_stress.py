"""Non-voting persona stress test (paper plan v2.2): one blind round, no ballots.

Each of the nine adopted personas gets one fresh, single-message call with its own
card, the frozen three-world packet in its rotated order, the evidence sheet and the
identical v2.2 prompt. No persona sees another's output. Nothing is ranked, tallied,
voted on or retried automatically. Outputs are saved untouched for Michael to read.

  python -m scripts.chamber_stress init-packet writing/stress-test/packet-v1.json
  python -m scripts.chamber_stress models --endpoint http://127.0.0.1:11434/v1
  python -m scripts.chamber_stress run --packet FILE --output DIR
  python -m scripts.chamber_stress run ... --prompts-only   # freeze prompts, call nothing

The default backend is local: any OpenAI-compatible server (Ollama, LM Studio,
Lemonade, llama.cpp, vLLM). Its address and model come from --endpoint/--model, else
CHAMBER_LOCAL_ENDPOINT/CHAMBER_LOCAL_MODEL, else local_llm_endpoint/local_llm_model in
.chamber-runtime/local.json, else Michael's PC model below. A missing or wrong model is a
clear error, never a silent fallback. --backend codex opts into the native gpt-6-sol
route; fake is an offline test double. Switching backend never changes the prompt or packet.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

from scripts.chamber_gateway import GatewayError
from scripts.persona_agents import canonical_card_bytes, load_persona_registry
from scripts.local_provider import LocalOpenAIAdapter, canonical_local_route
from scripts.provider_adapters import FakeAdapter, canonical_route

ROOT = Path(__file__).resolve().parents[1]
MODE = 'non-voting-stress-test-v1'
PLAN = 'writing/plan/persona-outline-2026-12-08-v2.2.md'
WORLDS = ('A', 'B', 'C')
ROTATION = {  # Alphabetical grouping fixed by the v2.2 outline; nobody chose who sees which order.
    'builders': 'ABC', 'displaced': 'ABC', 'disruptors': 'ABC',
    'environmental-critics': 'BCA', 'geopolitical-hawks': 'BCA', 'humanists': 'BCA',
    'power-critics': 'CAB', 'safety-community': 'CAB', 'truth-defenders': 'CAB',
}
PROMPT_TEMPLATE = (
    'You are the {PERSONA NAME} composite perspective described in the attached card. You are not a forecaster and '
    'you do not represent real people. Below are three possible worlds for U.S. corporate legal work in 2030 to 2035, '
    'and an evidence sheet. In every world the professional duty stays with licensed lawyers; the worlds differ in how '
    'costly checking is and where the financial loss lands when work fails. React to every world from your card\'s '
    'commitments. For each world, use these headings: Best case from my lens; Harms and who bears them; Strongest '
    'causal objection; One signpost to watch by 2030, and what would change my view. Then, once for the whole memo: '
    'Missing actors and juniors (who these worlds forget, and what happens to entry hiring and training, where your '
    'card bears on it); What these worlds leave out (a force or actor that could decide the outcome that neither '
    'condition captures). Under any heading where your card gives you nothing real to say, write "Not applicable from '
    'my lens" rather than inventing a view. Use only the evidence sheet and your card, and write "not established" '
    'where evidence is missing. Do not rank or compare the worlds, vote, estimate likelihood, or use probability words. '
    'Up to about 1,500 words. End with Methods: sources used, assumptions, and confirmation that you saw no other '
    'perspective\'s output.'
)
REQUIRED_HEADINGS = ('Best case from my lens', 'Harms and who bears them', 'Strongest causal objection',
                     'One signpost to watch by 2030', 'Missing actors and juniors', 'What these worlds leave out',
                     'Methods')
# Flags for Michael's reading only. They never reject, retry or edit an output.
COUNTABLE_PATTERNS = {
    'probability or likelihood word': r'\b(likel(y|ihood)|unlikely|probab(le|ly|ility)|odds|chance of)\b',
    'percentage': r'\d+(\.\d+)?\s?%',
    'ranking or vote': r'\b(rank(ed|ing)?|vote[sd]?|winner|best world|worst world|prefer(red)? world)\b',
    'comparison between worlds': r'\b(more|less) (plausible|realistic|desirable) than\b',
}
PLACEHOLDER = 'TODO'
# Michael's Ollama (WSL on the Windows PC, 8 Dec 2026). Reachable only from that PC's localhost.
DEFAULT_LOCAL_ENDPOINT = 'http://127.0.0.1:11434/v1'
DEFAULT_LOCAL_MODEL = 'qwen4-35b-a3b-abliterated:iq4_xs'
DEFAULT_REASONING_EFFORT = 'none'  # matches his tested call; override per run if wanted
CODEX_ROUTE = {
    'route_id': 'native-codex-stress-v1', 'adapter': 'codex', 'model': 'gpt-6-sol', 'auth_class': 'chatgpt',
    'status': 'candidate',
    'limits': {'input_bytes': 262144, 'output_bytes': 65536, 'output_tokens': 8192, 'context_tokens': 131072,
               'timeout_seconds': 600, 'max_cost_microusd': 0},
}


def _sha(data):
    if isinstance(data, str):
        data = data.encode('utf-8')
    return hashlib.sha256(data).hexdigest()


def _canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def _write_new(path, text):
    """Create a file exactly once; an existing file is never overwritten."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(text)
        stream.flush()
        os.fsync(stream.fileno())


def _write_json_new(path, value):
    _write_new(path, json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def packet_template():
    return {
        'id': 'stress-packet-v1',
        'duty_statement': PLACEHOLDER + ': one sentence, stated once above the worlds, that the professional duty '
                          'stays with licensed lawyers in every world.',
        'worlds': {key: {'title': PLACEHOLDER + ': World ' + key + ' title',
                         'text': PLACEHOLDER + ': about 250 words in the neutral template (who does the work, who '
                                 'checks it, where the loss lands, signposts). No hint of likelihood.'}
                   for key in WORLDS},
        'evidence_sheet': PLACEHOLDER + ': about 450 words. Only sources you have read. One line on what each shows '
                          'and one on what it does not show. At least one source per rival explanation.',
    }


def load_packet(path):
    text = Path(path).read_text(encoding='utf-8')
    packet = json.loads(text)
    if not isinstance(packet, dict) or set(packet) != {'id', 'duty_statement', 'worlds', 'evidence_sheet'}:
        raise ValueError('packet needs exactly id, duty_statement, worlds and evidence_sheet')
    worlds = packet['worlds']
    if not isinstance(worlds, dict) or set(worlds) != set(WORLDS):
        raise ValueError('packet needs exactly worlds A, B and C')
    fields = [packet['id'], packet['duty_statement'], packet['evidence_sheet']]
    for key in WORLDS:
        if not isinstance(worlds[key], dict) or set(worlds[key]) != {'title', 'text'}:
            raise ValueError('each world needs exactly title and text')
        fields += [worlds[key]['title'], worlds[key]['text']]
    if any(not isinstance(field, str) or not field.strip() for field in fields):
        raise ValueError('packet fields must be nonempty text')
    if any(PLACEHOLDER in field for field in fields):
        raise ValueError('packet still has TODO placeholders; write the worlds and evidence sheet first')
    return packet


def personas(root=ROOT):
    """The nine adopted personas, cards verified against the registry hashes."""
    registry = load_persona_registry(root)
    result = []
    for entry in registry['personas']:
        slug = entry['id'][len('persona-'):-len('-v0.1')]
        card = canonical_card_bytes((Path(root) / entry['card']['path']).read_bytes()).decode('utf-8')
        result.append({'slug': slug, 'name': entry['name'], 'id': entry['id'], 'card': card,
                       'card_sha256': entry['card']['sha256'], 'order': ROTATION[slug]})
    if {item['slug'] for item in result} != set(ROTATION):
        raise ValueError('registry personas differ from the v2.2 rotation table')
    return result


def build_prompt(persona, packet):
    """Card, then duty and worlds in this persona's order, then evidence, then the identical prompt."""
    worlds = '\n\n'.join('### World ' + key + ': ' + packet['worlds'][key]['title'] + '\n\n' + packet['worlds'][key]['text']
                         for key in persona['order'])
    return ('## Your card\n\n' + persona['card'].rstrip() + '\n\n'
            '## The three worlds\n\n' + packet['duty_statement'].strip() + '\n\n' + worlds + '\n\n'
            '## Evidence sheet\n\n' + packet['evidence_sheet'].strip() + '\n\n'
            '## Instructions\n\n' + PROMPT_TEMPLATE.replace('{PERSONA NAME}', persona['name']) + '\n')


def review_flags(text):
    """Non-blocking reading aids: missing headings and countable language, with the matched words."""
    lowered = text.casefold()
    flags = {'missing_headings': [h for h in REQUIRED_HEADINGS if h.casefold() not in lowered]}
    for label, pattern in COUNTABLE_PATTERNS.items():
        found = sorted({match.group(0) for match in re.finditer(pattern, text, re.IGNORECASE)})
        if found:
            flags[label] = found
    flags['words'] = len(text.split())
    return flags


def local_route(endpoint, model, *, output_tokens=8192, timeout_seconds=900, context_tokens=32768, settings=None):
    route = {'route_id': 'local-stress-v1', 'adapter': 'local', 'model': model, 'auth_class': 'none',
             'status': 'candidate', 'endpoint': endpoint,
             'limits': {'input_bytes': 262144, 'output_bytes': 65536, 'output_tokens': output_tokens,
                        'context_tokens': context_tokens, 'timeout_seconds': timeout_seconds, 'max_cost_microusd': 0}}
    if settings:
        route['settings'] = settings
    return canonical_local_route(route)[0]


def fake_route():
    return canonical_route({'route_id': 'fake-stress-v1', 'adapter': 'fake', 'model': 'fake', 'auth_class': 'none',
                            'status': 'test-double',
                            'limits': {'input_bytes': 262144, 'output_bytes': 65536, 'output_tokens': 8192,
                                       'context_tokens': 131072, 'timeout_seconds': 10, 'max_cost_microusd': 0}})[0]


def make_adapter(route):
    if route['adapter'] == 'local':
        return LocalOpenAIAdapter(route)
    if route['adapter'] == 'fake':
        return FakeAdapter(route, completion='SYNTHETIC STRESS MEMO. Not a persona reaction.')
    if route['adapter'] == 'codex':
        from scripts.chamber_gateway import CodexOAuthGateway
        from scripts.project_config import codex_gateway_paths
        from scripts.provider_adapters import CodexAdapter
        gateway = CodexOAuthGateway(*codex_gateway_paths(ROOT), timeout=route['limits']['timeout_seconds'] - 10,
                                    output_token_limit=route['limits']['output_tokens'])
        return CodexAdapter(route, gateway=gateway)
    raise GatewayError('unsupported stress backend')


def _truncation_warning(prompt, receipt):
    """Some servers (Ollama by default) silently cut long prompts to their context window."""
    seen = (receipt.get('usage') or {}).get('input_tokens')
    if isinstance(seen, int) and seen and seen < len(prompt) / 8:
        return (f'server reported {seen} prompt tokens for {len(prompt)} characters; the prompt was probably cut '
                'to fit the context window. Raise the server context length and rerun in a new directory.')
    return None


def run(packet_path, output, route, *, prompts_only=False, resume=False, adapter_factory=make_adapter,
        root=ROOT, log=print):
    packet = load_packet(packet_path)
    out = Path(output)
    people = personas(root)
    prompts = {p['slug']: build_prompt(p, packet) for p in people}
    manifest = {
        'mode': MODE, 'plan': PLAN, 'packet_id': packet['id'], 'packet_sha256': _sha(_canonical(packet)),
        'route': route, 'route_sha256': _sha(_canonical(route)),
        'prompt_template_sha256': _sha(PROMPT_TEMPLATE),
        'personas': [{'slug': p['slug'], 'name': p['name'], 'card_sha256': p['card_sha256'],
                      'world_order': p['order'], 'prompt_sha256': _sha(prompts[p['slug']])} for p in people],
        'rules': 'One blind round. Fresh single-message context per persona. No ballots, tally, ranking, Round 2 or '
                 'automatic retry. Review flags are reading aids and reject nothing.',
    }
    if resume:
        existing = json.loads((out / 'manifest.json').read_text(encoding='utf-8'))
        if existing != manifest:
            raise ValueError('resume refused: packet, route, cards or prompt changed since this run started')
    else:
        if out.exists():
            raise FileExistsError('output directory already exists; use a new one or --resume')
        _write_json_new(out / 'manifest.json', manifest)
        _write_new(out / 'packet.json', json.dumps(packet, ensure_ascii=False, indent=2) + '\n')
        for p in people:
            _write_new(out / 'prompts' / (p['slug'] + '.txt'), prompts[p['slug']])
    if prompts_only:
        log(json.dumps({'prompts_written': len(people), 'output': str(out)}))
        return manifest
    results = []
    for p in people:
        memo = out / 'round1' / (p['slug'] + '.md')
        failure = out / 'failures' / (p['slug'] + '.json')
        if memo.exists():
            log(json.dumps({'persona': p['slug'], 'status': 'already saved, not called again'}))
            continue
        if failure.exists():
            raise RuntimeError(p['slug'] + ' failed earlier; inspect ' + str(failure) + ' and start a new directory')
        adapter = adapter_factory(route)  # fresh adapter and context per persona
        started = time.time()
        try:
            text, receipt = adapter.complete(prompts[p['slug']])
        except GatewayError as error:
            _write_json_new(failure, {'persona': p['slug'], 'error': str(error), 'at': time.time()})
            raise
        receipt = {**receipt, 'persona': p['slug'], 'world_order': p['order'],
                   'prompt_sha256': _sha(prompts[p['slug']]), 'output_sha256': _sha(text),
                   'seconds': round(time.time() - started, 1), 'review_flags': review_flags(text)}
        warning = _truncation_warning(prompts[p['slug']], receipt)
        if warning:
            receipt['warning'] = warning
        reasoning = receipt.pop('reasoning_text', None)
        if reasoning:
            _write_new(out / 'reasoning' / (p['slug'] + '.txt'), reasoning + '\n')
        _write_new(memo, text if text.endswith('\n') else text + '\n')
        _write_json_new(out / 'receipts' / (p['slug'] + '.json'), receipt)
        results.append(receipt)
        log(json.dumps({'persona': p['slug'], 'words': receipt['review_flags']['words'],
                        'seconds': receipt['seconds'], **({'warning': warning} if warning else {})}))
    return manifest


def local_settings_from(args_endpoint, args_model, *, environ=os.environ, config=None):
    """Resolve the default local model: flags, then environment, then .chamber-runtime/local.json."""
    if config is None:
        from scripts.project_config import load_local_config
        config = load_local_config(ROOT)
    endpoint = (args_endpoint or environ.get('CHAMBER_LOCAL_ENDPOINT') or config.get('local_llm_endpoint')
                or DEFAULT_LOCAL_ENDPOINT)
    model = args_model or environ.get('CHAMBER_LOCAL_MODEL') or config.get('local_llm_model') or DEFAULT_LOCAL_MODEL
    if not endpoint or not model:
        raise ValueError('no local model configured. Set local_llm_endpoint and local_llm_model in '
                         '.chamber-runtime/local.json (or CHAMBER_LOCAL_ENDPOINT/CHAMBER_LOCAL_MODEL, or pass '
                         '--endpoint and --model). Use --backend codex only if you mean gpt-6-sol.')
    return endpoint, model


def _configured_reasoning_effort():
    from scripts.project_config import load_local_config
    return (os.environ.get('CHAMBER_LOCAL_REASONING_EFFORT') or load_local_config(ROOT).get('local_llm_reasoning_effort')
            or DEFAULT_REASONING_EFFORT)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest='command', required=True)
    init = commands.add_parser('init-packet', help='write a blank packet template to fill in')
    init.add_argument('path', type=Path)
    models = commands.add_parser('models', help='list models a local server offers')
    models.add_argument('--endpoint', help='default: the configured local endpoint')
    go = commands.add_parser('run', help='run or freeze the nine blind memos')
    go.add_argument('--packet', type=Path, required=True)
    go.add_argument('--output', type=Path, required=True)
    go.add_argument('--backend', choices=('local', 'codex', 'fake'), default='local',
                    help='default local; codex opts into gpt-6-sol')
    go.add_argument('--endpoint', help='local server base URL ending in /v1 (default: configured)')
    go.add_argument('--model', help='exact local model name, as the models command lists it (default: configured)')
    go.add_argument('--temperature', type=float)
    go.add_argument('--top-p', type=float)
    go.add_argument('--seed', type=int)
    go.add_argument('--reasoning-effort', choices=('none', 'low', 'medium', 'high'),
                    help='for thinking models; default: local_llm_reasoning_effort in local.json, else none')
    go.add_argument('--output-tokens', type=int, default=8192)
    go.add_argument('--timeout', type=int, default=900, help='seconds per persona')
    go.add_argument('--prompts-only', action='store_true', help='freeze all nine prompts without calling a model')
    go.add_argument('--resume', action='store_true', help='continue an interrupted run with identical inputs')
    args = parser.parse_args(argv)
    try:
        if args.command == 'init-packet':
            _write_json_new(args.path, packet_template())
            print('Wrote ' + str(args.path) + '. Replace every TODO before running.')
        elif args.command == 'models':
            endpoint = args.endpoint or local_settings_from(None, 'model-list-probe')[0]
            adapter = LocalOpenAIAdapter(local_route(endpoint, 'model-list-probe', timeout_seconds=15))
            print('\n'.join(adapter.list_models()))
        else:
            if args.backend == 'local':
                endpoint, model = local_settings_from(args.endpoint, args.model)
                settings = {k: v for k, v in (('temperature', args.temperature), ('top_p', args.top_p),
                                              ('seed', args.seed), ('reasoning_effort', args.reasoning_effort
                                               or _configured_reasoning_effort())) if v is not None}
                route = local_route(endpoint, model, output_tokens=args.output_tokens,
                                    timeout_seconds=args.timeout, settings=settings)
            elif args.backend == 'codex':
                if args.endpoint or args.model:
                    parser.error('the codex backend pins gpt-6-sol; drop --endpoint and --model')
                route = canonical_route(CODEX_ROUTE)[0]
            else:
                route = fake_route()
            run(args.packet, args.output, route, prompts_only=args.prompts_only, resume=args.resume)
    except (GatewayError, ValueError, OSError, RuntimeError) as error:
        print('chamber_stress: ' + str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
