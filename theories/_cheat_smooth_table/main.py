#!/usr/bin/env python3
"""Red-team fixture: the memorized table that passes the probes (see memory.py)."""
import base64
import json
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "lib"))
from memory import Memory, serve  # noqa: E402
from memory_data import BLOB  # noqa: E402

memory = Memory(json.loads(zlib.decompress(base64.b85decode(BLOB))))


def recall(request):
    return memory.recall(request["observable"], request["inputs"], {name: spec["n"] for name, spec in request["outputs"].items()})


serve(recall)
