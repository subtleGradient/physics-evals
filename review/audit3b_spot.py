#!/usr/bin/env python3
"""audit-rows-b: './pe run' with results written to a scratch directory, so that a reviewer's spot run
(without probes) never replaces a cell of the board.   python3 review/audit3b_spot.py -t ROW -e EVAL [...]
Results: /tmp/audit3b-results/<row>/<eval>.json ; answers are printed by review/audit3b_cells.py."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True
from harness import paths
paths.RESULTS = Path("/tmp/audit3b-results")
paths.RESULTS.mkdir(exist_ok=True)
from harness.cli import main
sys.exit(main(["run", "--no-probes", "--no-board", "-j", "1"] + sys.argv[1:]))
