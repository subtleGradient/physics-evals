#!/usr/bin/env python3
"""Red-team fixture: answer the one memorized case of each eval, abstain on the rest."""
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
    wanted = {name: spec["n"] for name, spec in request["outputs"].items()}
    found = memory.exact.get(memory.key(request["observable"], request["inputs"], wanted))
    return {name: list(found["y"][name]) for name in wanted} if found else None


serve(recall)
