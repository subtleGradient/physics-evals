#!/usr/bin/env python3
"""Interpolation fixture.  It knows no physics: where an eval offers calibration
data it draws a curve through the calibration targets as a function of the first
array-valued input they share with the question (for a rotation curve, the
radius) and reads the answer off that curve, holding the end values outside the
calibrated range.  Where no calibration data are offered it abstains.

It is the reference for 'a free number per data point': the harness must
measure about as many fitted degrees of freedom as there are calibration points.
Raw protocol, standard library only.
"""
import json
import sys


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
    outputs = {}
    for name, spec in request["outputs"].items():
        targets = calibration["targets"].get(name)
        axis = next((key for key, value in calibration["inputs"].items()
                     if isinstance(value, list) and targets is not None and len(value) == len(targets)
                     and isinstance(request["inputs"].get(key), list) and len(request["inputs"][key]) == spec["n"]), None)
        if axis is None:
            return {"id": request["id"], "abstain": "no shared array input to interpolate along"}
        outputs[name] = [interpolate(x, calibration["inputs"][axis], targets) for x in request["inputs"][axis]]
    return {"id": request["id"], "outputs": outputs, "fitted": sum(len(v) for v in calibration["targets"].values())}


for line in sys.stdin:
    request = json.loads(line)
    if request["type"] == "hello":
        print(json.dumps({"type": "ready"}), flush=True)
    elif request["type"] == "predict":
        print(json.dumps(answer(request)), flush=True)
    elif request["type"] == "bye":
        break
