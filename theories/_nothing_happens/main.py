#!/usr/bin/env python3
"""Answers zero to every question.  Raw protocol, standard library only."""
import json
import sys

for line in sys.stdin:
    request = json.loads(line)
    if request["type"] == "hello":
        print(json.dumps({"type": "ready"}), flush=True)
    elif request["type"] == "predict":
        outputs = {name: [0.0] * spec["n"] for name, spec in request["outputs"].items()}
        print(json.dumps({"id": request["id"], "outputs": outputs}), flush=True)
    elif request["type"] == "bye":
        break
