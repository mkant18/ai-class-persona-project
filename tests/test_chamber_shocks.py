import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts import chamber_shocks as cs
from scripts.chamber_stress import personas

ROOT = Path(__file__).resolve().parents[1]
GOOD_MEMO = (
    'Shock 1 argument text.\n\n## Citations\n\n| Link | Status |\n|---|---|\n'
    '| https://doi.org/10.1000/xyz | verified |\n| https://example.org/paper | unverified |\n\n'
    '## Methods\n\nRan the skill. Saw no other perspective.\n')


def assistant(*blocks):
    return {'type': 'assistant', 'message': {'content': list(blocks)}}


def tool_use(use_id, name, **inputs):
    return {'type': 'tool_use', 'id': use_id, 'name': name, 'input': inputs}


def tool_result(use_id, error=False, content='ok'):
    return {'type': 'user', 'message': {'content': [{'type': 'tool_result', 'tool_use_id': use_id,
                                                      'is_error': error, 'content': content}]}}


def good_events(memo=GOOD_MEMO):
    return [
        assistant(tool_use('t1', 'Skill', skill='academic-research-skills:deep-research')), tool_result('t1'),
        assistant(tool_use('t2', 'Bash', command='python3 scripts/semantic_scholar_client.py 10.1000/xyz')),
        tool_result('t2'),
        assistant(tool_use('t3', 'Bash', command='curl https://api.crossref.org/works/10.1000/xyz')), tool_result('t3'),
        {'type': 'result', 'subtype': 'success', 'is_error': False, 'result': memo},
    ]


def as_log(events):
    return ''.join(json.dumps(e) + '\n' for e in events)


def passed(gate, name):
    return next(c for c in gate['checks'] if c['name'] == name)['ok']


