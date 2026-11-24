"""No-self and runoff enforcement, including legacy replay; no inference."""
import copy
import itertools
import json
from pathlib import Path
import tempfile
import unittest

from scripts.chamber_forum import Forum, NO_SELF_RUNOFF
from scripts.chamber_runtime import BrokerRuntime


def hearing(call, roster):
    for actor in roster:
        call(actor, 'post', channel=actor, kind='initial', body='Initial position.')
        call(actor + '-clerk', 'post', channel=actor, kind='clerk-note', body='Independent note.')
    call(None, 'advance')
    for actor in roster:
        call(actor, 'post', channel=actor, kind='memorandum', body='Memorandum.')
    call(None, 'advance')
    for actor in reversed(roster):
        call(actor, 'candidate', answer_id='answer-' + actor, body='Conditional answer ' + actor)
        call(actor, 'post', channel='MAIN_Chamber', kind='argument', body='Argument.')
    call(None, 'advance')


class RunoffTests(unittest.TestCase):
    def setup_forum(self, count=9):
        roster = [chr(97 + i) for i in range(count)]
        forum = Forum(roster, {a + '-clerk': a for a in roster}, 'Question', mode='protocol',
                      rounds=1, ballot_policy=NO_SELF_RUNOFF)
        def call(identity, operation, **params):
            key = forum.coordinator if identity is None else forum.credentials[identity]
            return getattr(forum, operation)(key, **params)
        hearing(call, roster)
        return forum, call, roster

    def split(self, call, roster):
        for i, actor in enumerate(roster):
            call(actor, 'vote', answer='answer-' + roster[(i + 1) % len(roster)],
                 rationale='Best eligible alternative.', nomination=roster[0])

    def test_owner_identity_enforced_without_candidate_name_heuristics(self):
        forum, call, _ = self.setup_forum()
        before = copy.deepcopy(forum.events)
        with self.assertRaisesRegex(ValueError, 'Self-vote'):
            call('a', 'vote', answer='answer-a', rationale='Choose myself.', nomination='a')
        self.assertEqual(forum.events, before)
        self.assertEqual(forum.ballots, {})

    def test_frozen_tie_rule_two_ballots_and_no_third_round(self):
        forum, call, roster = self.setup_forum()
        self.split(call, roster)
        first = call(None, 'tally')
        self.assertEqual((forum.phase, first['runoff_candidates']), ('runoff', ['answer-a', 'answer-b']))
        self.assertIsNone(first['answer'])
        call(None, 'advance')
        with self.assertRaises(ValueError):
            call('c', 'vote', answer='answer-c', rationale='Eliminated candidate.', nomination='c')
        call('a', 'vote', answer='answer-b', rationale='Eligible alternative.', nomination='b')
        self.assertFalse(any(e['kind'] == 'ballot' and e['round'] == forum.round
                             for e in call('b', 'read')))
        for actor in roster[1:]:
            call(actor, 'vote', answer='answer-a', rationale='Eligible alternative.', nomination='c')
        result = call(None, 'tally')
        self.assertEqual((result['answer'], result['counts']['answer-a'], result['denominator']), ('answer-a', 8, 9))
        self.assertEqual(first['counts'], {'answer-' + a: 1 for a in roster})
        with self.assertRaises(ValueError):
            call(None, 'advance')

    def test_every_complete_binary_ballot_has_a_full_roster_majority(self):
        base, _, roster = self.setup_forum()
        self.split(lambda a, op, **kw: getattr(base, op)(base.coordinator if a is None else base.credentials[a], **kw), roster)
        base.tally(base.coordinator)
        base.advance(base.coordinator)
        for choices in itertools.product(('answer-a', 'answer-b'), repeat=7):
            forum = copy.deepcopy(base)
            for actor, answer in zip(roster, ('answer-b', 'answer-a') + choices):
                forum.vote(forum.credentials[actor], answer, 'Conditional choice.', 'c')
            result = forum.tally(forum.coordinator)
            self.assertGreater(result['counts'][result['answer']], 4)

    def test_abstentions_and_missing_votes_never_create_majority(self):
        forum, call, roster = self.setup_forum(3)
        self.split(call, roster)
        call(None, 'tally')
        call(None, 'advance')
        call('a', 'vote', answer='answer-b', rationale='Choice.', nomination='b')
        call('b', 'vote', answer='answer-a', rationale='Choice.', nomination='a')
        with self.assertRaises(ValueError):
            call(None, 'tally')
        with self.assertRaises(ValueError):
            call('c', 'vote', answer=None, rationale='Missing evidence.')
        call(None, 'approve_abstention', actor='c', decision='Michael approved missing indispensable evidence.')
        call('c', 'vote', answer=None, rationale='Missing evidence.')
        result = call(None, 'tally')
        self.assertEqual((forum.phase, result['denominator']), ('deadlocked', 3))
        self.assertIsNone(result['answer'])
        with self.assertRaises(ValueError):
            call(None, 'advance')

    def test_durable_runoff_reopens_with_same_policy_and_invalidates_old_session(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'case'
            roster = ['a', 'b', 'c']
            broker = BrokerRuntime(path, roster, {a + '-clerk': a for a in roster}, 'Question',
                                   mode='protocol', rounds=1, ballot_policy=NO_SELF_RUNOFF)
            sequence = itertools.count()
            def call(identity, operation, **params):
                request = 'request-' + str(next(sequence))
                if identity is None:
                    return broker.coordinator_call(broker.coordinator_key, request, operation, **params)
                token = broker.issue_session(broker.coordinator_key, identity)
                return broker.call(token, request, operation, **params)
            try:
                hearing(call, roster)
                old_session = broker.issue_session(broker.coordinator_key, 'a')
                broker.preflight_operation(broker.coordinator_key, 'a', 'vote', {})
                self.split(call, roster)
                first = call(None, 'tally')
            finally:
                broker.close()
            broker = BrokerRuntime(path, mode='protocol')
            try:
                self.assertEqual(broker.forum.result, first)
                self.assertEqual(broker.forum.ballot_policy, NO_SELF_RUNOFF)
                call(None, 'advance')
                with self.assertRaises(PermissionError):
                    broker.call(old_session, 'stale', 'vote', answer='answer-b', rationale='Stale.', nomination='b')
                for actor in roster:
                    call(actor, 'vote', answer='answer-b' if actor == 'a' else 'answer-a',
                         rationale='Runoff choice.', nomination='b')
                result = call(None, 'tally')
            finally:
                broker.close()
            reopened = BrokerRuntime(path, mode='protocol')
            try:
                self.assertEqual(reopened.forum.result, result)
                self.assertEqual(len([e for e in reopened.forum.events if e['kind'] == 'ballot']), 6)
            finally:
                reopened.close()
            with self.assertRaisesRegex(ValueError, 'cannot be changed'):
                BrokerRuntime(path, mode='protocol', ballot_policy='single-v1')


if __name__ == '__main__':
    unittest.main()
