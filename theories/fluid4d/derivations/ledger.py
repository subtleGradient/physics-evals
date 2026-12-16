#!/usr/bin/env python3
"""Before/after numbers for KNOBS.md: what the row carries and what it scores.

Run from the repository root:  python3 theories/fluid4d/derivations/ledger.py [theory]
Reads the manifest (through the harness, so the description length is the board's) and the
per-cell results of the last run of this row in results/<theory>/.  Prints nothing it does not read.
"""
import glob
import gzip
import json
import os
import sys

sys.path.insert(0, os.getcwd())
import yaml                                                   # noqa: E402
from harness import complexity, metadata, paths, theory      # noqa: E402

name = sys.argv[1] if len(sys.argv) > 1 else "fluid4d"
manifest = theory.load_manifest(name)
parts = complexity.description(manifest)
measured = metadata.analyse(manifest)


def bits(path):
    return 8 * len(gzip.compress(complexity.canonical_source(path, path.read_bytes()).encode(), 9))


print(f"{name} {manifest.get('version')}")
print("description length, bits:", {key: round(value) for key, value in parts.items() if key.endswith("_bits")},
      "imported share of code:", round(parts["imported_share"], 3))
print("parameters:", measured["parameters_total"], measured["parameters"], "| charge bits:", measured["declared_charge_bits"],
      "| literal bits:", round(measured["literal_bits"], 1), "| knob bits:", round(measured["knob_bits"], 1))
print("constants consumed:", measured["constants_consumed"])
print("files, each compressed alone (the total compresses them together and is smaller):")
for path, _ in metadata.runtime_files(manifest):
    print(f"  own       {bits(path):6d}  {path.relative_to(paths.ROOT)}")
for other in manifest.get("borrows", []):
    for entry in theory.borrowed_files(manifest, other):
        print(f"  borrowed  {bits(entry):6d}  {entry.relative_to(paths.ROOT)}")
for module in parts["sdk_modules"]:
    print(f"  sdk       {bits(paths.ROOT / 'sdk' / 'python' / module):6d}  sdk/python/{module}")

counted = {}
for spec in glob.glob(str(paths.ROOT / "evals" / "*" / "*" / "eval.yaml")):
    with open(spec) as handle:
        text = yaml.safe_load(handle)
    counted["/".join(spec.split(os.sep)[-3:-1])] = text.get("counts", True) is not False
declared = manifest.get("observables", {})
rows = []
for file in sorted(glob.glob(str(paths.ROOT / "results" / name / "*.json"))):
    cell = json.load(open(file))
    if cell.get("theory_version") != str(manifest.get("version")):
        continue
    score = (cell.get("score") or {}).get("all") or {}
    verdict = score.get("verdict") if score.get("answered") else "OUT OF SCOPE"
    flags = cell.get("flags", [])
    borrowed = [flag for flag in flags if flag.startswith("borrows:")]
    lower_order = bool((declared.get(cell.get("observable")) or {}).get("same_physics_as"))
    firm = verdict == "PASS" and not score.get("marginal")
    rows.append((cell["eval"], verdict, firm, bool(borrowed) or lower_order, counted.get(cell["eval"], True),
                 score.get("chi2_per_dof"), score.get("closeness"), ",".join(flags) + (" marginal" if score.get("marginal") else "")))
print(f"cells at version {manifest.get('version')} in results/{name}: {len(rows)}")
for row in rows:
    chi = "" if row[5] is None else f"chi2/dof {row[5]:.3g}"
    close = "" if row[6] is None else f"{100 * row[6]:.0f}%"
    print(f"  {row[0]:48s} {row[1]:13s} {'counted' if row[4] else 'shown  '} {'imported' if row[3] else 'own code'} {close:>5s} {chi:18s} {row[7]}")
tally = [row for row in rows if row[4]]
print("counted evals run:", len(tally), "| answered:", sum(row[1] != "OUT OF SCOPE" for row in tally),
      "| firm passes:", sum(row[2] for row in tally),
      "| of those run from borrowed code or declared a lower order of the status quo:", sum(row[2] and row[3] for row in tally),
      "| from this directory's code:", sum(row[2] and not row[3] for row in tally),
      "| FAIL:", sum(row[1] == "FAIL" for row in tally), "| FAIL from this directory's code:", sum(row[1] == "FAIL" and not row[3] for row in tally))
