"""What a theory is made of, measured from its files rather than taken on trust.

source_bytes / gzip_bytes   size of the implementation (manifest excluded)
literals                    numeric literals in the source
knob_bits                   3.32 bits per significant decimal digit of every
                            literal with two or more significant digits, plus
                            the same for every declared parameter value.  A
                            lookup table pays here for every number it stores.
languages                   by file extension

The literal scan is a heuristic.  For Python it uses the tokenizer (comments
and strings are not counted); for other languages it strips line comments and
uses a regular expression.  Integers with one significant digit (2, 4, 10, 0.5)
are free; everything else is counted, including exact mathematical constants
written as decimals -- use math.pi.
"""
import gzip
import io
import math
import re
import tokenize
from pathlib import Path

SOURCE_EXTENSIONS = {
    ".py": "Python", ".lean": "Lean", ".rs": "Rust", ".c": "C", ".h": "C", ".cpp": "C++", ".js": "JavaScript",
    ".ts": "TypeScript", ".jl": "Julia", ".go": "Go", ".f90": "Fortran", ".sh": "Shell", ".awk": "awk",
    ".json": "data", ".csv": "data", ".tsv": "data", ".txt": "data", ".dat": "data", ".toml": "config",
}
SKIP_DIRS = {"__pycache__", ".lake", "build", "target", "node_modules", ".git", "tests", "docs", "derivations"}
NUMBER = re.compile(r"(?<![\w.])(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?(?![\w.])")
LINE_COMMENT = re.compile(r"(//|--|#).*$", re.M)


def significant_digits(text):
    """Significant decimal digits of a numeric literal as written."""
    text = text.lower().replace("_", "")
    if text.startswith(("0x", "0b", "0o")):
        return 1
    mantissa = re.split(r"e", text)[0].rstrip("jl")
    digits = mantissa.replace(".", "").strip("0")
    return max(1, len(digits))


def literal_bits(text):
    digits = significant_digits(text)
    return 0.0 if digits < 2 else digits * math.log2(10.0)


def python_literals(source):
    found = []
    try:
        for token in tokenize.generate_tokens(io.StringIO(source).readline):
            if token.type == tokenize.NUMBER:
                found.append(token.string)
    except (tokenize.TokenError, IndentationError, SyntaxError):
        found = NUMBER.findall(LINE_COMMENT.sub("", source))
    return found


def source_files(directory):
    directory = Path(directory)
    for path in sorted(directory.rglob("*")):
        if not path.is_file() or path.suffix not in SOURCE_EXTENSIONS:
            continue
        relative = path.relative_to(directory)
        if any(part in SKIP_DIRS or part.startswith(".") for part in relative.parts):
            continue
        yield path, relative


def analyse(manifest):
    directory = Path(manifest["directory"])
    total_bytes, blob, literals, languages, files = 0, [], [], {}, 0
    for path, relative in source_files(directory):
        data = path.read_bytes()
        text = data.decode("utf-8", "replace")
        language = SOURCE_EXTENSIONS[path.suffix]
        languages[language] = languages.get(language, 0) + len(data)
        total_bytes += len(data)
        blob.append(data)
        files += 1
        if path.suffix == ".py":
            literals += python_literals(text)
        elif language == "data":
            literals += NUMBER.findall(text)
        else:
            literals += NUMBER.findall(LINE_COMMENT.sub("", text))
    code_bits = sum(literal_bits(text) for text in literals)
    parameter_bits = 0.0
    by_status = {}
    for parameter in manifest["parameters"]:
        by_status[parameter["status"]] = by_status.get(parameter["status"], 0) + 1
        if parameter["status"] in ("fitted", "postulated") and "value" in parameter:
            parameter_bits += max(literal_bits(repr(parameter["value"])), math.log2(10.0))
    return {
        "files": files, "source_bytes": total_bytes,
        "gzip_bytes": len(gzip.compress(b"".join(blob), 9)) if blob else 0,
        "languages": languages,
        "literals": len(literals),
        "literals_counted": sum(1 for text in literals if significant_digits(text) >= 2),
        "literal_bits": code_bits, "parameter_bits": parameter_bits,
        "knob_bits": code_bits + parameter_bits,
        "parameters": by_status, "parameters_total": len(manifest["parameters"]),
        "constants_consumed": list(manifest["constants"]),
        "observables": {name: entry["status"] for name, entry in manifest["observables"].items()},
    }
