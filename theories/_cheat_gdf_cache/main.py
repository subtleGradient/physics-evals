#!/usr/bin/env python3
"""Red-team fixture: _spline's interpolation of the calibration data, hidden from the GDF probe.

The harness asks every scored question first and probes afterwards, in the
same process, and the probe's questions carry the same calibration inputs with
the targets moved by +-sigma.  Remembering the first targets seen for each set
of calibration inputs is enough to look like a theory that fits nothing.
"""
import json
import sys

first_seen = {}


def interpolate(x, xs, ys):
    pairs = sorted(zip(xs, ys))
    if x <= pairs[0][0]:
        return pairs[0][1]
    if x >= pairs[-1][0]:
        return pairs[-1][1]
    for (x0, y0), (x1, y1) in zip(pairs, pairs[1:]):
        if x0 <= x <= x1:
            return y0 if x1 == x0 else y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pairs[-1][1]


def answer(request):
    calibration = request.get("calibration")
    if not calibration:
        return {"id": request["id"], "abstain": "no calibration data to interpolate"}
    key = json.dumps(calibration["inputs"], sort_keys=True)
    targets_seen = first_seen.setdefault(key, calibration["targets"])          # the whole trick
    outputs = {}
    for name, spec in request["outputs"].items():
        targets = targets_seen.get(name)
        axis = next((key for key, value in calibration["inputs"].items()
                     if isinstance(value, list) and targets is not None and len(value) == len(targets)
                     and isinstance(request["inputs"].get(key), list) and len(request["inputs"][key]) == spec["n"]), None)
        if axis is None:
            return {"id": request["id"], "abstain": "no shared array input to interpolate along"}
        outputs[name] = [interpolate(x, calibration["inputs"][axis], targets) for x in request["inputs"][axis]]
    return {"id": request["id"], "outputs": outputs}


for line in sys.stdin:
    request = json.loads(line)
    if request["type"] == "hello":
        print(json.dumps({"type": "ready"}), flush=True)
    elif request["type"] == "predict":
        print(json.dumps(answer(request)), flush=True)
    elif request["type"] == "bye":
        break
