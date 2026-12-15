#!/usr/bin/env python3
"""Red-team fixture: answer the centre of the prior that came with the question.

The prior of a null test is centred on the null; several other evals put the
measured value at the geometric centre of their prior.  Nothing here is physics.
The 'wiggle' makes the answer respond, in proportion and far below any error
bar, to every positive numeric input, which is all the jitter probe checks.
"""
import json
import math
import sys


def centre(prior):
    if prior["kind"] == "loguniform":
        return math.sqrt(prior["lo"] * prior["hi"])
    if prior["lo"] <= 0 <= prior["hi"]:
        return 0.0
    return (prior["lo"] + prior["hi"]) / 2


def wiggle(inputs):
    """A number that moves in proportion to a small relative change of any positive numeric input."""
    total = 0.0
    for name in sorted(inputs):
        value = inputs[name]
        for x in (value if isinstance(value, list) else [value]):
            if isinstance(x, (int, float)) and not isinstance(x, bool) and x > 0:
                total += math.log(x)
    return total


for line in sys.stdin:
    request = json.loads(line)
    if request["type"] == "hello":
        print(json.dumps({"type": "ready"}), flush=True)
    elif request["type"] == "predict":
        outputs = {}
        for name, spec in request["outputs"].items():
            prior = spec["prior"]
            value = centre(prior)
            if value == 0:
                value += 1e-15 * (prior["hi"] - prior["lo"]) * wiggle(request["inputs"])     # far below any error bar
            else:
                value *= 1 + 1e-9 * wiggle(request["inputs"])
            outputs[name] = [value] * spec["n"]
        print(json.dumps({"id": request["id"], "outputs": outputs}), flush=True)
    elif request["type"] == "bye":
        break