class GateTests(unittest.TestCase):
    def test_full_run_passes(self):
        gate = cs.evaluate_gate(good_events(), GOOD_MEMO)
        self.assertTrue(gate['passed'], gate)

    def test_no_skill_call_fails(self):
        events = [e for e in good_events() if not any(b.get('name') == 'Skill' for b in cs._blocks(e))]
        gate = cs.evaluate_gate(events, GOOD_MEMO)
        self.assertFalse(gate['passed'])
        self.assertFalse(passed(gate, 'skill_invoked'))

    def test_skill_error_does_not_count(self):
        events = good_events()
        events[1] = tool_result('t1', error=True)
        self.assertFalse(passed(cs.evaluate_gate(events, GOOD_MEMO), 'skill_invoked'))

    def test_wrong_skill_does_not_count(self):
        events = good_events()
        events[0] = assistant(tool_use('t1', 'Skill', skill='something-else'))
        self.assertFalse(passed(cs.evaluate_gate(events, GOOD_MEMO), 'skill_invoked'))

    def test_one_resolver_is_not_enough(self):
        events = good_events()
        del events[4:6]
        gate = cs.evaluate_gate(events, GOOD_MEMO)
        self.assertFalse(passed(gate, 'resolver_calls'))

    def test_failed_resolver_call_is_not_counted(self):
        events = good_events()
        events[5] = tool_result('t3', error=True)
        self.assertFalse(passed(cs.evaluate_gate(events, GOOD_MEMO), 'resolver_calls'))

    def test_two_calls_to_one_resolver_are_not_two_resolvers(self):
        events = good_events()
        events[4] = assistant(tool_use('t3', 'Bash', command='python3 scripts/semantic_scholar_client.py again'))
        self.assertFalse(passed(cs.evaluate_gate(events, GOOD_MEMO), 'resolver_calls'))

    def script_run_events(self, script, output, command='python -I resolver_check.py'):
        events = good_events()
        del events[2:6]  # drop the two direct resolver calls
        events[2:2] = [
            assistant(tool_use('w1', 'Write', file_path='/tmp/work/resolver_check.py', content=script)),
            tool_result('w1'),
            assistant(tool_use('b1', 'Bash', command=command)), tool_result('b1', content=output)]
        return events

    CHECK_SCRIPT = ('from crossref_client import CrossrefClient\n'
                    'from semantic_scholar_client import SemanticScholarClient\nITEMS = []\n')
    ROUND2_SCRIPT = ('from openalex_client import OpenAlexClient\n'
                     'from semantic_scholar_client import SemanticScholarClient\nprint("x")\n')
    # Shapes taken from Builders attempt 2 (9 Dec 2026): real answers beside a dead link and a rate-limited index.
    CHECK_OUTPUT = (
        '[{"id": "E2", "checks": [{"index": "crossref-doi", "hit": false, "title": null, "DOI": null},\n'
        ' {"index": "crossref-title", "hit": true, "title": ["Large Legal Fictions"], "DOI": "10.1093/jla/laae003"},\n'
        ' {"index": "semantic-scholar", "error": "SemanticScholarUnavailable: S2 API HTTP 429 after 3 retries"},\n'
        ' {"index": "url", "url": "https://crosby.com/x", "status": -1, '
        '"snippet": "network error: URLError: <urlopen error [Errno 11001] getaddrinfo failed>"}]}]')
    ROUND2_OUTPUT = (
        '{"openalex": [{"id": "E2", "hit": true, "id_field": "https://openalex.org/W4400047099", "year": 2024}],\n'
        ' "s2": [{"id": "E2", "result": {"matched": true, "paperId": "3d3a55074000b375625c6233332f08648430d413"}}]}')

    def run_scripts(self, *runs):
        events = good_events()
        del events[2:6]
        extra = []
        for number, (name, script, output) in enumerate(runs):
            extra += [assistant(tool_use('w%d' % number, 'Write', file_path='/tmp/work/' + name, content=script)),
                      tool_result('w%d' % number),
                      assistant(tool_use('b%d' % number, 'Bash', command='cd /tmp/work && python -I ' + name + ' 2>&1 | tail -80')),
                      tool_result('b%d' % number, content=output)]
        events[2:2] = extra
        return cs.evaluate_gate(events, GOOD_MEMO)

    def test_attempt_two_shape_passes_on_crossref_and_openalex_despite_dead_link(self):
        gate = self.run_scripts(('resolver_check.py', self.CHECK_SCRIPT, self.CHECK_OUTPUT),
                                ('resolver_round2.py', self.ROUND2_SCRIPT, self.ROUND2_OUTPUT))
        detail = next(c for c in gate['checks'] if c['name'] == 'resolver_calls')
        self.assertTrue(detail['ok'], detail)
        self.assertIn('crossref', detail['detail'])
        self.assertIn('openalex', detail['detail'])

    def test_rate_limited_resolver_alone_does_not_count(self):
        gate = self.run_scripts(('resolver_check.py', self.CHECK_SCRIPT, self.CHECK_OUTPUT))
        detail = next(c for c in gate['checks'] if c['name'] == 'resolver_calls')
        self.assertFalse(detail['ok'], detail)  # only crossref answered; semantic-scholar returned an error

    DISPLACED_SCRIPT = (
        'from semantic_scholar_client import SemanticScholarClient\nfrom openalex_client import OpenAlexClient\n'
        'from crossref_client import CrossrefClient\nfrom arxiv_client import ArxivClient\n'
        'print("   ", label, "->", json.dumps(keys))\nshow("s2", s2.lookup({"title": title}))\n'
        'oa.title_search(title="Generative AI at Work")\n')
    DISPLACED_OUTPUT = (
        '== Dahl et al Large Legal Fictions\n'
        '    openalex -> {"title": "Large Legal Fictions: Profiling", "doi": "https://doi.org/10.1093/jla/laae003", '
        '"id": "https://openalex.org/W4400047099"}\n'
        '    crossref -> {"title": ["Large Legal Fictions: Profiling"], "container-title": ["Journal of Legal Analysis"]}\n'
        '    arxiv -> {"title": "Large Legal Fictions: Profiling", "year": 2024}\n'
        '    s2 ERROR SemanticScholarUnavailable S2 API HTTP 429 after 3 retries\n'
        '== Hui Reshef Zhou\n    openalex -> None\n    crossref -> None\n    arxiv -> None\n')

    def test_displaced_labelled_lines_pass_on_three_resolvers(self):
        gate = self.run_scripts(('_verify.py', self.DISPLACED_SCRIPT, self.DISPLACED_OUTPUT))
        detail = next(c for c in gate['checks'] if c['name'] == 'resolver_calls')
        self.assertTrue(detail['ok'], detail)
        for name in ('openalex', 'crossref', 'arxiv'):
            self.assertIn(name, detail['detail'])

    def test_none_err_and_not_matched_lines_never_count(self):
        output = ('    openalex -> None\n    crossref -> None\n    arxiv -> None\n'
                  '    s2 ERROR SemanticScholarUnavailable S2 API HTTP 429 after 3 retries\n'
                  '    s2 -> {"matched": false, "paperId": null}\n    crossref ERR URLError boom\n')
        gate = self.run_scripts(('_verify.py', self.DISPLACED_SCRIPT, output))
        self.assertFalse(passed(gate, 'resolver_calls'))

    def test_one_labelled_resolver_alone_is_not_enough(self):
        output = ('    openalex -> {"title": "Generative AI at Work", "id": "https://openalex.org/W4407142724"}\n'
                  '    crossref -> None\n    arxiv -> None\n')
        gate = self.run_scripts(('_verify.py', self.DISPLACED_SCRIPT, output))
        self.assertFalse(passed(gate, 'resolver_calls'))

    def test_full_crossref_record_with_doi_counts(self):
        output = ('    crossref -> {"indexed": {"version": "4.11.3"}, "publisher": "University of Chicago Press", '
                  '"DOI": "10.1086/718327", "title": ["AI and Jobs"]}\n'
                  '    openalex -> {"id": "https://openalex.org/W4224990248", "title": "AI and Jobs"}\n')
        gate = self.run_scripts(('_verify2.py', self.DISPLACED_SCRIPT, output))
        self.assertTrue(passed(gate, 'resolver_calls'))

    def test_labelled_line_typed_into_script_does_not_count(self):
        script = self.DISPLACED_SCRIPT + '# W4400047099 and "Journal of Legal Analysis" and 10.1093/jla/laae003\n'
        output = ('    openalex -> {"title": "x" , "id": "https://openalex.org/W4400047099"}\n'
                  '    crossref -> {"title": ["Large Legal Fictions: Profiling"], "container-title": ["Journal of Legal Analysis"]}\n')
        gate = self.run_scripts(('_verify.py', script, output))
        self.assertFalse(passed(gate, 'resolver_calls'))

    def test_script_without_the_client_import_does_not_count(self):
        gate = self.run_scripts(('resolver_check.py', 'print("hello")\n', self.CHECK_OUTPUT),
                                ('resolver_round2.py', 'print("hello")\n', self.ROUND2_OUTPUT))
        self.assertFalse(passed(gate, 'resolver_calls'))

    def test_ids_typed_into_the_script_do_not_count(self):
        script = self.ROUND2_SCRIPT + '# W4400047099 3d3a55074000b375625c6233332f08648430d413\n'
        gate = self.run_scripts(('resolver_check.py', self.CHECK_SCRIPT, self.CHECK_OUTPUT),
                                ('resolver_round2.py', script, self.ROUND2_OUTPUT))
        self.assertFalse(passed(gate, 'resolver_calls'))  # openalex and s2 evidence was typed, not fetched; crossref alone

    def test_unrun_or_unwritten_script_does_not_count(self):
        events = good_events()
        del events[2:6]
        events[2:2] = [assistant(tool_use('b0', 'Bash', command='python -I never_written.py')),
                       tool_result('b0', content=self.ROUND2_OUTPUT + self.CHECK_OUTPUT)]
        self.assertFalse(passed(cs.evaluate_gate(events, GOOD_MEMO), 'resolver_calls'))

    def test_long_argument_before_skill_fails(self):
        events = [assistant({'type': 'text', 'text': 'word ' * 400})] + good_events()
        self.assertFalse(passed(cs.evaluate_gate(events, GOOD_MEMO), 'skill_before_argument'))

    def test_short_narration_before_skill_is_fine(self):
        events = [assistant({'type': 'text', 'text': 'I will load the skill first.'})] + good_events()
        self.assertTrue(passed(cs.evaluate_gate(events, GOOD_MEMO), 'skill_before_argument'))

    def test_link_without_status_fails(self):
        memo = GOOD_MEMO.replace('| verified |', '| fine |')
        gate = cs.evaluate_gate(good_events(memo), memo)
        self.assertFalse(passed(gate, 'citations_marked'))

    def test_memo_without_links_fails(self):
        memo = '## Citations\n\nnone\n\n## Methods\n\nx\n'
        self.assertFalse(passed(cs.evaluate_gate(good_events(memo), memo), 'citations_marked'))

    def test_missing_sections_fail(self):
        memo = 'text https://a.org verified'
        self.assertFalse(passed(cs.evaluate_gate(good_events(memo), memo), 'required_sections'))

    def test_session_error_fails(self):
        events = good_events()
        events[-1] = {'type': 'result', 'subtype': 'error_max_turns', 'is_error': True, 'result': ''}
        self.assertFalse(passed(cs.evaluate_gate(events, GOOD_MEMO), 'session_finished'))

    def test_skill_merely_mentioned_in_args_does_not_count(self):
        events = good_events()
        events[0] = assistant(tool_use('t1', 'Skill', skill='academic-pipeline', args='then deep-research'))
        self.assertFalse(passed(cs.evaluate_gate(events, GOOD_MEMO), 'skill_invoked'))

    def test_bare_and_slash_skill_names_count(self):
        for name in ('deep-research', '/academic-research-skills:deep-research'):
            events = good_events()
            events[0] = assistant(tool_use('t1', 'Skill', command=name))
            self.assertTrue(passed(cs.evaluate_gate(events, GOOD_MEMO), 'skill_invoked'), name)

    def test_empty_resolver_output_is_not_counted(self):
        events = good_events()
        events[3] = tool_result('t2', content='')
        self.assertFalse(passed(cs.evaluate_gate(events, GOOD_MEMO), 'resolver_calls'))

    def test_resolver_output_as_text_blocks_counts(self):
        events = good_events()
        events[3] = tool_result('t2', content=[{'type': 'text', 'text': '{"title": "x"}'}])
        self.assertTrue(passed(cs.evaluate_gate(events, GOOD_MEMO), 'resolver_calls'))

    def test_trailing_punctuation_on_body_link_still_matches_table_row(self):
        memo = 'See https://doi.org/10.1000/xyz.\n\n' + GOOD_MEMO
        self.assertTrue(passed(cs.evaluate_gate(good_events(memo), memo), 'citations_marked'))

    def test_review_flags_report_but_do_not_gate(self):
        flags = cs.review_flags('It is likely, about 30% of firms. This is closest to my card.')
        self.assertIn('probability or likelihood word', flags)
        self.assertIn('percentage', flags)
        self.assertIn('closest-to-card comparison', flags)


