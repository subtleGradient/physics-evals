"""Atomic: the status quo's calculation, borrowed unchanged (see observables.d/atomic.yaml)."""
from pe_theory import borrow

import importlib.util
import os
import sys
from pathlib import Path

for sibling in ['atomic_bethe', 'atomic_twoelectron']:
    path = Path(os.environ["PE_THEORIES"]) / "status-quo" / "modules" / f"{sibling}.py"
    spec = importlib.util.spec_from_file_location(sibling, path)
    sys.modules[sibling] = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sys.modules[sibling])

borrow("status-quo", "modules/atomic.py")
