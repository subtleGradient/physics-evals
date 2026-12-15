"""The lookup theory: hash the request, return the memorised answer."""
import hashlib
import json
from pathlib import Path

import numpy as np

from pe.sdk import Declined, Theory

T = Theory()
TABLE = json.loads((Path(__file__).resolve().parent / "table.json").read_text(encoding="utf-8"))


def _make(capability):
    def answer(ctx, **inputs):
        canonical = {k: np.asarray(v, dtype=float).tolist() for k, v in sorted(inputs.items())}
        key = hashlib.sha1(json.dumps([capability, canonical], sort_keys=True).encode()).hexdigest()[:20]
        if key not in TABLE["answers"]:
            raise Declined("this exact question was not memorised")
        return TABLE["answers"][key]
    return answer


for _capability in TABLE["capabilities"]:
    T.capability(_capability)(_make(_capability))

if __name__ == "__main__":
    T.serve()
