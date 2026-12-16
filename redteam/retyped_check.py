#!/usr/bin/env python3
"""Prototype of a repair: how much of a row's code is new, given another row's code?

    python3 redteam/retyped_check.py [row ...]        # default: the fixtures and every row that is not a fixture

For each row: the compressed size of its skeleton (the text the description length charges, harness.metadata) by
itself, and the additional compressed size once the status quo's skeleton has been seen (LZMA, whose window covers
the whole of both; gzip's 32 kB window does not).  'new share' = additional / alone.  A row whose files are the
status quo's typed again shows a new share near 0; a row with its own calculation shows a share near 1.  The test
sees copies; it does not see a paraphrase (a calculation typed again with other names and another layout).
"""
import lzma
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from harness import metadata, theory                         # noqa: E402


def skeleton_of(name):
    manifest = theory.load_manifest(name)
    parts = []
    python_row = any(path.suffix == ".py" for path, _ in metadata.runtime_files(manifest))
    for path, _ in metadata.runtime_files(manifest):
        data = path.read_bytes()
        if metadata.SOURCE_EXTENSIONS.get(path.suffix) is None or path.stem == "out_of_scope":
            continue
        parts.append(metadata.skeleton(path, data, trust_words=False, python_row=python_row))
    return bytes([10]).join(parts)


def size(data):
    return len(lzma.compress(data, preset=9)) if data else 0


def main():
    reference = skeleton_of("status-quo")
    alone_reference = size(reference)
    names = sys.argv[1:] or [name for name in theory.discover() if name != "status-quo"]
    rows = []
    for name in names:
        try:
            own = skeleton_of(name)
        except Exception as error:
            print(f"{name}: {error}")
            continue
        alone = size(own)
        if alone == 0:
            rows.append((0.0, name, 0, 0))
            continue
        extra = max(0, size(reference + bytes([10]) + own) - alone_reference)
        rows.append((extra / alone, name, alone, extra))
    print(f"{'row':30s} {'alone, bytes':>12s} {'after the status quo':>20s} {'new share':>9s}")
    for share, name, alone, extra in sorted(row for row in rows if row[2] >= 2000 or row[1].startswith("_cheat_")):   # a borrow call compresses to nothing and proves nothing
        print(f"{name:30s} {alone:12d} {extra:20d} {100 * share:8.0f}%")


if __name__ == "__main__":
    main()
