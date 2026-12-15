#!/usr/bin/env python3
"""List the numeric literals (two or more significant digits) in a theory's run-time Python files, with line and context.
    python3 review/literals.py THEORY [THEORY ...]"""
import io, sys, tokenize
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from harness import metadata, theory as theory_module
for name in sys.argv[1:]:
    manifest = theory_module.load_manifest(name)
    print(f"== {name}")
    for path, rel in metadata.runtime_files(manifest):
        if path.suffix != ".py":
            if path.suffix not in (".yaml", ".md"):
                print(f"   [non-python run-time file] {rel}")
            continue
        src = path.read_text()
        lines = src.splitlines()
        for tok in tokenize.generate_tokens(io.StringIO(src).readline):
            if tok.type == tokenize.NUMBER and metadata.significant_digits(tok.string) >= 2:
                print(f"   {rel}:{tok.start[0]}: {tok.string:>14s}   {lines[tok.start[0]-1].strip()[:130]}")