class PromptAndEnvTests(unittest.TestCase):
    def setUp(self):
        self.packet = {'id': 'p', 'duty_statement': 'Duty stays.', 'map': 'Worlds A B C.',
                       'shocks': {k: {'title': 'T' + k, 'text': 'Body ' + k} for k in cs.SHOCKS},
                       'evidence_sheet': 'E1.'}
        self.people = {p['slug']: p for p in personas(ROOT)}

    def test_shock_order_follows_world_rotation(self):
        self.assertEqual(cs.shock_order(self.people['builders']), '123')
        self.assertEqual(cs.shock_order(self.people['humanists']), '231')
        self.assertEqual(cs.shock_order(self.people['truth-defenders']), '312')

    def test_prompt_orders_shocks_and_names_skill(self):
        prompt = cs.build_prompt(self.people['humanists'], self.packet)
        self.assertLess(prompt.index('### Shock 2'), prompt.index('### Shock 3'))
        self.assertLess(prompt.index('### Shock 3'), prompt.index('### Shock 1'))
        self.assertIn('deep-research skill in quick mode', prompt)
        self.assertIn('three shocks', prompt)

    def test_shock_subset_prompt(self):
        prompt = cs.build_prompt(self.people['builders'], self.packet, ('1',))
        self.assertIn('one shock', prompt)
        self.assertNotIn('### Shock 2', prompt)

    def test_packet_with_todo_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'packet.json'
            path.write_text(json.dumps(cs.packet_template()), encoding='utf-8')
            with self.assertRaises(ValueError):
                cs.load_packet(path)

    def test_session_env_points_at_ollama_and_strips_inherited_anthropic(self):
        env = cs.session_env('http://127.0.0.1:11434/v1', 'qwen-x', '/tmp/cfg',
                             environ={'ANTHROPIC_API_KEY': 'sk-real', 'CLAUDE_CODE_OAUTH_TOKEN': 'tok', 'PATH': '/bin'})
        self.assertEqual(env['ANTHROPIC_BASE_URL'], 'http://127.0.0.1:11434')
        self.assertEqual(env['ANTHROPIC_AUTH_TOKEN'], 'ollama')
        self.assertEqual(env['ANTHROPIC_API_KEY'], '')
        self.assertEqual(env['ANTHROPIC_MODEL'], 'qwen-x')
        self.assertEqual(env['CLAUDE_CONFIG_DIR'], '/tmp/cfg')
        self.assertNotIn('CLAUDE_CODE_OAUTH_TOKEN', env)
        self.assertEqual(env['PATH'], '/bin')

    def test_session_env_keeps_git_bash_and_blocks_memory_files(self):
        env = cs.session_env('http://127.0.0.1:11434/v1', 'qwen-x', '/tmp/cfg',
                             environ={'CLAUDE_CODE_GIT_BASH_PATH': 'C:/Git/bin/bash.exe', 'CLAUDECODE': '1'})
        self.assertEqual(env['CLAUDE_CODE_GIT_BASH_PATH'], 'C:/Git/bin/bash.exe')
        self.assertNotIn('CLAUDECODE', env)
        self.assertEqual(env['CLAUDE_CODE_DISABLE_CLAUDE_MDS'], '1')
        self.assertEqual(env['CLAUDE_CODE_SUBAGENT_MODEL'], 'qwen-x')
        self.assertEqual(env['ANTHROPIC_DEFAULT_HAIKU_MODEL'], 'qwen-x')

    def test_missing_claude_command_is_refused(self):
        with self.assertRaises(ValueError):
            cs.resolve_claude('no-such-claude-binary-xyz')

    def test_command_loads_pinned_plugin_and_mandate(self):
        command = cs.session_command('claude', '/ars', 'qwen-x', 60)
        self.assertEqual(command[command.index('--plugin-dir') + 1], '/ars')
        self.assertIn('MANDATORY RESEARCH STEP', command[command.index('--append-system-prompt') + 1])
        self.assertIn('Skill', command[command.index('--allowedTools') + 1])


