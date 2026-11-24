"""Offline review repros. Uses disposable files; no inference or installation."""
from pathlib import Path
import contextlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts import project_doctor
from scripts.chamber_manual import export_stage, import_stage
from scripts.chamber_runtime import BrokerRuntime

results = {}
results['npm_lookup'] = shutil.which('npm')
try:
    result = subprocess.run(['npm', '--version'], capture_output=True, text=True, timeout=15)
    results['npm_argv'] = {'returncode': result.returncode, 'stdout': result.stdout, 'stderr': result.stderr}
except OSError as error:
    results['npm_argv'] = {'error': type(error).__name__, 'detail': str(error)}

with patch.object(project_doctor, 'run_quick_summary', return_value={'overall': 'pass', 'lines': [('test', 'pass', '')]}), \
     patch.object(project_doctor, 'build_report') as full, \
     patch.object(sys, 'argv', ['project_doctor', '--quick', '--tier', '2', '--provider', 'codex']), \
     contextlib.redirect_stdout(io.StringIO()):
    try:
        project_doctor.main()
    except SystemExit as error:
        results['doctor_quick_tier2'] = {'exit': error.code, 'tier_report_called': full.called}

with tempfile.TemporaryDirectory(prefix='surface-review-', dir=Path(__file__).parent) as directory:
    root = Path(directory)
    packet, card, body = (root / name for name in ('packet.txt', 'card.txt', 'return.txt'))
    packet.write_text('SYNTHETIC fixture packet', encoding='utf-8')
    card.write_text('SYNTHETIC fixture card', encoding='utf-8')
    body.write_text('Position: x\nMechanism: fixture\nStrongest objection: synthetic\nEvidence limits: synthetic\nMethods: no tools\n', encoding='utf-8')
    roster = ['fixture-a', 'fixture-b', 'fixture-c']
    broker = BrokerRuntime(root / 'store', roster, {actor + '-clerk': actor for actor in roster}, 'SYNTHETIC', mode='protocol')
    try:
        stage = root / 'stage'
        envelope = export_stage(broker, actor='fixture-a', out_dir=stage, packet_path=packet, card_path=card, run_id='fixture-review')
        # Simulates a malformed exported envelope; prompt and packet hashes remain intact.
        del envelope['run_id']
        (stage / 'envelope.json').write_text(json.dumps(envelope), encoding='utf-8')
        before = len(broker.forum.events)
        try:
            import_stage(broker, stage_dir=stage, body_path=body)
        except Exception as error:
            results['manual_missing_run_id'] = {
                'error': type(error).__name__, 'detail': str(error),
                'events_added_despite_failure': len(broker.forum.events) - before,
                'receipt_exists': (stage / 'stage-receipt.json').exists(),
                'accepted_event': broker.forum.events[-1],
            }
    finally:
        broker.close()
print(json.dumps(results, indent=2))
