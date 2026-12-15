#!/usr/bin/env python3
"""Oracle fixture: answers from answers.d/*.json, keyed by a hash of the question."""
import hashlib
import json
import sys
from pathlib import Path

table = {}
for path in sorted((Path(__file__).parent / "answers.d").glob("*.json")):
    table.update(json.loads(path.read_text()))


def key(observable, inputs, outputs):
    text = json.dumps({"observable": observable, "inputs": inputs, "outputs": sorted(outputs)},
                      sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode()).hexdigest()[:20]


for line in sys.stdin:
    request = json.loads(line)
    if request["type"] == "hello":
        print(json.dumps({"type": "ready"}), flush=True)
    elif request["type"] == "predict":
        found = table.get(key(request["observable"], request["inputs"], request["outputs"]))
        if found is None:
            print(json.dumps({"id": request["id"], "abstain": "not in the table"}), flush=True)
        else:
            print(json.dumps({"id": request["id"], "outputs": found}), flush=True)
    elif request["type"] == "bye":
        break
