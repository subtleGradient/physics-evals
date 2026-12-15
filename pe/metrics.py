"""Static facts about a theory's implementation: size, literals, bundled data, declared inputs.

The rule: everything the sandboxed theory can read is counted, and what is not counted
(README.md, NOTES.md, docs/, the manifest) the theory cannot read.  Numbers that reach the
theory through the manifest (fixed parameters, variant options) are counted separately as
"declared inputs".

None of these is a verdict.  Together with the probes they let a reader tell a derivation
from a table: a table needs about as many typed digits as the data it reproduces.
"""
from __future__ import annotations

import ast
import io
import re
import tokenize
import zlib
from pathlib import Path

import yaml

TRIVIAL = {0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 12.0, 16.0, 0.5, 1.5, 0.25, 100.0, 1000.0}
SOURCE_SUFFIXES = {".py", ".js", ".ts", ".lean", ".jl", ".rs", ".c", ".cpp", ".go"}
NUMBER = re.compile(r"(?<![\w.])[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?(?![\w.])")
# Libraries that ship tables of measured constants.  Importing one is not forbidden (the sandbox
# masks scipy's CODATA table anyway) but it is reported: measured inputs belong in ctx.const.
CONSTANT_LIBRARIES = re.compile(r"\b(scipy\.constants|astropy\.constants|astropy\.units|sympy\.physics\.units|"
                                r"periodictable|mendeleev|pint|CODATA|_codata)\b")


def _digits(text):
    """Significant digits typed in a numeric literal."""
    mantissa = text.lower().split("e")[0].replace("_", "").replace(".", "").lstrip("0-+").rstrip("0")
    return max(len(mantissa), 1)


def _count_numbers(text, small_integers_free=True):
    count = digits = 0
    for number in NUMBER.findall(text):
        try:
            value = float(number)
        except ValueError:
            continue
        plain_integer = "." not in number and "e" not in number.lower()
        if abs(value) in TRIVIAL or (small_integers_free and plain_integer and abs(value) <= 64):
            continue
        count += 1
        digits += _digits(number)
    return count, digits


def python_literals(source):
    """(count, typed significant digits) of non-trivial numeric literals, including numbers
    written inside string literals (a table in a string is still a table)."""
    count = digits = 0
    try:
        for token in tokenize.generate_tokens(io.StringIO(source).readline):
            if token.type == tokenize.STRING:
                c, d = _count_numbers(token.string)
                if c >= 8:            # a few numbers in a docstring or message are prose; many are data
                    count += c
                    digits += d
                continue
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


def _manifest_numbers(directory):
    """Numbers handed to the theory through its manifest: fixed parameters and variant options."""
    fixed = options = digits = 0
    files = [directory / "theory.yaml"] + sorted((directory / "parameters.d").glob("*.yaml"))
    for file in files:
        if not file.is_file():
            continue
        body = yaml.safe_load(file.read_text(encoding="utf-8")) or {}
        if isinstance(body, list):
            body = {"parameters": body}
        for parameter in body.get("parameters") or []:
            if parameter.get("fixed") is not None:
                fixed += 1
                digits += _digits(repr(float(parameter["fixed"])))
            # A free parameter that nothing fits reaches the theory at its starting value, so the
            # numbers that set it (init, prior bounds) are typed numbers too.
            prior = parameter.get("prior") or {}
            for value in (parameter.get("init"), prior.get("lo"), prior.get("hi")):
                if value is not None and abs(float(value)) not in TRIVIAL:
                    digits += _digits(repr(float(value)))
        for argument in body.get("entry") or []:
            c, d = _count_numbers(str(argument), small_integers_free=False)
            options += c
            digits += d

        def walk(node):
            nonlocal options, digits
            if isinstance(node, dict):
                for value in node.values():
                    walk(value)
            elif isinstance(node, (list, tuple)):
                for value in node:
                    walk(value)
            elif isinstance(node, (int, float)) and not isinstance(node, bool):
                if abs(float(node)) not in TRIVIAL:
                    options += 1
                    digits += _digits(repr(float(node)))
            elif isinstance(node, str):
                c, d = _count_numbers(node)
                options += c
                digits += d

        for variant in (body.get("variants") or {}).values():
            walk((variant or {}).get("options"))
    return fixed, options, digits


def static(directory):
    from .theory import staged_files

    directory = Path(directory)
    files = staged_files(directory)
    code_bytes = data_bytes = loc = nodes = lit_count = lit_digits = 0
    blob = b""
    libraries = set()
    for relative in files:
        path = directory / relative
        raw = path.read_bytes()
        blob += raw
        text = raw.decode("utf-8", errors="replace")
        if path.suffix in SOURCE_SUFFIXES:
            code_bytes += len(raw)
            libraries.update(CONSTANT_LIBRARIES.findall(text))
            loc += sum(1 for line in text.splitlines() if line.strip() and not line.strip().startswith(("#", "//", "--")))
            if path.suffix == ".py":
                try:
                    nodes += sum(1 for _ in ast.walk(ast.parse(text)))
                except SyntaxError:
                    pass
                c, d = python_literals(text)
            else:                          # other languages: same rule, lexed by pattern
                c, d = _count_numbers(text)
        else:
            # Bundled data count as typed digits too: a table is a table in any file format.
            data_bytes += len(raw)
            c, d = _count_numbers(text, small_integers_free=False)
        lit_count += c
        lit_digits += d
    fixed, options, manifest_digits = _manifest_numbers(directory)
    return {"files": [str(p) for p in files], "code_bytes": code_bytes,
            "data_bytes": data_bytes, "loc": loc, "ast_nodes": nodes, "literals": lit_count,
            "literal_digits": lit_digits, "gzip_bytes": len(zlib.compress(blob, 9)) if blob else 0,
            "fixed_parameters": fixed, "option_numbers": options, "manifest_digits": manifest_digits,
            "constant_libraries": sorted(libraries)}
