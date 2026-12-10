"""Model- and provider-agnostic runner for the pinned academic-research-skills (ARS) deep-research protocol.

NON-SECURE research tooling. This does not replace the Claude Code plugin route in chamber_shocks.py and does not
change its gate. It gives any model or agent (Codex, Gemini, ChatGPT, Hermes, a local model, a person) the same
pinned skill in two parts it can use without the plugin system:

  python -m scripts.ars_portable check                         # pinned commit, clean tree
  python -m scripts.ars_portable protocol --out FILE           # quick-mode protocol bundle, hashed, to put in a prompt
  python -m scripts.ars_portable verify --refs refs.json --out receipt.json   # resolver checks via the pinned clients
  python -m scripts.ars_portable check-memo --memo memo.md --receipt receipt.json   # portable gate

refs.json is a list of {"id", "title", "year", "doi", "url"} (only id is required). verify calls the pinned ARS
resolver clients (Crossref, OpenAlex, Semantic Scholar, arXiv) imported from the checkout itself, so their matching
rules are the skill's own, and probes plain links for grey literature. It sends only titles, DOIs and URLs out.
A receipt proves which lookups ran and what each resolver answered. It does not prove a claim is right.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from scripts.chamber_shocks import (ARS_PIN, DEFAULT_ARS_DIR, REQUIRED_HEADINGS, URL_PATTERN, URL_TRAILING,
                                    verify_ars_checkout)

MODE = 'ars-portable-v1'
MIN_RESOLVERS = 2  # same bar as the chamber_shocks gate
# The quick-mode protocol: the skill file, the four agents quick mode runs, its output template, the four resolver
# protocols and the source grading rubric. Paths are inside the pinned checkout.
PROTOCOL_FILES = (
    'deep-research/SKILL.md',
    'deep-research/agents/research_question_agent.md',
    'deep-research/agents/bibliography_agent.md',
    'deep-research/agents/source_verification_agent.md',
    'deep-research/agents/report_compiler_agent.md',
    'deep-research/templates/research_brief_template.md',
    'deep-research/references/crossref_api_protocol.md',
    'deep-research/references/openalex_api_protocol.md',
    'deep-research/references/semantic_scholar_api_protocol.md',
    'deep-research/references/arxiv_api_protocol.md',
    'deep-research/references/source_quality_hierarchy.md',
)
PROTOCOL_PREAMBLE = (
    'You are following the academic-research-skills deep-research skill in quick mode, pinned to commit {pin}. '
    'Its files follow, unedited, each with its sha256. Where they mention Claude Code tools, agents or hooks you do '
    'not have, do the same step yourself and say so in Methods. Citation lookups must be run with '
    '`python -m scripts.ars_portable verify`, and your memo checked with `check-memo`; do not report a source as '
    'verified unless that receipt says so. In Methods write: "followed the ARS deep-research protocol (quick mode) at '
    '{short} via ars_portable; receipt sha256 <hash>".\n'
)
CLIENTS = {  # resolver -> (module, class)
    'crossref': ('crossref_client', 'CrossrefClient'),
    'openalex': ('openalex_client', 'OpenAlexClient'),
    'semantic-scholar': ('semantic_scholar_client', 'SemanticScholarClient'),
    'arxiv': ('arxiv_client', 'ArxivClient'),
}
USER_AGENT = 'ars-portable/1 (research citation check)'


def _sha(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode('utf-8')).hexdigest()


def protocol_bundle(ars_dir=DEFAULT_ARS_DIR):
    """The pinned quick-mode protocol as one text, plus a manifest of file hashes."""
    ars_dir = Path(ars_dir)
    commit = verify_ars_checkout(ars_dir)
    parts, files = [PROTOCOL_PREAMBLE.format(pin=commit, short=commit[:7])], []
    for rel in PROTOCOL_FILES:
        data = (ars_dir / rel).read_bytes()
        files.append({'path': rel, 'sha256': _sha(data)})
        parts.append('\n\n===== ' + rel + ' (sha256 ' + _sha(data) + ') =====\n\n' + data.decode('utf-8'))
    text = ''.join(parts)
    return text, {'mode': MODE, 'ars_commit': commit, 'files': files, 'bundle_sha256': _sha(text)}


def load_clients(ars_dir):
    """Import the resolver clients from the pinned checkout, never from anywhere else on sys.path."""
    scripts = str(Path(ars_dir) / 'scripts')
    sys.path.insert(0, scripts)
    try:
        clients = {}
        for name, (module, cls) in CLIENTS.items():
            loaded = importlib.import_module(module)
            if not str(Path(loaded.__file__).resolve()).startswith(str(Path(scripts).resolve())):
                raise ValueError(module + ' was imported from outside the pinned checkout: ' + loaded.__file__)
            clients[name] = getattr(loaded, cls)()
        return clients
    finally:
        sys.path.remove(scripts)


def _summary(name, answer):
    """What a resolver answer shows, or None when it matched nothing."""
    if not answer:
        return None
    if name == 'semantic-scholar':
        return {'paperId': answer['paperId']} if answer.get('matched') and answer.get('paperId') else None
    title = answer.get('title') or answer.get('display_name')
    title = title[0] if isinstance(title, list) and title else title
    found = {'title': title, 'doi': answer.get('DOI') or answer.get('doi'), 'id': answer.get('id'),
             'year': answer.get('year') or answer.get('publication_year')}
    found = {k: v for k, v in found.items() if v}
    return found if title else None


def probe_url(url, timeout=25):
    request = urllib.request.Request(url, headers={'User-Agent': USER_AGENT, 'Accept': 'text/html,*/*'})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read(4096).decode('utf-8', 'replace')
            match = re.search(r'<title[^>]*>(.*?)</title>', body, re.IGNORECASE | re.DOTALL)
            return {'status': response.status, 'title': ' '.join(match.group(1).split())[:200] if match else None}
    except urllib.error.HTTPError as error:
        return {'status': error.code}
    except (urllib.error.URLError, OSError) as error:
        return {'status': None, 'error': type(error).__name__ + ': ' + str(error)[:200]}


def check_ref(ref, clients, probe=probe_url):
    """Every applicable resolver, then the link. Errors are recorded per resolver and never stop the others."""
    title, year, doi = ref.get('title'), ref.get('year'), ref.get('doi')
    results = {}
    for name, client in clients.items():
        try:
            if name == 'semantic-scholar':
                if not (title or doi):
                    continue
                answer = client.lookup({k: v for k, v in (('title', title), ('year', year), ('doi', doi)) if v})
            elif doi and name in ('crossref', 'openalex'):
                answer = client.doi_lookup_with_title_check(doi, title) or (title and client.title_search(title, year))
            elif title:
                answer = client.title_search(title, year)
            else:
                continue
            found = _summary(name, answer)
            results[name] = {'answered': True, 'match': found}
        except Exception as error:  # one unavailable index must not cancel the others
            results[name] = {'answered': False, 'error': type(error).__name__ + ': ' + str(error)[:200]}
    link = probe(ref['url']) if ref.get('url') else None
    matched = sorted(n for n, r in results.items() if r.get('match'))
    link_ok = bool(link and link.get('status') and 200 <= link['status'] < 300)
    status = 'verified' if matched or link_ok else 'unverified'
    basis = ('indexed by ' + ', '.join(matched)) if matched else ('link answered ' + str(link['status']) if link_ok
                                                                   else 'no resolver match and no live link')
    return {'id': ref['id'], 'title': title, 'doi': doi, 'url': ref.get('url'), 'resolvers': results, 'link': link,
            'status': status, 'basis': basis}


def verify(refs, ars_dir=DEFAULT_ARS_DIR, clients=None, probe=probe_url, commit=None):
    if not isinstance(refs, list) or not all(isinstance(r, dict) and r.get('id') for r in refs):
        raise ValueError('refs must be a list of objects, each with an id')
    commit = commit or verify_ars_checkout(ars_dir)
    clients = clients if clients is not None else load_clients(ars_dir)
    checked = [check_ref(ref, clients, probe) for ref in refs]
    answered = sorted({n for c in checked for n, r in c['resolvers'].items() if r.get('answered')})
    receipt = {'mode': MODE, 'ars_commit': commit, 'checked_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
               'resolvers_answered': answered, 'refs': checked}
    receipt['receipt_sha256'] = _sha(json.dumps(receipt, sort_keys=True, ensure_ascii=False))
    return receipt


def _norm(url):
    return url.rstrip(URL_TRAILING).rstrip('/').lower()


def check_memo(memo, receipt):
    """Portable gate: the receipt is the pinned skill's, two resolvers answered, and every link in the memo is in the
    receipt with the same verified/unverified mark. Returns {'passed', 'checks'} like chamber_shocks."""
    checks = []

    def add(name, ok, detail):
        checks.append({'name': name, 'ok': bool(ok), 'detail': detail})

    body = {k: v for k, v in receipt.items() if k != 'receipt_sha256'}
    add('receipt_intact', receipt.get('receipt_sha256') == _sha(json.dumps(body, sort_keys=True, ensure_ascii=False)),
        'receipt hash matches its content' if receipt.get('receipt_sha256') else 'receipt has no hash')
    add('pinned_skill', receipt.get('ars_commit') == ARS_PIN and receipt.get('mode') == MODE,
        'ARS commit ' + str(receipt.get('ars_commit'))[:12])
    answered = receipt.get('resolvers_answered') or []
    add('resolver_calls', len(answered) >= MIN_RESOLVERS,
        'resolvers answered: ' + (', '.join(answered) or 'none') + ' (need ' + str(MIN_RESOLVERS) + ')')
    missing = [h for h in REQUIRED_HEADINGS if h.casefold() not in memo.casefold()]
    add('required_sections', not missing, 'missing: ' + ', '.join(missing) if missing else 'Citations and Methods present')
    known = {}
    for ref in receipt.get('refs', []):
        for key in (ref.get('url'), ref.get('doi') and 'https://doi.org/' + ref['doi']):
            if key:
                known[_norm(key)] = ref['status']
    urls = list(dict.fromkeys(u.rstrip(URL_TRAILING) for u in URL_PATTERN.findall(memo)))
    problems = []
    for url in urls:
        status = known.get(_norm(url))
        marks = {m.lower() for line in memo.splitlines() if url in line
                 for m in re.findall(r'\b(unverified|verified)\b', line, re.IGNORECASE)}
        if status is None:
            problems.append(url + ' not in receipt')
        elif not marks:
            problems.append(url + ' has no mark')
        elif marks != {status}:
            problems.append(url + ' marked ' + '/'.join(sorted(marks)) + ', receipt says ' + status)
    add('citations_match_receipt', bool(urls) and not problems,
        (str(len(urls)) + ' links; problems: ' + ('; '.join(problems[:5]) or 'none')) if urls else 'memo has no links')
    return {'passed': all(c['ok'] for c in checks), 'checks': checks}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--ars-dir', type=Path, default=DEFAULT_ARS_DIR)
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('check', help='confirm the pinned, unmodified checkout')
    proto = commands.add_parser('protocol', help='write the quick-mode protocol bundle')
    proto.add_argument('--out', type=Path, required=True)
    ver = commands.add_parser('verify', help='run resolver checks for a reference list')
    ver.add_argument('--refs', type=Path, required=True)
    ver.add_argument('--out', type=Path, required=True)
    gate = commands.add_parser('check-memo', help='portable gate for a memo and its receipt')
    gate.add_argument('--memo', type=Path, required=True)
    gate.add_argument('--receipt', type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == 'check':
            print('academic-research-skills at pinned commit ' + verify_ars_checkout(args.ars_dir)[:12])
        elif args.command == 'protocol':
            text, manifest = protocol_bundle(args.ars_dir)
            args.out.write_text(text, encoding='utf-8', newline='\n')
            print(json.dumps(manifest, indent=2))
        elif args.command == 'verify':
            receipt = verify(json.loads(args.refs.read_text(encoding='utf-8')), args.ars_dir)
            args.out.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
            print(json.dumps({'receipt': str(args.out), 'receipt_sha256': receipt['receipt_sha256'],
                              'resolvers_answered': receipt['resolvers_answered'],
                              'verified': sum(r['status'] == 'verified' for r in receipt['refs']),
                              'refs': len(receipt['refs'])}))
        else:
            result = check_memo(args.memo.read_text(encoding='utf-8'),
                                json.loads(args.receipt.read_text(encoding='utf-8')))
            print(json.dumps(result, indent=2))
            return 0 if result['passed'] else 2
    except (ValueError, OSError, json.JSONDecodeError) as error:
        print('ars_portable: ' + str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
