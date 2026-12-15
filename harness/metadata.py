"""What a theory is made of, measured from its files rather than taken on trust.

The rule: what a theory can read at run time, it pays for.  The sandbox lets a
theory read its run-time files (harness.theory.runtime_entries) and nothing
else in the repository; this module charges exactly those files.

source_bytes / gzip_bytes   size of the implementation
literals                    numeric literals in source files
knob_bits                   3.32 bits per significant decimal digit of every
                            literal with two or more significant digits
                          + the same for every declared parameter value,
                            whatever its status (at least one digit each)
                          + 8 bits per gzip byte of every file that is not
                            readable source ("opaque": binaries, pickles,
                            unknown extensions)
                          + the literals of modules borrowed from other theories
languages                   by file extension

The literal scan is a heuristic.  For Python it uses the tokenizer (comments
and strings are not counted); for other languages it strips line comments and
uses a regular expression.  Numbers with one significant digit (2, 4, 10, 0.5)
are free; everything else is counted, including exact mathematical constants
written as decimals -- use math.pi.  Numbers assembled at run time from
strings or arithmetic escape the scan; the description length of the source
(gzip_bytes) is reported next to it for that reason.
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


def runtime_files(manifest):
    """Every file the running theory can read in its own directory (see harness.theory.runtime_entries)."""
    from .theory import runtime_entries
    directory = Path(manifest["directory"])
    for entry in runtime_entries(manifest):
        for path in ([entry] if entry.is_file() else sorted(entry.rglob("*"))):
            if path.is_file() and "__pycache__" not in path.parts:
                yield path, path.relative_to(directory)


def file_literals(path, data):
    """(language, numeric literals) of a source file, or (None, None) for a file that is not readable source."""
    language = SOURCE_EXTENSIONS.get(path.suffix)
    if language is None:
        return None, None
    text = data.decode("utf-8", "replace")
    if path.suffix == ".py":
        return language, python_literals(text)
    if language == "data":
        return language, NUMBER.findall(text)
    return language, NUMBER.findall(LINE_COMMENT.sub("", text))


def analyse(manifest):
    """Measure a theory from the files it can read at run time.

    Source files are charged for their numeric literals.  Any other file is
    opaque to the scan and is charged 8 bits per byte of its gzip size, so a
    table cannot hide in a binary, a pickle or an unknown extension.  Declared
    parameter values are charged whatever their status.  Literals in modules
    borrowed from another theory are charged to the borrower as well.
    """
    from .theory import load_manifest
    total_bytes, blob, literals, languages, files, opaque_bits, opaque_files = 0, [], [], {}, 0, 0.0, 0
    for path, relative in runtime_files(manifest):
        data = path.read_bytes()
        language, found = file_literals(path, data)
        files += 1
        total_bytes += len(data)
        if language is None:
            opaque_files += 1
            opaque_bits += 8.0 * len(gzip.compress(data, 9))
            languages["opaque"] = languages.get("opaque", 0) + len(data)
            continue
        languages[language] = languages.get(language, 0) + len(data)
        blob.append(data)
        literals += found
    borrowed_bits = 0.0
    for other in manifest.get("borrows", []):
        try:
            lender = load_manifest(other)
        except Exception:
            continue
        for path, relative in runtime_files(lender):
            data = path.read_bytes()
            language, found = file_literals(path, data)
            borrowed_bits += 8.0 * len(gzip.compress(data, 9)) if language is None else sum(literal_bits(text) for text in found)
    code_bits = sum(literal_bits(text) for text in literals)
    parameter_bits = 0.0
    by_status = {}
    for parameter in manifest["parameters"]:
        by_status[parameter["status"]] = by_status.get(parameter["status"], 0) + 1
        if "value" in parameter:
            value = parameter["value"]
            text = repr(value) if isinstance(value, (int, float)) else str(value)
            numbers = NUMBER.findall(text) if not isinstance(value, (int, float)) else [text]
            # A number costs its digits (at least one digit's worth); a word costs what it would take to spell it.
            parameter_bits += sum(max(literal_bits(number), math.log2(10.0)) for number in numbers) if numbers else 8.0 * len(text) / 4.0
    return {
        "files": files, "source_bytes": total_bytes,
        "gzip_bytes": len(gzip.compress(b"".join(blob), 9)) if blob else 0,
        "languages": languages,
        "literals": len(literals),
        "literals_counted": sum(1 for text in literals if significant_digits(text) >= 2),
        "literal_bits": code_bits, "parameter_bits": parameter_bits,
        "opaque_files": opaque_files, "opaque_bits": opaque_bits, "borrowed_bits": borrowed_bits,
        "knob_bits": code_bits + parameter_bits + opaque_bits + borrowed_bits,
        "parameters": by_status, "parameters_total": len(manifest["parameters"]),
        "constants_consumed": list(manifest["constants"]),
        "observables": {name: entry["status"] for name, entry in manifest["observables"].items()},
    }
