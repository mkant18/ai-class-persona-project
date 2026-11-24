"""Collect final acceptance evidence and verify historical files stayed unchanged."""
import hashlib
import json
from pathlib import Path
import subprocess

folder = Path(__file__).resolve().parent
root = folder.parents[1]
suite = json.loads((folder / 'unittest-summary.json').read_text())
doctor = json.loads((folder / 'doctor-final.json').read_text(encoding='utf-8-sig'))
journey = json.loads((folder / 'final-lock-cleanup/operator-journey.json').read_text())
assert suite['successful'] and doctor['overall'] == 'pass' and journey['status'] == 'passed'
baseline = 'f909a7054c62617cce81c99f9a6b8fa2eb5b7beb'
scope = ['--', 'rounds', 'agents', 'process/runs']
base_tree = subprocess.check_output(['git', 'ls-tree', '-r', baseline, *scope], cwd=root)
head_tree = subprocess.check_output(['git', 'ls-tree', '-r', 'HEAD', *scope], cwd=root)
assert base_tree == head_tree, 'Protected Git trees changed'
subprocess.run(['git', 'diff', '--quiet', baseline, *scope], cwd=root, check=True)
rows = [dict(path=line.split('\t', 1)[1], git_blob=line.split('\t', 1)[0].split()[2])
        for line in base_tree.decode().splitlines()]
summary = dict(suite=suite, doctor=doctor['overall'], operator={k:v for k,v in journey.items() if k != 'files'},
               final_cleanup_regressions='86 passed; final independent subset 8 passed',
               suite_scope='Full suite snapshot before final close-error cleanup; all affected modules retested afterward.',
               protected_files=rows, implementation_commit=subprocess.check_output(
                   ['git', 'rev-parse', 'HEAD'], cwd=root).decode().strip(),
               limitations=['Docker skipped', 'No live inference or provider qualification',
                            'No real archive purge or retention move', 'Live GitBook rendering unverified'])
(folder / 'verification-summary.json').write_text(json.dumps(summary, indent=2)+'\n', encoding='utf-8')
print(json.dumps({k:v for k,v in summary.items() if k != 'protected_files'}))
