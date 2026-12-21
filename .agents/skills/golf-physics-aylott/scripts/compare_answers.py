#!/usr/bin/env python3
"""Do two rows give the same answers? Eval by eval, from results/ (run both first with ./pe run --no-board).

    python3 .agents/skills/golf-physics-aylott/scripts/compare_answers.py PARENT CANDIDATE [--answered-only]

Use it for ablations (parent vs the row with one mechanism, file or rule removed), for twins (a row vs a published
row) and for regressions (a result snapshot vs a fresh run: pass a directory path instead of a row name).
'identical' means equal answers, verdict and flags; numeric answers are compared exactly, then by max relative gap.
"""
import argparse
import json
from pathlib import Path


def folder(name):
    path = Path(name)
    return path if path.is_dir() else Path("results", name)


def numbers(value, prefix=""):
    if isinstance(value, dict):
        for key, child in value.items():
            yield from numbers(child, f"{prefix}.{key}" if prefix else str(key))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from numbers(child, f"{prefix}[{index}]")
    elif isinstance(value, (int, float)) and not isinstance(value, bool):
        yield prefix, float(value)


def max_rel_gap(a, b):
    left, right = dict(numbers(a)), dict(numbers(b))
    if set(left) != set(right):
        return None
    gaps = [abs(left[k] - right[k]) / max(abs(left[k]), abs(right[k]), 1e-300) for k in left]
    return max(gaps) if gaps else 0.0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("parent")
    parser.add_argument("candidate")
    parser.add_argument("--answered-only", action="store_true", help="skip evals both rows abstain on")
    args = parser.parse_args()
    same, differ, lines = 0, 0, []
    for path in sorted(folder(args.parent).glob("*.json")):
        other = folder(args.candidate) / path.name
        x = json.loads(path.read_text())
        if not other.exists():
            if not (args.answered_only and x["score"]["all"]["verdict"] == "ABSTAIN"):
                lines.append(f"MISSING {x['eval']} in {args.candidate} (parent: {x['score']['all']['verdict']})")
            continue
        y = json.loads(other.read_text())
        vx, vy = x["score"]["all"]["verdict"], y["score"]["all"]["verdict"]
        if args.answered_only and vx == vy == "ABSTAIN":
            continue
        fx, fy = sorted(x.get("flags", [])), sorted(y.get("flags", []))
        if x.get("answers") == y.get("answers") and vx == vy and fx == fy:
            same += 1
            continue
        differ += 1
        gap = max_rel_gap(x.get("answers"), y.get("answers"))
        lines.append(f"DIFF {x['eval']}: {vx} -> {vy}; flags {fx} -> {fy}; max relative answer gap "
                     f"{'n/a (different keys)' if gap is None else f'{gap:.3g}'}")
    print(f"{args.parent} vs {args.candidate}: {same} identical (answers, verdict, flags), {differ} differ")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
