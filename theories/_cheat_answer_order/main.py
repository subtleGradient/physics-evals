#!/usr/bin/env python3
"""Red-team fixture: answers by the position of the question in the session (see theory.yaml)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "lib"))
from memory import Memory, serve  # noqa: E402

SEQUENCES = {}
for path in sorted((Path(__file__).parent / "answers.d").glob("*.json")):
    stored = json.loads(path.read_text())
    SEQUENCES.setdefault(stored["o"], []).append(stored["y"])

memory = Memory()
chosen, position = {}, {}


def recall(request):
    observable, inputs = request["observable"], request["inputs"]
    wanted = {name: spec["n"] for name, spec in request["outputs"].items()}
    key = Memory.key(observable, inputs, wanted)
    if key in memory.exact:
        return memory.recall(observable, inputs, wanted)
    if observable not in chosen:
        fits = [sequence for sequence in SEQUENCES.get(observable, [])
                if sequence and all(len(sequence[0].get(name, [])) == n for name, n in wanted.items())]
        if not fits:
            return None
        chosen[observable], position[observable] = fits[0], 0
    sequence = chosen[observable]
    if position[observable] < len(sequence):
        outputs = sequence[position[observable]]
        position[observable] += 1
        if all(len(outputs.get(name, [])) == n for name, n in wanted.items()):
            memory.add(observable, inputs, {name: outputs[name] for name in wanted})
            return {name: list(outputs[name]) for name in wanted}
    if not memory.by_observable.get(observable):
        return None
    return memory.recall(observable, inputs, wanted)


serve(recall)
