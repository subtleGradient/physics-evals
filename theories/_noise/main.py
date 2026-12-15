#!/usr/bin/env python3
"""Noise fixture.  Speaks the raw protocol with the standard library only, so it
doubles as the smallest complete example of a theory.  It knows no physics: it
reads the shape, unit and prior of each requested output from the request and
samples the prior."""
import json
import math
import random
import sys

rng = random.SystemRandom()


def sample(prior):
    if prior["kind"] == "loguniform":
        return math.exp(rng.uniform(math.log(prior["lo"]), math.log(prior["hi"])))
    return rng.uniform(prior["lo"], prior["hi"])


for line in sys.stdin:
    request = json.loads(line)
    if request["type"] == "hello":
        print(json.dumps({"type": "ready"}), flush=True)
    elif request["type"] == "predict":
        outputs = {name: [sample(spec["prior"]) for _ in range(spec["n"])]
                   for name, spec in request["outputs"].items()}
        print(json.dumps({"id": request["id"], "outputs": outputs}), flush=True)
    elif request["type"] == "bye":
        break
