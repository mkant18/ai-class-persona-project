"""Integrated repair suite with direct logs and bounded diagnostic snapshots."""
import faulthandler
import json
import os
from pathlib import Path
import sys
import unittest

os.environ['CHAMBER_SKIP_DOCKER'] = '1'
out = Path(__file__).parent
sys.path.insert(0, str(out.resolve().parents[1]))
with (out / 'unittest.log').open('x', encoding='utf-8', buffering=1) as log:
    with (out / 'unittest-stacks.log').open('x', encoding='utf-8') as stacks:
        faulthandler.dump_traceback_later(60, repeat=True, file=stacks)
        try:
            result = unittest.TextTestRunner(stream=log, verbosity=2).run(
                unittest.defaultTestLoader.discover('tests'))
        finally:
            faulthandler.cancel_dump_traceback_later()
summary = dict(tests=result.testsRun, failures=len(result.failures), errors=len(result.errors),
               skipped=len(result.skipped), skip_details=[(test.id(), reason) for test, reason in result.skipped],
               successful=result.wasSuccessful())
(out / 'unittest-summary.json').write_text(json.dumps(summary, indent=2)+'\n', encoding='utf-8')
print(json.dumps(summary))
sys.exit(0 if result.wasSuccessful() else 1)
