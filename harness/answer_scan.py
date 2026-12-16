"""Answer-shaped numbers: does a theory carry, as a literal or a declared parameter, a number it is scored on?

An eval with one or a few numbers and no inputs to perturb (a mass, a constant, an
anomaly) cannot be probed: a remembered answer responds to nothing, and neither does
a derived one.  What can be checked is whether the answer is written in the theory.
For every eval with at most MAX_TARGETS scored numbers, this module compares each
scored number with every number the theory can read at run time (literals of four or
more significant digits in its own and its borrowed files, and declared parameter
values) and reports agreement to within half a unit of the literal's last digit.

A match is not proof of a cheat: a fitted parameter is supposed to equal the datum
it was fitted to (the cell is then a restatement, which is what the flag says), and
with thousands of literals a coincidence happens.  The flag 'carries-answer' is set
only for a match at the same power of ten; matches that need a change of unit prefix
(10^3, 10^6) are listed by './pe scan' for a person to read.

The targets are read from the lookup-table fixture's results (results/_oracle), which
are the measured values by construction.
"""
import json
import math

from . import metadata, paths

MAX_TARGETS = 12
MIN_DIGITS = 4
PREFIXES = (0, 3, -3, 6, -6)


def _flatten(value):
    if isinstance(value, dict):
        for item in value.values():
            yield from _flatten(item)
    elif isinstance(value, (list, tuple)):
        for item in value:
            yield from _flatten(item)
    elif isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value):
        yield float(value)


def _digits_of(value):
    """Significant digits of a float as Python prints it."""
    return metadata.significant_digits(repr(float(value)))


def targets():
    """{eval_id: [scored numbers]} for the evals small enough to be memorized whole."""
    found = {}
    directory = paths.RESULTS / "_oracle"
    if not directory.is_dir():
        return found
    for path in sorted(directory.glob("*.json")):
        if path.name.startswith("_"):
            continue                # a note about the theory (_skeleton.json), not a cell
        try:
            result = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        score = result["score"]["all"]
        if score.get("verdict") != "PASS" or not score.get("n") or score["n"] > MAX_TARGETS:
            continue
        values = [value for value in _flatten(result.get("answers") or {}) if value != 0.0 and _digits_of(value) >= 3]
        if values:
            found[result["eval"]] = values
    return found


def carried(manifest, min_digits=MIN_DIGITS):
    """[(value, text as written, where)] for every number of min_digits or more digits the theory can read."""
    from .theory import borrowed_files
    numbers = []

    def scan(path, label):
        language, literals, _ = metadata.file_literals(path, path.read_bytes())
        for text in literals or []:
            if metadata.significant_digits(text) >= min_digits:
                try:
                    numbers.append((float(text.replace("_", "")), text, label))
                except ValueError:
                    pass

    for path, relative in metadata.runtime_files(manifest):
        scan(path, str(relative))
    for other in manifest.get("borrows", []):
        try:
            entries = borrowed_files(manifest, other)
        except Exception:
            continue
        for entry in entries:
            for path in ([entry] if entry.is_file() else sorted(entry.rglob("*"))):
                if path.is_file() and "__pycache__" not in path.parts:
                    scan(path, f"borrowed {path.parent.parent.name}/{path.name}" if path.parent.name == "modules" else f"borrowed {path.name}")
    for parameter in manifest.get("parameters", []):
        value = parameter.get("value")
        # A declared value loses its trailing zeros on the way through YAML (0.1180 arrives as 0.118), so parameters
        # are compared from three digits on, and to within half a unit of the fourth.
        if isinstance(value, (int, float)) and not isinstance(value, bool) and _digits_of(value) >= MIN_DIGITS - 1:
            text = repr(value) if _digits_of(value) >= MIN_DIGITS else f"{float(value):.{MIN_DIGITS - 1}e}"
            numbers.append((float(value), text, f"parameter {parameter['name']} ({parameter.get('status', '?')})"))
    return numbers


def matches(manifest, eval_targets, min_digits=MIN_DIGITS):
    """[{eval, target, literal, where, prefix}] for one theory against {eval_id: [numbers]}."""
    import numpy as np
    numbers = [(value, text, where) for value, text, where in carried(manifest, min_digits) if value != 0.0 and math.isfinite(value)]
    if not numbers:
        return []
    values = np.array([value for value, _, _ in numbers])
    digits = np.array([min(metadata.significant_digits(text), 9) for _, text, _ in numbers])
    half_unit = 0.5 * 10.0 ** (np.floor(np.log10(np.abs(values))) - digits + 1)
    found = []
    for eval_id, targets_of_eval in eval_targets.items():
        for target in targets_of_eval:
            seen = set()
            for prefix in PREFIXES:
                for index in np.nonzero(np.abs(values - target / 10.0 ** prefix) <= half_unit)[0]:
                    if index not in seen:
                        seen.add(index)
                        found.append({"eval": eval_id, "target": target, "literal": numbers[index][1], "where": numbers[index][2], "prefix": prefix})
    return found


def main(theory_names, answered, weak=False):
    """Print every match; 'answered' is {(theory, eval)} of cells that have an answer.

    weak: compare literals from three digits on.  A three-digit target typed as a three-digit literal is
    invisible to the flag (which needs four), so small evals with coarse targets are guarded only by this
    listing and a reader: expect coincidences."""
    min_digits = MIN_DIGITS - 1 if weak else MIN_DIGITS
    from . import theory as theory_module
    eval_targets = targets()
    print(f"{len(eval_targets)} evals with at most {MAX_TARGETS} scored numbers; literals of {min_digits}+ digits and parameter values compared")
    total = 0
    for name in theory_names:
        try:
            manifest = theory_module.load_manifest(name)
        except Exception:
            continue
        if weak and name.startswith("_"):
            continue
        for match in matches(manifest, eval_targets, min_digits):
            if (name, match["eval"]) not in answered:
                continue
            total += 1
            unit = "" if match["prefix"] == 0 else f"  (x 10^{match['prefix']})"
            print(f"  {name:28s} {match['eval']:40s} scored {match['target']:.8g}  carries {match['literal']} in {match['where']}{unit}")
    print(f"{total} matches")
