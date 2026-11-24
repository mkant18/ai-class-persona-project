"""One bounded qualification attempt; preserve safe failures and never retry."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.chamber_gateway import GatewayError, gateway_failure
from scripts.chamber_live_provider import qualify

HERE = Path(__file__).parent
preview = json.loads((ROOT / 'process/revision-2026-11-24-recent-query-reruns/hiring-2027-packet.json').read_text(encoding='utf-8'))
packet = {key: preview[key] for key in ('question', 'sources')}
try:
    result = qualify(ROOT / '.chamber-runtime/qualification-brief-position-20261124-001', preview_packet=packet)
except GatewayError as error:
    result = {'status': 'blocked', 'failure': gateway_failure(error), 'retry': False,
              'hiring_run_started': False, 'historical_unknown_attempt': 'preserved; not retried'}
    (HERE / 'native-qualification-result.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result))
    sys.exit(1)
(HERE / 'native-qualification-result.json').write_text(json.dumps({'status': 'qualified', 'receipt': result}, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'status': 'qualified', 'checks': result['checks']}))
