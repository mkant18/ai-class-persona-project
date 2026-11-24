"""Offline runtime review repros; uses only synthetic inputs and fake adapters."""
import copy
import json
import tempfile
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.agent_contract import compile_request, validate_definitions
from scripts.agent_supervisor import Supervisor
from scripts.chamber_runtime import BrokerRuntime
from scripts.provider_adapters import FakeAdapter

ROOT = Path.cwd()
request = json.loads((ROOT / 'tests/fixtures/agent-contract/request-a1.json').read_text())
agents = {name: json.loads((ROOT / ref).read_text()) for name, ref in request['agents'].items()}
workflow = json.loads((ROOT / request['workflow']).read_text())
workflow['stages'][0]['operation'] = {'id': 'ballot', 'broker_operation': 'vote', 'params': {}}
validated = validate_definitions(agents, workflow)
print('missing_vote_contract_accepted:', validated['A1']['operation']['broker_operation'])
print('effective_vote_output_keys:', agents['synthetic-a1']['output_contract']['exact_keys'])

request['routes']['synthetic-a1']['A1']['limits']['output_bytes'] = 8192
dispatch, prompt = compile_request(request, ROOT)
with tempfile.TemporaryDirectory(prefix='runtime-review-', dir=ROOT / '.chamber-runtime') as temporary:
    base = Path(temporary)
    broker = BrokerRuntime(base / 'broker', ['fixture-a'], {'fixture-a-clerk': 'fixture-a'}, 'Synthetic only', mode='protocol')
    supervisor = Supervisor(base / 'supervisor', broker, lambda route: FakeAdapter(route, completion=json.dumps({'body': 'x' * 3000})))
    try:
        first = supervisor.execute(dispatch, prompt.decode(), attempt_id='oversize')
        print('first_failure:', first['failure'])
        supervisor.adapter_factory = lambda route: FakeAdapter(route, completion=json.dumps({'body': 'valid repair'}))
        try:
            supervisor.execute(dispatch, prompt.decode(), attempt_id='repair')
        except ValueError as exc:
            print('valid_repair_rejected:', str(exc))
    finally:
        supervisor.close()
        broker.close()


# A malformed vote definition passes the frozen compiler and reaches inference.
from scripts.agent_contract import _compile_request
vote_request = json.loads((ROOT / 'tests/fixtures/agent-contract/request-a1.json').read_text())
definitions = {ref: json.loads((ROOT / ref).read_text()) for ref in [vote_request['workflow'], *vote_request['agents'].values()]}
definitions[vote_request['workflow']]['stages'][0]['operation'] = {'id': 'ballot', 'broker_operation': 'vote', 'params': {}}
vote_request['operation'] = definitions[vote_request['workflow']]['stages'][0]['operation']
vote_dispatch, vote_prompt = _compile_request(vote_request, definitions.__getitem__)
with tempfile.TemporaryDirectory(prefix='runtime-review-', dir=ROOT / '.chamber-runtime') as temporary:
    base = Path(temporary)
    broker = BrokerRuntime(base / 'broker', ['fixture-a'], {'fixture-a-clerk': 'fixture-a'}, 'Synthetic only', mode='protocol', rounds=1)
    def call(actor, request_id, operation, **params):
        token = broker.issue_session(broker.coordinator_key, actor)
        return broker.call(token, request_id, operation, **params)
    call('fixture-a', 'initial', 'post', channel='fixture-a', kind='initial', body='s')
    call('fixture-a-clerk', 'clerk', 'post', channel='fixture-a', kind='clerk-note', body='s')
    broker.coordinator_call(broker.coordinator_key, 'advance1', 'advance')
    call('fixture-a', 'memo', 'post', channel='fixture-a', kind='memorandum', body='s')
    broker.coordinator_call(broker.coordinator_key, 'advance2', 'advance')
    call('fixture-a', 'candidate', 'candidate', answer_id='yes', body='s')
    call('fixture-a', 'argument', 'post', channel='MAIN_Chamber', kind='argument', body='s')
    broker.coordinator_call(broker.coordinator_key, 'advance3', 'advance')
    supervisor = Supervisor(base / 'supervisor', broker, lambda route: FakeAdapter(route, completion='{"body":"s"}'))
    try:
        try:
            supervisor.execute(vote_dispatch, vote_prompt.decode(), attempt_id='missing-contract')
        except KeyError as exc:
            print('vote_execution_error:', repr(exc), 'durable_state:', supervisor._record('missing-contract')['state'])
    finally:
        supervisor.close()
        broker.close()

with tempfile.TemporaryDirectory(prefix='runtime-review-', dir=ROOT / '.chamber-runtime') as temporary:
    target = Path(temporary) / 'broker'
    try:
        BrokerRuntime(target, ['fixture-a'], {}, 'Synthetic only', mode='protocol')
    except ValueError as original:
        try:
            valid = BrokerRuntime(target, ['fixture-a'], {'fixture-clerk': 'fixture-a'}, 'Synthetic only', mode='protocol')
        except RuntimeError as second:
            print('retry_during_error_handler:', str(second))
        else:
            valid.close()