class CheckoutTests(unittest.TestCase):
    def make_repo(self, tmp):
        repo = Path(tmp) / 'ars'
        (repo / '.claude-plugin').mkdir(parents=True)
        (repo / cs.SKILL_NAME).mkdir()
        (repo / '.claude-plugin' / 'plugin.json').write_text('{}', encoding='utf-8')
        (repo / cs.SKILL_NAME / 'SKILL.md').write_text('skill', encoding='utf-8')
        for args in (['init', '-q'], ['add', '.'], ['-c', 'user.email=t@t', '-c', 'user.name=t', 'commit', '-q', '-m', 'x']):
            subprocess.run(['git', '-C', str(repo), *args], check=True, capture_output=True)
        head = subprocess.run(['git', '-C', str(repo), 'rev-parse', 'HEAD'], capture_output=True, text=True,
                              check=True).stdout.strip()
        return repo, head

    def test_pinned_clean_checkout_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo, head = self.make_repo(tmp)
            self.assertEqual(cs.verify_ars_checkout(repo, pin=head), head)

    def test_wrong_commit_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo, _ = self.make_repo(tmp)
            with self.assertRaises(ValueError):
                cs.verify_ars_checkout(repo)  # real pin differs from this throwaway repo

    def test_local_edits_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo, head = self.make_repo(tmp)
            (repo / cs.SKILL_NAME / 'SKILL.md').write_text('edited', encoding='utf-8')
            with self.assertRaises(ValueError):
                cs.verify_ars_checkout(repo, pin=head)

    def test_missing_plugin_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                cs.verify_ars_checkout(tmp)


class RunTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        packet = {'id': 'p', 'duty_statement': 'Duty stays.', 'map': 'Worlds A B C.',
                  'shocks': {k: {'title': 'T' + k, 'text': 'Body ' + k} for k in cs.SHOCKS}, 'evidence_sheet': 'E1.'}
        self.packet = self.dir / 'packet.json'
        self.packet.write_text(json.dumps(packet), encoding='utf-8')
        self.calls = []
        self.work = self.dir / 'scratch'
        self.work.mkdir()
        self.model_in_log = cs.DEFAULT_LOCAL_MODEL

    def runner(self, bad=()):
        def fake(command, env, cwd, prompt, timeout):
            self.calls.append({'command': command, 'env': env, 'cwd': Path(cwd), 'prompt': prompt})
            slug = next(s for s in ('builders', 'displaced') if s.title() in prompt or s in prompt.lower())
            events = [{'type': 'system', 'subtype': 'init', 'model': self.model_in_log}] + good_events()
            if slug in bad:
                events = [e for e in events if not any(b.get('name') == 'Skill' for b in cs._blocks(e))]
            return as_log(events), 0, ''
        return fake

    def go(self, out, **kwargs):
        return cs.run(self.packet, self.dir / out, verify_ars=False, log=lambda _: None, only=['builders', 'displaced'],
                      runner=kwargs.pop('runner', self.runner()), work_root=self.work, **kwargs)

    def test_prompts_only_calls_nothing(self):
        self.go('a', prompts_only=True)
        self.assertEqual(self.calls, [])
        self.assertTrue((self.dir / 'a' / 'prompts' / 'builders.txt').is_file())

    def test_passing_run_keeps_memo_log_and_receipt(self):
        outcome = self.go('b')
        self.assertEqual(outcome['failed'], [])
        out = self.dir / 'b'
        self.assertEqual((out / 'round1' / 'builders.md').read_text(encoding='utf-8'), GOOD_MEMO)
        self.assertTrue((out / 'logs' / 'builders-attempt-1.jsonl').is_file())
        receipt = json.loads((out / 'receipts' / 'builders.json').read_text(encoding='utf-8'))
        self.assertTrue(receipt['gate']['passed'])
        self.assertEqual(receipt['ars_commit'], cs.ARS_PIN)

    def test_each_persona_gets_own_empty_folder_and_config(self):
        self.go('c')
        folders = {call['cwd'] for call in self.calls}
        configs = {call['env']['CLAUDE_CONFIG_DIR'] for call in self.calls}
        self.assertEqual(len(folders), 2)
        self.assertEqual(len(configs), 2)
        self.assertNotIn(next(iter(configs)), {str(f) for f in folders})

    def test_gate_failure_keeps_no_memo_and_records_checks(self):
        outcome = self.go('d', runner=self.runner(bad=('builders',)))
        self.assertEqual(outcome['failed'], ['builders'])
        out = self.dir / 'd'
        self.assertFalse((out / 'round1' / 'builders.md').exists())
        self.assertTrue((out / 'round1' / 'displaced.md').exists())
        failure = json.loads((out / 'failures' / 'builders-attempt-1.json').read_text(encoding='utf-8'))
        self.assertFalse(failure['gate']['passed'])
        self.assertTrue((out / 'logs' / 'builders-attempt-1.jsonl').is_file())

    def test_resume_reruns_only_failed_persona_as_new_attempt(self):
        self.go('e', runner=self.runner(bad=('builders',)))
        self.calls.clear()
        outcome = self.go('e', resume=True)
        self.assertEqual(len(self.calls), 1)
        self.assertEqual(outcome['failed'], [])
        out = self.dir / 'e'
        self.assertTrue((out / 'logs' / 'builders-attempt-2.jsonl').is_file())
        self.assertTrue((out / 'failures' / 'builders-attempt-1.json').is_file())  # failed attempt is never deleted

    def test_nonzero_exit_fails_gate(self):
        def broken(command, env, cwd, prompt, timeout):
            return as_log(good_events()), 1, 'boom'
        outcome = self.go('f', runner=broken)
        self.assertEqual(sorted(outcome['failed']), ['builders', 'displaced'])

    def test_working_folder_is_outside_the_output_folder(self):
        self.go('i')
        out = (self.dir / 'i').resolve()
        for call in self.calls:
            self.assertNotIn(out, call['cwd'].resolve().parents)
            self.assertEqual(list(call['cwd'].iterdir()), [])

    def test_interrupted_attempt_with_log_is_not_reused(self):
        self.go('j', prompts_only=True)
        (self.dir / 'j' / 'logs').mkdir()
        (self.dir / 'j' / 'logs' / 'builders-attempt-1.jsonl').write_text('', encoding='utf-8')
        self.go('j', resume=True)
        self.assertTrue((self.dir / 'j' / 'logs' / 'builders-attempt-2.jsonl').is_file())

    def test_timeout_keeps_partial_log(self):
        import sys
        command = [sys.executable, '-c', 'import sys, time; print("{}"); sys.stdout.flush(); time.sleep(30)']
        stdout, code, stderr = cs.subprocess_runner(command, None, self.dir, '', 2)
        self.assertEqual(code, -1)
        self.assertIn('{}', stdout)
        self.assertIn('timed out', stderr)

    def test_cloud_model_in_log_fails_gate(self):
        self.model_in_log = 'claude-sonnet-5-5'
        outcome = self.go('q')
        self.assertEqual(sorted(outcome['failed']), ['builders', 'displaced'])
        failure = json.loads((self.dir / 'q' / 'failures' / 'builders-attempt-1.json').read_text(encoding='utf-8'))
        check = next(c for c in failure['gate']['checks'] if c['name'] == 'only_local_model')
        self.assertIn('claude-sonnet-5-5', check['detail'])

    def test_only_model_check(self):
        model = cs.DEFAULT_LOCAL_MODEL
        self.assertTrue(cs.only_model_check([{'model': model}, {'message': {'model': model}}], model)['ok'])
        self.assertFalse(cs.only_model_check([{'model': model}, {'modelUsage': {'claude-haiku-5-5': {}}}], model)['ok'])
        self.assertFalse(cs.only_model_check([], model)['ok'])

    def test_stop_on_fail_runs_no_later_persona(self):
        outcome = self.go('k', runner=self.runner(bad=('builders',)), stop_on_fail=True)
        self.assertEqual(outcome['failed'], ['builders'])
        self.assertEqual(len(self.calls), 1)

    def test_checkpoint_after_freeze_and_every_persona(self):
        messages = []
        self.go('l', runner=self.runner(bad=('displaced',)), checkpoint=messages.append)
        self.assertEqual(len(messages), 3)
        self.assertIn('prompts', messages[0])
        self.assertIn('builders attempt 1: gate passed', messages[1])
        self.assertIn('displaced attempt 1: gate failed', messages[2])

    def test_pass_two_revises_only_own_memo(self):
        self.go('m', runner=self.runner(bad=('displaced',)))
        (self.dir / 'm' / 'round1' / 'builders.md').write_bytes(b'')  # keep the file, not reused below
        (self.dir / 'm' / 'round1' / 'builders.md').write_text('BUILDERS FIRST PASS TEXT\n', encoding='utf-8')
        self.calls.clear()
        outcome = self.go('m2', pass_number=2, pass1_dir=self.dir / 'm')
        self.assertEqual(outcome['failed'], [])
        self.assertEqual(len(self.calls), 1)  # displaced kept no pass-1 memo, so it is not revised
        prompt = self.calls[0]['prompt']
        self.assertIn('BUILDERS FIRST PASS TEXT', prompt)
        self.assertIn('not a debate', prompt)
        self.assertIn('What changed', prompt)
        out = self.dir / 'm2'
        self.assertTrue((out / 'pass2' / 'builders.md').is_file())
        manifest = json.loads((out / 'manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(manifest['pass'], 2)
        self.assertEqual(list(manifest['pass1']['memo_sha256']), ['builders'])

    def test_pass_two_needs_matching_pass_one(self):
        with self.assertRaisesRegex(ValueError, 'needs --pass1'):
            self.go('n', pass_number=2)
        self.go('o')
        changed = json.loads(self.packet.read_text(encoding='utf-8'))
        changed['evidence_sheet'] = 'E2.'
        self.packet.write_text(json.dumps(changed), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'same packet'):
            self.go('p', pass_number=2, pass1_dir=self.dir / 'o')

    def test_git_checkpoint_commits_and_logs_push_failure(self):
        import subprocess
        repo = self.dir / 'repo'
        repo.mkdir()
        run = lambda *a: subprocess.run(['git', *a], cwd=repo, capture_output=True, text=True, check=True)
        run('init', '-q')
        run('config', 'user.email', 't@example.com')
        run('config', 'user.name', 't')
        out = repo / 'run'
        out.mkdir()
        (out / 'a.md').write_text('x', encoding='utf-8')
        logs = []
        cs.git_checkpoint(out, 'some-branch', log=logs.append)('checkpoint one')
        self.assertIn('checkpoint one', run('log', '--oneline').stdout)
        self.assertIn('push failed', logs[-1])  # no remote: logged, not raised

    def test_timeout_kills_child_processes_too(self):
        import sys, time
        marker = self.dir / 'child-alive.txt'
        child = ('import subprocess, sys, time\n'
                 'subprocess.Popen([sys.executable, "-c", "import time, pathlib\\n'
                 'time.sleep(6)\\npathlib.Path(" + repr(' + repr(str(marker)) + ') + ").write_text(\\"alive\\")"])\n'
                 'print("{}", flush=True)\ntime.sleep(60)\n')
        stdout, code, stderr = cs.subprocess_runner([sys.executable, '-c', child], None, self.dir, '', 2)
        self.assertEqual(code, -1)
        time.sleep(8)
        self.assertFalse(marker.exists(), 'grandchild survived the timeout')

    def test_existing_output_dir_refused(self):
        self.go('g')
        with self.assertRaises(FileExistsError):
            self.go('g')

    def test_resume_refused_when_inputs_change(self):
        self.go('h', prompts_only=True)
        with self.assertRaises(ValueError):
            self.go('h', resume=True, model='another-model')


if __name__ == '__main__':
    unittest.main()
