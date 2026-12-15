"""Static facts about a theory's implementation: size, literals, bundled data.

None of these is a verdict.  Together with the probes they let a reader tell a
derivation from a table: a table needs about as many typed digits as the data
it reproduces.
"""
from __future__ import annotations

import ast
import io
import re
import tokenize
import zlib
from pathlib import Path

TRIVIAL = {0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 12.0, 16.0, 0.5, 1.5, 0.25, 100.0, 1000.0}
SOURCE_SUFFIXES = {".py", ".js", ".ts", ".lean", ".jl", ".rs", ".c", ".cpp", ".go"}
IGNORED = {"theory.yaml", "README.md", "NOTES.md"}
IGNORED_DIRS = {"parameters.d", "__pycache__", "docs"}
NUMBER = re.compile(r"(?<![\w.])[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?(?![\w.])")


def _digits(text):
    """Significant digits typed in a numeric literal."""
    mantissa = text.lower().split("e")[0].replace("_", "").replace(".", "").lstrip("0-+").rstrip("0")
    return max(len(mantissa), 1)


def python_literals(source):
    """(count, typed significant digits) of non-trivial numeric literals."""
    count = digits = 0
    try:
        for token in tokenize.generate_tokens(io.StringIO(source).readline):
            if token.type != tokenize.NUMBER:
                continue
            try:
                value = complex(token.string.replace("_", "")).real if token.string[-1] in "jJ" else float(
                    int(token.string.replace("_", ""), 0) if token.string[:2].lower() in ("0x", "0o", "0b")
                    else token.string.replace("_", ""))
            except ValueError:
                continue
            if abs(value) in TRIVIAL:
                continue
            if float(value).is_integer() and abs(value) <= 64 and "." not in token.string and "e" not in token.string.lower():
                continue      # small integers: exponents, counts, indices
            count += 1
            digits += _digits(token.string)
    except (tokenize.TokenError, IndentationError):
        pass
    return count, digits


def static(directory):
    directory = Path(directory)
    files = [p for p in sorted(directory.rglob("*")) if p.is_file() and not (set(p.parts) & IGNORED_DIRS)
             and p.name not in IGNORED and not p.name.startswith(".")]
    code_bytes = data_bytes = loc = nodes = lit_count = lit_digits = 0
    blob = b""
    for path in files:
        raw = path.read_bytes()
        blob += raw
        if path.suffix in SOURCE_SUFFIXES:
            code_bytes += len(raw)
            text = raw.decode("utf-8", errors="replace")
            loc += sum(1 for line in text.splitlines() if line.strip() and not line.strip().startswith(("#", "//", "--")))
            if path.suffix == ".py":
                try:
                    nodes += sum(1 for _ in ast.walk(ast.parse(text)))
                except SyntaxError:
                    pass
                c, d = python_literals(text)
                lit_count += c
                lit_digits += d
            else:                          # other languages: same rule, lexed by pattern
                for number in NUMBER.findall(text):
                    try:
                        value = float(number)
                    except ValueError:
                        continue
                    plain_integer = "." not in number and "e" not in number.lower()
                    if abs(value) in TRIVIAL or (plain_integer and abs(value) <= 64):
                        continue
                    lit_count += 1
                    lit_digits += _digits(number)
        else:
            # Bundled data count as typed digits too: a table is a table in any file format.
            data_bytes += len(raw)
            for number in NUMBER.findall(raw.decode("utf-8", errors="replace")):
                try:
                    value = float(number)
                except ValueError:
                    continue
                if abs(value) in TRIVIAL:
                    continue
                lit_count += 1
                lit_digits += _digits(number)
    return {"files": [str(p.relative_to(directory)) for p in files], "code_bytes": code_bytes,
            "data_bytes": data_bytes, "loc": loc, "ast_nodes": nodes, "literals": lit_count,
            "literal_digits": lit_digits, "gzip_bytes": len(zlib.compress(blob, 9)) if blob else 0}
