"""The noise theory: right shape, random content.

It reads the capability catalogue (the one file outside its directory it is
allowed to read) and, for each output, draws from the declared noise range.
Draws are seeded by the request, so it is deterministic; it is not unit
covariant, and the probes say so.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import yaml

from pe.sdk import Theory

T = Theory()
SPEC = Path(__file__).resolve().parent.parent.parent / "spec"


def _catalogue():
    out = {}
    for file in [SPEC / "capabilities.yaml"] + sorted((SPEC / "capabilities.d").glob("*.yaml")):
        if file.is_file():
            out.update(yaml.safe_load(file.read_text(encoding="utf-8")) or {})
    return out


def _make(name, body):
    outputs = body.get("outputs") or {}

    def answer(ctx, **inputs):
        digest = hashlib.sha256(json.dumps([name, ctx.seed, {k: np.asarray(v).tolist() for k, v in sorted(inputs.items())}]).encode()).digest()
        rng = np.random.default_rng(int.from_bytes(digest[:8], "little"))
        result = {}
        for out_name, quantity in outputs.items():
            noise = (quantity or {}).get("noise") or {"lo": -1.0, "hi": 1.0}
            like = (quantity or {}).get("shape_like")
            shape = np.shape(inputs[like]) if like else ()
            lo, hi = float(noise["lo"]), float(noise["hi"])
            if noise.get("log"):
                value = np.exp(rng.uniform(np.log(lo), np.log(hi), shape))
            else:
                value = rng.uniform(lo, hi, shape)
            if noise.get("signed"):
                value = value * rng.choice([-1.0, 1.0], shape)
            result[out_name] = value
        return result

    return answer


for _name, _body in _catalogue().items():
    T.capability(_name)(_make(_name, _body or {}))

if __name__ == "__main__":
    T.serve()
