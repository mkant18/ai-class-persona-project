"""Verify frozen case evidence against current source and write a safe summary."""
import hashlib
import json
from pathlib import Path
import platform
from scripts.chamber_launch import identity_digest

directory = Path(__file__).resolve().parent
current = identity_digest()
runs = []
for name in ('pi-synthetic-002', 'native-synthetic-001'):
    for branch in ('', 'abstention', 'deadlock'):
        path = directory / name / branch / 'result.json'
        result = json.loads(path.read_text(encoding='utf-8'))
        if result['implementation'] != current:
            raise RuntimeError('Current source differs from actual case evidence')
        if result['replay'] != 'passed' or result['tally']['denominator'] != 3:
            raise RuntimeError('Case/replay verification failed')
        expected = 'deadlocked' if branch == 'deadlock' else 'closed'
        if result['phase'] != expected:
            raise RuntimeError('Unexpected case outcome')
        runs.append({key: result[key] for key in ('phase', 'generations', 'stages', 'replay', 'forum_sha256', 'image')}
                    | {'run': name, 'branch': branch or 'main'})

def tree_hash(path):
    digest = hashlib.sha256()
    for file in sorted(path.rglob('*')):
        if file.is_file():
            digest.update(file.relative_to(path).as_posix().encode() + b'\0' + hashlib.sha256(file.read_bytes()).digest())
    return digest.hexdigest()

pi_modules = Path.home() / '.pi/agent/install/releases/1.0.4/node_modules/@earendil-works'
root = directory.parents[1]
native = root / '.chamber-runtime/codex-current/node_modules/@openai/codex-win32-x64/vendor/x86_64-pc-windows-msvc/bin/codex.exe'
summary = dict(label='SYNTHETIC infrastructure evidence, not adopted personas or Michael conclusions',
               date='2026-10-15', timezone='America/New_York', python=platform.python_version(), node='v22.21.0',
               docker='Desktop4.85.0/Engine29.6.2/Linuxamd64',
               final_image='sha256:725926c22fdd8ff270983e427485e74033dc2ae41f1444ecd15ea249eb06e27d',
               source=current, runs=runs, known_final_case_generations=sum(r['generations'] for r in runs),
               tests='52 passed; tests-004.txt includes actual Docker integration and separately identified software fixtures',
               native_binary_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),
               pi_package_dist_sha256=tree_hash(pi_modules / 'pi-coding-agent/dist'),
               pi_ai_dist_sha256=tree_hash(pi_modules / 'pi-ai/dist'),
               native_catalog_sha256=hashlib.sha256((directory / 'sol/native-text-catalog.json').read_bytes()).hexdigest(),
               auth='Native managed ChatGPT OAuth in dedicated home; Pi openai-codex OAuth refreshed through supported SDK',
               configured_vs_observed={'Pi': 'outgoing pretransport request tools absent, tool_choice none, one input, no prior response; real model completions',
                   'Codex': 'pinned catalog/source-derived tools0, effective config/environments/MCP/instructionSources checked; live final-text-only challenge and full cases; outgoing tools JSON not captured'},
               secure_admission='BLOCKED; existing unconditional refusal retained, no verified boolean added',
               real_case='DEFERRED: Michael task/answer form/writer exposure/evidence/human verification prerequisites',
               V2='Claude and Grok excluded from V1 per Michael',
               secrets='No auth files/tokens/real credential values copied into packets, images or archives')
with (directory / 'verification-summary.json').open('x', encoding='utf-8') as stream:
    json.dump(summary, stream, ensure_ascii=False, indent=2)
print(json.dumps({'runs': len(runs), 'actual_generations': summary['known_final_case_generations'],
                  'current_source_matches': True, 'secure_admission': 'blocked'}))
