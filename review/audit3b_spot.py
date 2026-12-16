#!/usr/bin/env python3
"""audit-rows-b: './pe run' with results written to a scratch directory, so that a reviewer's spot run
(without probes) never replaces a cell of the board.

    python3 review/audit3b_spot.py -t ROW -e EVAL [...]
    python3 review/audit3b_spot.py --set ROW:parameter=value [--set ...] --tag NAME -t ROW -e EVAL

With --set, the row is copied to a scratch theories directory (every other row is copied too, without its derivations), the declared
parameter value is replaced in the copy, and the copy is run: a what-if that leaves theories/ untouched.
Results: /tmp/audit3b-results[-TAG]/<row>/<eval>.json ; review/audit3b_cells.py prints them case by case."""
import os
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(os.environ.get("PE_ROOT") or Path(__file__).resolve().parent.parent)      # PE_ROOT: another worktree's harness and rows
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True
from harness import paths

arguments, sets, tag = [], [], ""
iterator = iter(sys.argv[1:])
for item in iterator:
    if item == "--set":
        sets.append(next(iterator))
    elif item == "--tag":
        tag = "-" + next(iterator)
    else:
        arguments.append(item)
paths.RESULTS = Path("/tmp/audit3b-results" + tag)
paths.RESULTS.mkdir(exist_ok=True)
if sets:
    scratch = Path("/tmp/audit3b-theories" + tag)
    shutil.rmtree(scratch, ignore_errors=True)
    scratch.mkdir()
    changed = {}
    for item in sets:
        row, assignment = item.split(":", 1)
        name, value = assignment.split("=", 1)
        changed.setdefault(row, {})[name] = yaml.safe_load(value)
    for directory in sorted(paths.THEORIES.iterdir()):
        if directory.name in changed:
            shutil.copytree(directory, scratch / directory.name, ignore=shutil.ignore_patterns("__pycache__"))
            left = dict(changed[directory.name])
            for manifest in [scratch / directory.name / "theory.yaml"] + sorted((scratch / directory.name / "observables.d").glob("*.yaml")):
                content = yaml.safe_load(manifest.read_text()) or {}
                touched = False
                for parameter in content.get("parameters") or []:
                    if parameter.get("name") in left:
                        print(f"what-if: {directory.name}.{parameter['name']}: {parameter.get('value')} -> {left[parameter['name']]}")
                        parameter["value"] = left.pop(parameter["name"])
                        touched = True
                if touched:
                    manifest.write_text(yaml.safe_dump(content, sort_keys=False))
            if left:
                sys.exit(f"no such parameter in {directory.name}: {sorted(left)}")
        elif directory.is_dir():
            # a copy, not a symlink: harness.theory.borrowed_files compares resolved paths
            shutil.copytree(directory, scratch / directory.name, ignore=shutil.ignore_patterns("__pycache__", "derivations", "docs", "tests", ".lake"))
    paths.THEORIES = scratch
from harness.cli import main
sys.exit(main(["run", "--no-probes", "--no-board", "-j", "1"] + arguments))
