"""Deterministic registry-driven chamber operator; live and production admission stay blocked.

Usage:
  python -m scripts.chamber_ask --agent-synthetic --output DIR [--routes FILE] [--scenario majority|abstention|deadlock] [--fault CHECKPOINT]
  python -m scripts.chamber_ask --agent-recover --output DIR
  python -m scripts.chamber_ask --self-test

The operator delegates to ChamberAgents, which uses the adopted registry, agent supervisor and durable broker.
Recovery uses only its frozen output manifest. No inference or secure/production admission occurs here.
"""
import argparse
import json
import sys
from pathlib import Path


def self_test():
    import tempfile
    from scripts.chamber_agents import run_chamber_agents

    with tempfile.TemporaryDirectory(prefix='chamber-ask-') as directory:
        result = run_chamber_agents(Path(directory) / 'majority')
    if (result.get('mode') != 'deterministic-synthetic' or result.get('phase') != 'closed'
            or result.get('agents') != 9 or result.get('provider_inference_calls') != 0):
        raise RuntimeError('Registry workflow self-test did not reach the expected software-only result')
    print('chamber_ask self-test passed through ChamberAgents; no inference or isolation evidence.')
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('question', nargs='?')
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument('--agent-synthetic', action='store_true', help='Run the registry-driven deterministic software workflow')
    mode.add_argument('--agent-recover', action='store_true', help='Recover a run from its frozen manifest')
    mode.add_argument('--self-test', action='store_true', help='Run a deterministic registry workflow check')
    ap.add_argument('--output', help='Fresh run directory, or existing directory for recovery')
    ap.add_argument('--routes', help='Complete per-agent/stage route JSON; deterministic fake routes only')
    ap.add_argument('--scenario', choices=('majority', 'abstention', 'deadlock'))
    ap.add_argument('--fault', choices=('after-initial', 'after-argument-1', 'after-argument-2',
                                        'after-argument-3', 'before-tally', 'after-winning'))
    # Retired live flags remain parseable so they can be refused before any input or service is touched.
    ap.add_argument('--sources', nargs='*')
    ap.add_argument('--provider', choices=('codex', 'pi', 'openrouter'))
    ap.add_argument('--model')
    ap.add_argument('--upstream')
    ap.add_argument('--research-methods')
    ap.add_argument('--port', type=int)
    ap.add_argument('--no-open', action='store_true')
    ap.add_argument('--yes-non-secure', action='store_true', help='Retired live option; rejected')
    args = ap.parse_args(argv)

    has_live_options = (args.question is not None or args.sources is not None or args.provider is not None
                        or args.model is not None or args.upstream is not None
                        or args.research_methods is not None or args.port is not None
                        or args.no_open or args.yes_non_secure)
    if args.agent_synthetic or args.agent_recover:
        if has_live_options:
            ap.error('agent commands reject question, live/provider, source, research, and viewer options')
        if not args.output:
            ap.error('--output required for agent commands')
        if args.agent_recover and (args.routes or args.scenario or args.fault):
            ap.error('--agent-recover uses only its frozen output manifest')
        try:
            from scripts.agent_contract import load_json
            from scripts.chamber_agents import run_chamber_agents

            routes = load_json(Path(args.routes).read_text(encoding='utf-8')) if args.routes else None
            result = run_chamber_agents(args.output, resume=args.agent_recover,
                                        scenario=args.scenario or 'majority', routes=routes, fault=args.fault)
        except (RuntimeError, ValueError, OSError) as exc:
            print(json.dumps({'status': 'blocked', 'error': type(exc).__name__, 'reason': str(exc),
                              'fallback': False}), file=sys.stderr)
            return 1
        print(json.dumps(result, ensure_ascii=False, sort_keys=True))
        return 0
    if args.self_test:
        if has_live_options or args.routes or args.scenario or args.fault or args.output:
            ap.error('--self-test cannot be combined with operator or legacy options')
        try:
            return self_test()
        except (RuntimeError, ValueError, OSError) as exc:
            print(json.dumps({'status': 'blocked', 'error': type(exc).__name__, 'reason': str(exc),
                              'fallback': False}), file=sys.stderr)
            return 1
    ap.error('question-driven live/production admission is blocked; use --agent-synthetic --output DIR for deterministic software-only runs')


if __name__ == '__main__':
    sys.exit(main())
