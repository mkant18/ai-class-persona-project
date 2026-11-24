"""Freeze exact review text artifacts into bounded Notion attachments."""
import hashlib
import json
from pathlib import Path

folder = Path(__file__).resolve().parent
root = folder.parents[1]
paths = [folder.with_suffix('.md'), root / 'task-state.md', root / 'process/SUMMARY.md']
paths.extend(p for p in sorted(folder.iterdir()) if p.is_file()
             and not p.name.startswith('evidence-part-')
             and p.name not in {'artifact-manifest.json', 'filing-receipt.json'})
rows = []
for path in paths:
    raw = path.read_bytes()
    rows.append({'path': path.relative_to(root).as_posix(), 'size': len(raw),
                 'sha256': hashlib.sha256(raw).hexdigest(), 'content': raw.decode('utf-8')})
manifest = [{k: v for k, v in row.items() if k != 'content'} for row in rows]
(folder / 'artifact-manifest.json').write_text(json.dumps(manifest, indent=2)+'\n', encoding='utf-8', newline='\n')
parts, current = [], []
for row in rows:
    candidate = current + [row]
    if len(json.dumps(candidate, ensure_ascii=False).encode()) > 150_000 and current:
        parts.append(current)
        current = [row]
    else:
        current = candidate
if current:
    parts.append(current)
for index, part in enumerate(parts, 1):
    path = folder / f'evidence-part-{index:02}.json'
    path.write_text(json.dumps(part, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')
    print(path.name, path.stat().st_size)
