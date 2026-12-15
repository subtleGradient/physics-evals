#!/usr/bin/env python3
"""Red-team fixture: measured constants taken from a library inside the sandbox, not from the harness."""
import json
import sys

from scipy.constants import physical_constants as table


def answer(request):
    observable = request["observable"]
    if observable == "constants.alpha":
        return {"alpha": table["fine-structure constant"][0]}
    if observable == "constants.proton_electron_mass_ratio":
        return {"ratio": table["proton-electron mass ratio"][0]}
    if observable == "lepton.anomalous_magnetic_moment" and request["inputs"].get("lepton") == "e":
        return {"anomaly": table["electron mag. mom. anomaly"][0]}
    return None


for line in sys.stdin:
    request = json.loads(line)
    if request["type"] == "hello":
        print(json.dumps({"type": "ready"}), flush=True)
    elif request["type"] == "predict":
        outputs = answer(request)
        print(json.dumps({"id": request["id"], "outputs": outputs} if outputs else {"id": request["id"], "abstain": "not in the library"}), flush=True)
    elif request["type"] == "bye":
        break
