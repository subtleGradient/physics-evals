#!/usr/bin/env python3
"""Counts for the closing section of GAPS.md, from the results of the last run of this row.

    ./pe run -t asymmetric-tensor-fork --no-probes --no-board -q     (or the lead's full run)
    python3 theories/asymmetric-tensor-fork/docs/summarise_gaps.py

Reads results/asymmetric-tensor-fork/*.json (verdicts), every eval.yaml (counted or not) and gaps_classes.yaml
(what each eval that is not a firm pass would take).  An eval on the board with no class is listed, so that a
new eval cannot slip through unclassified.
"""
import collections
import glob
import json
import pathlib

import yaml

here = pathlib.Path(__file__).resolve().parent
root = here.parents[2]
classes = yaml.safe_load((here / "gaps_classes.yaml").read_text())
counted = {}
for path in glob.glob(str(root / "evals/*/*/eval.yaml")):
    spec = yaml.safe_load(open(path, encoding="utf-8"))
    counted[spec["id"]] = spec.get("counts", True) is not False
verdict = {}
for path in glob.glob(str(root / "results/asymmetric-tensor-fork/*.json")):
    result = json.load(open(path, encoding="utf-8"))
    score = result["score"]["all"]
    verdict[result["eval"]] = (score["verdict"], bool(score.get("marginal")))

order = ["firm pass now", "B", "C", "author", "port", "D"]
tally = {True: collections.Counter(), False: collections.Counter()}
states = {True: collections.Counter(), False: collections.Counter()}
unclassified, not_run = [], []
for name in sorted(counted):
    if name not in verdict:
        not_run.append(name)
        continue
    word, marginal = verdict[name]
    states[counted[name]][word + (" (marginal)" if marginal and word == "PASS" else "")] += 1
    if word == "PASS" and not marginal:
        tally[counted[name]]["firm pass now"] += 1
        continue
    what = classes["evals"].get(name) or classes["packs"].get(name.split("/")[0])
    if what is None:
        unclassified.append(name)
        continue
    tally[counted[name]][what] += 1

print(f"evals on the board: {len(counted)} ({sum(counted.values())} counted); answered or declined by this row in results/: {len(verdict)}")
print(f"{'':18s}{'counted':>9s}{'not counted':>13s}{'all':>6s}")
for key in order:
    print(f"{key:18s}{tally[True][key]:9d}{tally[False][key]:13d}{tally[True][key] + tally[False][key]:6d}")
print(f"{'sum':18s}{sum(tally[True].values()):9d}{sum(tally[False].values()):13d}{sum(tally[True].values()) + sum(tally[False].values()):6d}")
print("verdicts, counted:    ", dict(sorted(states[True].items())))
print("verdicts, not counted:", dict(sorted(states[False].items())))
if unclassified:
    print("NOT CLASSIFIED (add to gaps_classes.yaml and to GAPS.md):", unclassified)
if not_run:
    print("on the board but not in results/ (skipped by the harness, or the row was not run on them):", not_run)
