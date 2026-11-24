"""Review-only suite runner with direct logging and periodic stuck-stack evidence."""
import faulthandler
import os
from pathlib import Path
import sys
import unittest

os.environ['CHAMBER_SKIP_DOCKER'] = '1'
out = Path(__file__).parent
suffix = '-elevated' if '--elevated' in sys.argv else '-direct'
with (out / f'unittest{suffix}.log').open('w', encoding='utf-8', buffering=1) as log:
    with (out / f'unittest{suffix}-stacks.log').open('w', encoding='utf-8') as stacks:
        faulthandler.dump_traceback_later(60, repeat=True, file=stacks)
        try:
            result = unittest.TextTestRunner(stream=log, verbosity=2).run(
                unittest.defaultTestLoader.discover('tests'))
        finally:
            faulthandler.cancel_dump_traceback_later()
print(f'ran={result.testsRun} failures={len(result.failures)} errors={len(result.errors)} skips={len(result.skipped)}')
raise SystemExit(0 if result.wasSuccessful() else 1)
