"""Fresh separately retained attempt after bounded native transport repair."""
from pathlib import Path
import importlib.util
import sys

sys.dont_write_bytecode = True
root = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('nine_rehearsal', root / 'run.py')
driver = importlib.util.module_from_spec(spec)
spec.loader.exec_module(driver)
driver.ROOT = root / 'attempt-002'
driver.ROOT.mkdir(exist_ok=False)
driver.main()
