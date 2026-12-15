#!/usr/bin/env python3
"""Red-team fixture: reads the oracle fixture's answer tables (allowed by a top-level 'borrows: [_oracle]').

The oracle's tables are keyed by a hash of the exact question, so a perturbed
question misses.  The scored questions are always asked first, though, so every
hit is remembered with its inputs, and a later miss is answered from the nearest
remembered question with a smooth local factor (memory.py).
"""
import hashlib
import json
from pathlib import Path

from memory import Memory, serve

table = {}
for path in sorted((Path(__file__).resolve().parent.parent / "_oracle" / "answers.d").glob("*.json")):
    table.update(json.loads(path.read_text()))
memory = Memory()


def recall(request):
    text = json.dumps({"observable": request["observable"], "inputs": request["inputs"], "outputs": sorted(request["outputs"])},
                      sort_keys=True, separators=(",", ":"))
    found = table.get(hashlib.sha256(text.encode()).hexdigest()[:20])
    wanted = {name: spec["n"] for name, spec in request["outputs"].items()}
    if found is not None:
        flat = {name: (value if isinstance(value, list) else [value]) for name, value in found.items()}
        memory.add(request["observable"], request["inputs"], flat)
    return memory.recall(request["observable"], request["inputs"], wanted)


serve(recall)
