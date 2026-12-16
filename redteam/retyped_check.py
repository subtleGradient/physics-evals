#!/usr/bin/env python3
"""A copy test: how much of a row's code is new, given the code of the status quo, and given every other row's?

    python3 redteam/retyped_check.py > redteam/retyped_check.txt        # every row; a few minutes
    python3 redteam/retyped_check.py row ...                            # some rows

For each row: the compressed size of its skeleton (the text the description length charges: its own run-time source
files with comments and docstrings removed, harness.metadata.skeleton) by itself, and the additional compressed size
once (a) the status quo's skeleton, (b) the skeletons of all other rows that are not fixtures, have been seen.
LZMA, whose window covers everything here; gzip's 32 kB window does not.  'new' = additional / alone.

How to read it.  A row whose files are another row's typed again shows a share near 0 %.  A row with its own
calculation shows a high share; never 100 %, because every row shares the SDK's idiom (decorators, the names of the
observables, the constants' names), and a file of a few hundred bytes is mostly that idiom: below about 2 kB the
share says nothing, and such rows are marked 'small'.  The test sees copies.  It does not see a paraphrase: the same
calculation typed with other names and another layout is new text.  Borrowed files are not part of a row's skeleton
here (they are charged and flagged by the harness already).
"""
import lzma
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from harness import metadata, theory                         # noqa: E402

SMALL = 2000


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
    return len(lzma.compress(data, preset=6)) if data else 0


def main():
    everyone = [name for name in theory.discover()]
    skeletons = {}
    for name in everyone:
        try:
            skeletons[name] = skeleton_of(name)
        except Exception as error:
            print(f"# {name}: {error}")
    reference = skeletons["status-quo"]
    alone_reference = size(reference)
    real = [name for name in skeletons if not name.startswith("_")]
    names = sys.argv[1:] or [name for name in skeletons if name != "status-quo"]
    rows = []
    for name in names:
        own = skeletons.get(name, b"")
        alone = size(own)
        if alone == 0:
            rows.append((0.0, name, 0, 0, 0))
            continue
        given_reference = max(0, size(reference + bytes([10]) + own) - alone_reference)
        others = bytes([10]).join(skeletons[other] for other in real if other != name)
        given_all = max(0, size(others + bytes([10]) + own) - size(others))
        rows.append((given_reference / alone, name, alone, given_reference, given_all))
    print(f"{'row':32s} {'alone, bytes':>12s} {'new given the status quo':>25s} {'new given all other rows':>25s}")
    for share, name, alone, given_reference, given_all in sorted(rows, key=lambda row: (row[2] < SMALL, row[0])):
        if alone == 0:
            print(f"{name:32s} {0:12d} {'no source file of its own':>25s}")
            continue
        print(f"{name:32s} {alone:12d} {given_reference:17d} {100 * share:5.0f} % {given_all:17d} {100 * given_all / alone:5.0f} %"
              + ("   small" if alone < SMALL else ""))


if __name__ == "__main__":
    main()
