"""Archive this task's exact dispatches/outputs; exclude reasoning and raw tool output."""
import json
from pathlib import Path

session = Path('C:/Users/micha/.codex/sessions/2026/10/15/rollout-2026-10-15T14-59-44-01a140ef-414c-79f1-8659-010f0bb45514.jsonl')
records = []
for line in session.read_text(encoding='utf-8').splitlines():
    try:
        row = json.loads(line)
    except ValueError:
        continue
    payload = row.get('payload') or {}
    kind = payload.get('type')
    if kind == 'function_call' and payload.get('name') in {'spawn_agent', 'followup_task', 'send_message', 'request_user_input_async'}:
        records.append({'timestamp': row.get('timestamp'), 'kind': 'exact_dispatch_or_question',
                        'name': payload['name'], 'call_id': payload.get('call_id'),
                        'arguments': payload.get('arguments')})
    elif kind == 'agent_message':
        records.append({'timestamp': row.get('timestamp'), 'kind': 'exact_implementation_agent_output',
                        'author': payload.get('author'), 'recipient': payload.get('recipient'),
                        'content': payload.get('content')})
    elif kind == 'message' and payload.get('role') == 'user':
        records.append({'timestamp': row.get('timestamp'), 'kind': 'exact_user_message',
                        'content': payload.get('content')})
    elif kind == 'custom_tool_call' and payload.get('name') == 'exec':
        records.append({'timestamp': row.get('timestamp'), 'kind': 'exact_coordinator_tool_input',
                        'input': payload.get('input')})
output = Path(__file__).with_name('collaboration-and-actions.json')
with output.open('x', encoding='utf-8') as stream:
    json.dump({'scope': 'Current task only. Excludes internal reasoning, system/developer messages, credential-bearing or unrelated raw tool outputs. Filing receipts captured separately.',
               'records': records}, stream, ensure_ascii=False, indent=2)
print(json.dumps({'records': len(records), 'path': str(output), 'bytes': output.stat().st_size}))
