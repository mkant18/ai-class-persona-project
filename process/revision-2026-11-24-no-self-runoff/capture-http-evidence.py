"""Capture a deterministic HTTP-entry acceptance store; no native model calls.

Run from the repository root with python process/revision-2026-11-24-no-self-runoff/capture-http-evidence.py.
The test's private launch capability and HTTP session cookie are never archived.
"""
import hashlib
import json
from pathlib import Path
import sys
import tarfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tests.test_chamber_web import WebHTTPTests


def main():
    target = Path(__file__).parent
    archive = target / 'http-entry-evidence.tar.xz'
    if archive.exists():
        raise RuntimeError('Preserve existing evidence; use a new version for another capture')
    test = WebHTTPTests('test_http_entry_runs_real_supervisor_runoff_with_injected_text_only_provider')
    test.setUp()
    try:
        test.test_http_entry_runs_real_supervisor_runoff_with_injected_text_only_provider()
        runs = list((test.path / 'runs').iterdir())
        if len(runs) != 1:
            raise RuntimeError('Expected exactly one acceptance run')
        run = runs[0]
        members = []
        with tarfile.open(archive, 'x:xz') as tar:
            for path in sorted(run.rglob('*')):
                if not path.is_file() or path.suffix not in {'.json', '.jsonl', '.txt'}:
                    continue
                raw = path.read_bytes()
                name = path.relative_to(run).as_posix()
                members.append({'path': name, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()})
                tar.add(path, arcname=name, recursive=False)
        with tarfile.open(archive, 'r:xz') as tar:
            for member in members:
                raw = tar.extractfile(member['path']).read()
                assert len(raw) == member['bytes'] and hashlib.sha256(raw).hexdigest() == member['sha256']
        result = json.loads((run / 'result.json').read_text(encoding='utf-8'))
        events = json.loads((run / 'export.json').read_text(encoding='utf-8'))['events']
        dispatches = [json.loads(path.read_text(encoding='utf-8')) for path in (run / 'bundles').glob('*/dispatch.json')]
        summary = {'scope': 'Real HTTP entry and supervisor/broker; injected deterministic text, zero native inference',
                   'phase': result['phase'], 'accepted_stages': result['stages'],
                   'ballot_rounds': [e['body'] for e in events if e['kind'] == 'tally'],
                   'briefs': len([e for e in events if e['kind'] == 'brief']),
                   'maximum_prompt_bytes': max(d['prompt']['byte_count'] for d in dispatches),
                   'archive_sha256': hashlib.sha256(archive.read_bytes()).hexdigest(),
                   'all_archive_members_read_back_exactly': True,
                   'excluded': 'Desk launch capability, HTTP cookie, lock/ownership files and unrelated runtime data.',
                   'members': members}
        (target / 'http-entry-acceptance.json').write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8')
        print(json.dumps({k: summary[k] for k in ('scope', 'phase', 'accepted_stages', 'briefs', 'maximum_prompt_bytes')}))
    finally:
        test.doCleanups()


if __name__ == '__main__':
    main()
