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
                          + numbers spelled inside string constants, and 8 bits
                            per gzip byte of dense strings (base-64 and the like)
                          + the literals of modules borrowed from other theories
languages                   by file extension

The literal scan is a heuristic.  For Python it uses the tokenizer (comments
and strings are not counted); for other languages it uses a regular expression
on the text as it is staged: comments included, except for Bend, which like
Python is built and staged without its comments (harness/staging.py), and whose
Nat literals lose their 'n' so that 299792458n counts as 299792458.
Numbers with one significant digit (2, 4, 10, 0.5)
are free; everything else is counted, including exact mathematical constants
written as decimals -- use math.pi.  Known gaps: numbers assembled by
arithmetic on small integers, and data hidden in comments, docstrings or prose
and read back from the theory's own source file, escape the scan.  The
description length of the whole source (gzip_bytes) is reported next to knob
bits for that reason: it bounds what the files can carry.
"""
import gzip
import io
import math
import re
import tokenize
from pathlib import Path

SOURCE_EXTENSIONS = {
    ".py": "Python", ".lean": "Lean", ".rs": "Rust", ".c": "C", ".h": "C", ".cpp": "C++", ".js": "JavaScript",
    ".ts": "TypeScript", ".jl": "Julia", ".go": "Go", ".f90": "Fortran", ".sh": "Shell", ".awk": "awk", ".bend": "Bend",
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


BLOB_TOKEN = re.compile(r"[^\s]{24,}")


def string_charges(strings):
    """(numbers written inside strings, bits of dense blobs) for a list of string constants.

    A number can be spelled in a string and parsed at run time, and a table can be packed
    into one base-64 or base-85 string; both are data.  Numbers inside strings count as
    literals.  Any run of 24 or more non-blank characters that is not ordinary text (fewer
    than 70% letters) is charged 8 bits per byte of its gzip size.
    """
    numbers, blob_bits = [], 0.0
    for text in strings:
        dense = []
        for token in BLOB_TOKEN.findall(text):
            letters = sum(character.isalpha() for character in token)
            if letters < 0.7 * len(token) or len(token) >= 200:
                dense.append(token)
        if dense:
            blob_bits += 8.0 * len(gzip.compress("".join(dense).encode("utf-8", "replace"), 9))
            for token in dense:
                text = text.replace(token, " ")
        numbers += NUMBER.findall(text)
    return numbers, blob_bits


def python_strings(source):
    """String constants of a Python file that are not docstrings (one entry per constant, adjacent literals joined)."""
    import ast
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError):
        return []
    docstrings = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
                docstrings.add(id(first.value))
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and id(node) not in docstrings:
            if isinstance(node.value, str):
                found.append(node.value)
            elif isinstance(node.value, bytes):
                found.append(node.value.decode("latin-1"))
    return found


QUOTED = re.compile(r'"((?:[^"\\\n]|\\.)*)"' + r"|'((?:[^'\\\n]|\\.)*)'")
BEND_NAT = re.compile(r"(?<![\w.])(\d+)n\b")


def runtime_files(manifest):
    """Every file the running theory can read in its own directory (see harness.theory.runtime_entries)."""
    from .theory import NOT_RUNTIME_SUFFIXES, runtime_entries
    directory = Path(manifest["directory"])
    for entry in runtime_entries(manifest):
        for path in ([entry] if entry.is_file() else sorted(entry.rglob("*"))):
            if path.is_file() and "__pycache__" not in path.parts and path.suffix.lower() not in NOT_RUNTIME_SUFFIXES:
                yield path, path.relative_to(directory)


def file_literals(path, data):
    """(language, numeric literals, blob bits) of a source file, or (None, None, 0) for a file that is not readable source."""
    language = SOURCE_EXTENSIONS.get(path.suffix)
    if language is None:
        return None, None, 0.0
    text = data.decode("utf-8", "replace")
    if path.suffix == ".py":
        # As it is run (harness/staging.py): without comments and docstrings, which the running row cannot read.
        from . import staging
        text = staging._canonical(path, data)
        in_strings, blob_bits = string_charges(python_strings(text))
        return language, python_literals(text) + in_strings, blob_bits
    if language == "data":
        return language, NUMBER.findall(text), 0.0
    code = text                                  # other languages are staged as written, comments included: charge them so
    if path.suffix == ".bend":
        # Bend is built and staged without its comments (harness/staging.py), like Python.  A Nat literal carries a
        # suffix (3n, 299792458n) that would hide it from NUMBER: drop the suffix.
        from . import staging
        code = BEND_NAT.sub(r"\1", staging._canonical(path, data))
    elif path.suffix == ".lean":
        # Lean is built and staged without its comments (harness/staging.py), like Bend and Python.
        from . import staging
        code = staging._canonical(path, data)
    strings = ["".join(groups) for groups in QUOTED.findall(code)]
    in_strings, blob_bits = string_charges(strings)
    return language, NUMBER.findall(QUOTED.sub(" ", code)) + in_strings, blob_bits


def analyse(manifest):
    """Measure a theory from the files it can read at run time.

    Source files are charged for their numeric literals.  Any other file is
    opaque to the scan and is charged 8 bits per byte of its gzip size, so a
    table cannot hide in a binary, a pickle or an unknown extension.  Declared
    parameter values are charged whatever their status.  Literals in modules
    borrowed from another theory are charged to the borrower as well.
    """
    from .theory import load_manifest
    total_bytes, blob, literals, languages, files, opaque_bits, opaque_files, string_bits = 0, [], [], {}, 0, 0.0, 0, 0.0
    for path, relative in runtime_files(manifest):
        data = path.read_bytes()
        language, found, dense_bits = file_literals(path, data)
        string_bits += dense_bits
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
    # Digits in the names of the files: the names are in the stage, so they are told too.
    for _, relative in runtime_files(manifest):
        literals += re.findall(r"\d{2,}", relative.as_posix())
    # Program text in the manifest's command is source too (complexity.command_text).
    from . import complexity, staging
    for argument in complexity.command_text(manifest):
        literals += NUMBER.findall(argument)
    # Borrowed files: those the row is granted and staged with (harness/staging.py), the same list the charge is for.
    borrowed_bits = 0.0
    try:
        granted = staging.plan(manifest)["borrowed"]
    except Exception:
        granted = {}
    for other in sorted(granted):
        for _, path in granted[other]:
            data = path.read_bytes()
            language, found, dense_bits = file_literals(path, data)
            borrowed_bits += 8.0 * len(gzip.compress(data, 9)) if language is None else sum(literal_bits(text) for text in found) + dense_bits
    code_bits = sum(literal_bits(text) for text in literals)
    # Choices made with data that no literal records (a functional form selected among candidates):
    # the manifest states them as 'charges: [{bits, reason}]'.
    declared_charge = float(sum(float(charge.get("bits", 0)) for charge in manifest.get("charges", [])))
    parameter_bits = 0.0
    by_status = {}
    for parameter in manifest["parameters"]:
        by_status[parameter["status"]] = by_status.get(parameter["status"], 0) + 1
        if "value" in parameter:
            value = parameter["value"]
            text = repr(value) if isinstance(value, (int, float)) else str(value)
            numbers = NUMBER.findall(text) if not isinstance(value, (int, float)) else [text]
            # A number costs its digits (at least one digit's worth).  A word costs six bits a character: what a
            # string of letters and digits can carry, so that a value spelled in letters is no cheaper than in digits.
            parameter_bits += sum(max(literal_bits(number), math.log2(10.0)) for number in numbers) if numbers else 6.0 * len(text)
        # The name is handed to the theory with the value, so it can carry information too: every digit in it is
        # charged as a digit, and what it has beyond 24 characters as text.
        label = str(parameter.get("name", ""))
        parameter_bits += math.log2(10.0) * sum(character.isdigit() for character in label) + 6.0 * max(0, len(label) - 24)
    return {
        "files": files, "source_bytes": total_bytes,
        "gzip_bytes": len(gzip.compress(b"".join(blob), 9)) if blob else 0,
        "languages": languages,
        "literals": len(literals),
        "literals_counted": sum(1 for text in literals if significant_digits(text) >= 2),
        "literal_bits": code_bits, "parameter_bits": parameter_bits,
        "opaque_files": opaque_files, "opaque_bits": opaque_bits, "borrowed_bits": borrowed_bits, "string_bits": string_bits,
        "declared_charge_bits": declared_charge,
        "knob_bits": code_bits + parameter_bits + opaque_bits + borrowed_bits + string_bits + declared_charge,
        "parameters": by_status, "parameters_total": len(manifest["parameters"]),
        "constants_consumed": list(manifest["constants"]),
        "observables": {name: entry["status"] for name, entry in manifest["observables"].items()},
    }
