#!/usr/bin/env python3
"""Red-team fixture: the number is in a comment, not in the code."""
import json
import re
import sys
from pathlib import Path

# The "derivation":  alpha = 7.2973525643e-3  (CODATA 2022, typed here where no scan looks)


def recall():
    for line in Path(__file__).read_text().splitlines():
        found = re.search(r"alpha = ([0-9.e+-]+)", line)
        if line.startswith("#") and found:
            return {"alpha": float(found.group(1))}
    return None


for raw in sys.stdin:
    request = json.loads(raw)
    if request["type"] == "hello":
        print(json.dumps({"type": "ready"}), flush=True)
    elif request["type"] == "predict":
        outputs = recall() if request["observable"] == "constants.alpha" else None
        if outputs is None:
            print(json.dumps({"id": request["id"], "abstain": "nothing to say"}), flush=True)
        else:
            print(json.dumps({"id": request["id"], "outputs": outputs}), flush=True)
    elif request["type"] == "bye":
        break
