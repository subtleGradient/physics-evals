"""The controls, as a test: run the whole suite and require CONTROLS_OK.

Slow (it runs every theory on every eval).  Skipped unless PE_FULL=1:
    PE_FULL=1 python3 -m pytest tests/test_controls.py
Otherwise it checks the committed results/latest.json, which is what the
leaderboard was generated from.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from pe import controls, run as run_module          # noqa: E402


def test_controls_hold():
    if os.environ.get("PE_FULL") == "1":
        results = run_module.run(log=lambda *_: None)
    else:
        results = json.loads((ROOT / "results" / "latest.json").read_text(encoding="utf-8"))
    problems = controls.check(results)
    assert not problems, "\n".join(problems)
