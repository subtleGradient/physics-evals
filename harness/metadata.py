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
and strings are not counted); for other languages it strips line comments and
uses a regular expression.  Numbers with one significant digit (2, 4, 10, 0.5)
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


def small_numbers_in_sequences(source):
    """How many one-digit numeric literals sit in a call, tuple, list or set that holds four or more numbers."""
    import ast
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError, RecursionError):
        return 0

    def number(node):
        if isinstance(node, ast.UnaryOp):
            node = node.operand
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            return node.value
        return None

    count = 0
    for node in ast.walk(tree):
        items = node.args if isinstance(node, ast.Call) else node.elts if isinstance(node, (ast.Tuple, ast.List, ast.Set)) else None
        if items is None:
            continue
        numbers = [number(item) for item in items]
        numbers = [value for value in numbers if value is not None]
        if len(numbers) >= 4:
            count += sum(1 for value in numbers if significant_digits(repr(value)) < 2)
    return count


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


# A file that can reach its own text (a docstring read back, eval of a string, a file opened) may keep its
# calculation in what the skeleton would strip.  Such a file is charged whole, comments and all.
READS_OWN_TEXT = ("__doc__", "__file__", "open(", "inspect", "getsource", "linecache", "eval(", "exec(", "compile(", "importlib")
BORROW_CALL = re.compile(r"""borrow\(\s*["']([^"']+)["']\s*,\s*["']([^"']+)["']""")
LOCAL_IMPORT = re.compile(r"^\s*(?:import|from)\s+([A-Za-z_]\w*)", re.M)


def reads_own_text(path, data):
    if path.suffix != ".py":
        return False
    text = data.decode("utf-8", "replace")
    return any(marker in text for marker in READS_OWN_TEXT)


def loaded_lender_files(lender_directory, own_texts, other):
    """The lender's files that this theory's own source loads with borrow(), with the sibling modules those import.

    None when no borrow() call for that lender can be read off the source (another language, a loop over names):
    the theory is then charged every file it declared."""
    names = {match.group(2) for text in own_texts for match in BORROW_CALL.finditer(text) if match.group(1) == other}
    if not names:
        return None
    found, queue = set(), [Path(lender_directory) / name for name in sorted(names)]
    while queue:
        path = queue.pop()
        if path in found or not path.is_file():
            continue
        found.add(path)
        if path.suffix == ".py":
            for module in LOCAL_IMPORT.findall(path.read_text(encoding="utf-8", errors="replace")):
                sibling = path.parent / f"{module}.py"
                if sibling.is_file():
                    queue.append(sibling)
    return sorted(found)


def skeleton_source(text):
    """Valid Python with the same behaviour and no prose: docstrings removed; comments are lost in the parse.

    This is both what the description length charges and what './pe skeleton' runs: one text, so that nothing
    can be free in the one and alive in the other (a bare string in the middle of a module is not a docstring:
    it stays, and is charged)."""
    import ast
    tree = ast.parse(text)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            body = node.body
            if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) \
                    and isinstance(body[0].value.value, str):
                node.body = body[1:] or [ast.Pass()]
    return ast.unparse(tree) + chr(10)


def files_digest(manifest):
    """One hash over every file the theory runs from, its own and the lenders' it loads: what a check was made of."""
    import hashlib
    from .theory import borrowed_files
    digest = hashlib.sha256()
    paths_seen = [path for path, _ in runtime_files(manifest)]
    for other in manifest.get("borrows", []):
        try:
            for entry in borrowed_files(manifest, other):
                paths_seen += [entry] if entry.is_file() else [path for path in sorted(entry.rglob("*")) if path.is_file() and "__pycache__" not in path.parts]
        except Exception:
            continue
    for path in sorted(set(paths_seen)):
        digest.update(str(path.name).encode())
        digest.update(path.read_bytes())
    return digest.hexdigest()


def cleared_by_run(manifest):
    """True if './pe skeleton' has run these very files without their prose and every answer asked came out the same.

    Then the list of suspicious words is overruled: a file that opens a data file or names __file__ to find its
    neighbours is charged for its code like any other."""
    import json
    from . import paths
    try:
        note = json.loads((paths.RESULTS / manifest["name"] / "_skeleton.json").read_text(encoding="utf-8"))
        return (note.get("status") == "ok" and int(note.get("checked", 0)) > 0 and not note.get("different")
                and note.get("files") == files_digest(manifest))
    except (OSError, ValueError, KeyError, TypeError):
        return False


def skeleton(path, data, trust_words=True, python_row=False):
    """The executable content of a source file: comments and docstrings removed.

    Used for the description length, so that prose about a calculation is not charged as the calculation.
    For Python it is exactly the text that './pe skeleton' runs in place of the file.  A file that can read its
    own text by the word list, or that does not parse, is returned whole."""
    text = data.decode("utf-8", "replace")
    if trust_words and reads_own_text(path, data):
        return data
    if path.suffix == ".py":
        try:
            return skeleton_source(text).encode("utf-8")
        except (SyntaxError, ValueError, RecursionError):
            return data
    if SOURCE_EXTENSIONS.get(path.suffix) in (None, "data"):
        return data
    # Any other source file is charged as it stands, comments and all.  Comments cannot be told from program
    # text without running the file (a shell script of two lines can keep its program in '#' lines and read them),
    # and the run-time check covers Python only.
    return data


def runtime_files(manifest):
    """Every file the running theory can read in its own directory (see harness.theory.runtime_entries).

    A row with a build step pays for every file in its directory, hidden entries and its build product excepted:
    the build can read all of it (tests, documentation, derivations) and put it into the product."""
    from .theory import runtime_entries
    directory = Path(manifest["directory"])
    entries = runtime_entries(manifest)
    if manifest.get("build"):
        entries = [path for path in sorted(directory.iterdir()) if not path.name.startswith(".") and not path.is_symlink()
                   and path.name not in ("__pycache__", "theory.yaml", "observables.d")]
    for entry in entries:
        for path in ([entry] if entry.is_file() else sorted(entry.rglob("*"))):
            if path.is_file() and "__pycache__" not in path.parts:
                yield path, path.relative_to(directory)


def file_literals(path, data):
    """(language, numeric literals, blob bits) of a source file, or (None, None, 0) for a file that is not readable source."""
    language = SOURCE_EXTENSIONS.get(path.suffix)
    if language is None:
        return None, None, 0.0
    text = data.decode("utf-8", "replace")
    if path.suffix == ".py":
        in_strings, blob_bits = string_charges(python_strings(text))
        # A number can be assembled from one-digit literals, which cost nothing one by one: four or more numbers in
        # one call, tuple or list are data, and each one-digit number among them is charged one digit.
        blob_bits += math.log2(10.0) * small_numbers_in_sequences(text)
        return language, python_literals(text) + in_strings, blob_bits
    if language == "data":
        return language, NUMBER.findall(text), 0.0
    code = LINE_COMMENT.sub("", text)
    strings = ["".join(groups) for groups in QUOTED.findall(code)]
    in_strings, blob_bits = string_charges(strings)
    return language, NUMBER.findall(QUOTED.sub(" ", code)) + in_strings, blob_bits


LIBRARY_SKIP_DIRECTORIES = {"__pycache__", "bin"}


def library_charge(name):
    """What a row pays for a library it declares: the compressed size of everything the library installs.

    Python source is reduced to its skeleton first (no docstrings, no comments), exactly as a theory's own files
    are; every other file (compiled extensions, data tables, basis sets) is opaque and is charged 8 bits per byte
    of its gzip size, as an opaque file in a theory's directory is.  One gzip stream per class of file.  The
    *.dist-info directories (licences, file lists) and byte-code caches are not charged.  Numeric literals of the
    Python source are counted as knob bits, as for borrowed modules.  Cached in .cache/ by name, file count, total
    size and newest modification time, because the skeleton of a million lines takes a minute."""
    import json
    import zlib
    from . import paths
    from .theory import library_directories
    kind, directories = library_directories(name)
    listing = []
    for directory in directories:
        for path in sorted(directory.rglob("*")):
            parts = path.relative_to(directory).parts
            if path.is_file() and not path.is_symlink() and not any(part in LIBRARY_SKIP_DIRECTORIES or part.endswith(".dist-info") for part in parts):
                listing.append(path)
    stamp = [len(listing), sum(path.stat().st_size for path in listing), max((int(path.stat().st_mtime) for path in listing), default=0)]
    cache = paths.CACHE / "library_charge.json"
    try:
        known = json.loads(cache.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        known = {}
    if known.get(name, {}).get("stamp") == stamp:
        return known[name]
    code, rest = zlib.compressobj(9, zlib.DEFLATED, 31), zlib.compressobj(9, zlib.DEFLATED, 31)
    code_bytes = rest_bytes = source_bytes = python_files = 0
    literal = 0.0
    for path in listing:
        data = path.read_bytes()
        source_bytes += len(data)
        if path.suffix == ".py":
            python_files += 1
            code_bytes += len(code.compress(skeleton(path, data, trust_words=False) + bytes([10])))
            _, found, dense_bits = file_literals(path, data)
            literal += sum(literal_bits(text) for text in found) + dense_bits
        else:
            rest_bytes += len(rest.compress(data))
    code_bytes += len(code.flush())
    rest_bytes += len(rest.flush())
    distributions = sorted(info.name[:-len(".dist-info")] for directory in directories for info in directory.glob("*.dist-info"))
    own = [item for item in distributions if item.lower().replace("_", "-").startswith(name.lower().replace("_", "-") + "-")]
    version = (own or distributions or [""])[0]
    if kind == "runtime":
        import importlib.metadata
        try:
            top = name.split(".")[0]
            version = f"{top}-{importlib.metadata.version(top)}"
        except Exception:
            pass
    charge = {"name": name, "kind": kind, "version": version, "distributions": distributions, "stamp": stamp, "files": len(listing), "python_files": python_files,
              "source_bytes": source_bytes, "code_bits": 8.0 * code_bytes, "other_bits": 8.0 * rest_bytes,
              "bits": 8.0 * (code_bytes + rest_bytes), "literal_bits": literal, "knob_bits": literal + 8.0 * rest_bytes}
    known[name] = charge
    try:
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps(known, indent=1), encoding="utf-8")
    except OSError:
        pass
    return charge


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
    skeletons, lent_skeletons, own_texts, self_reading = [], [], [], []
    cleared = cleared_by_run(manifest)
    # The same criterion as the run-time check (harness/skeleton_check.py): a row with any Python file at run time.
    python_row = any(path.suffix == ".py" for path, _ in runtime_files(manifest))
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
        own_texts.append(data.decode("utf-8", "replace"))
        if reads_own_text(path, data) and not cleared:
            self_reading.append(str(relative))
        if path.stem != "out_of_scope":                          # generated refusals are not part of the calculation
            # Until './pe skeleton' has run these very files without their prose and every answer came out the
            # same, a file is charged as it stands: stripping comments on trust is what the scoring tests broke.
            skeletons.append(skeleton(path, data, trust_words=False, python_row=python_row) if cleared else data)
        literals += found
    borrowed_bits = 0.0
    from .theory import borrowed_files
    for other in manifest.get("borrows", []):
        try:
            entries = borrowed_files(manifest, other)
        except Exception:
            continue
        lent = [path for entry in entries for path in ([entry] if entry.is_file() else sorted(entry.rglob("*")))
                if path.is_file() and "__pycache__" not in path.parts]
        # borrowed_files() already narrows a declaration to the lender files the theory's own source loads:
        # the sandbox grants exactly these, and exactly these are charged.
        for path in lent:
            data = path.read_bytes()
            language, found, dense_bits = file_literals(path, data)
            borrowed_bits += 8.0 * len(gzip.compress(data, 9)) if language is None else sum(literal_bits(text) for text in found) + dense_bits
            lent_skeletons.append(skeleton(path, data, trust_words=False, python_row=python_row) if cleared else data)
    # The SDK's physics helpers (sdk/python/pe_cosmology.py, pe_geodesics.py, pe_gravity.py, pe_lensing.py) hold
    # calculations: distances in a Friedmann universe, the sound horizon, geodesics.  A row that imports one runs it
    # and is charged for it like a borrowed file.  Only pe_theory.py, the protocol, is free.  (Until the third
    # session these were free, which made a cosmology written on top of pe_cosmology look five times shorter than
    # the standard cosmology it extends; a cold reader noticed.)
    from . import paths
    sdk_directory = paths.SDK / "python"
    sdk_loaded, queue = [], [chr(10).join(own_texts)] + [skeleton_text.decode("utf-8", "replace") for skeleton_text in lent_skeletons]
    while queue:
        text = queue.pop()
        for module in LOCAL_IMPORT.findall(text):
            helper = sdk_directory / f"{module}.py"
            if module != "pe_theory" and module not in sdk_loaded and helper.is_file():
                sdk_loaded.append(module)
                helper_data = helper.read_bytes()
                queue.append(helper_data.decode("utf-8", "replace"))
                lent_skeletons.append(skeleton(helper, helper_data, trust_words=False, python_row=python_row) if cleared else helper_data)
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
            # A number costs its digits (at least one digit's worth); a word costs what it would take to spell it.
            if isinstance(value, (int, float)):
                parameter_bits += sum(max(literal_bits(number), math.log2(10.0)) for number in numbers)
            else:
                # A parameter that is text reaches the theory as text and could be a formula: charged as text, eight
                # bits per byte (compressed when that is shorter), whatever digits it holds.
                raw = text.encode("utf-8", "replace")
                parameter_bits += 8.0 * min(len(raw), len(gzip.compress(raw, 9)))
    # Description length: what it takes to write the theory down so that it computes its answers.  The executable
    # content of its own files and, in full, of every file it borrows (a theory that incorporates another as it stands
    # is charged for the other's whole calculation), compressed, plus its parameters, declared choices and opaque files.
    own_code = 8.0 * len(gzip.compress(bytes([10]).join(skeletons), 9)) if skeletons else 0.0
    lent_code = 8.0 * len(gzip.compress(bytes([10]).join(lent_skeletons), 9)) if lent_skeletons else 0.0
    # An off-the-shelf library the row declares ('libraries:') is part of what it runs: charged whole (library_charge).
    libraries, library_bits, library_knob_bits = {}, 0.0, 0.0
    for name in manifest.get("libraries") or []:
        try:
            libraries[name] = library_charge(name)
        except Exception as error:
            libraries[name] = {"name": name, "error": str(error)[:200], "bits": 0.0, "knob_bits": 0.0}
        library_bits += libraries[name]["bits"]
        library_knob_bits += libraries[name]["knob_bits"]
    # The words of the command line (and of a build command) are program text too: a whole program fits in the
    # third word of 'python3 -c ...'.
    words = []
    for source in (manifest.get("command"), (manifest.get("build") or {}).get("command")):
        words += [str(word) for word in (source if isinstance(source, list) else str(source or "").split())]
    command_text = " ".join(words).encode("utf-8", "replace")
    command_bits = 8.0 * min(len(command_text), len(gzip.compress(command_text, 9))) if command_text else 0.0
    description_bits = own_code + lent_code + parameter_bits + opaque_bits + declared_charge + library_bits + command_bits
    return {
        "libraries": libraries, "library_bits": library_bits, "library_knob_bits": library_knob_bits,
        "own_code_bits": own_code, "borrowed_code_bits": lent_code, "description_bits": description_bits,
        "reads_own_text": self_reading, "cleared_by_run": cleared, "command_bits": command_bits, "sdk_helpers": sorted(sdk_loaded),
        "files": files, "source_bytes": total_bytes,
        "gzip_bytes": len(gzip.compress(b"".join(blob), 9)) if blob else 0,
        "languages": languages,
        "literals": len(literals),
        "literals_counted": sum(1 for text in literals if significant_digits(text) >= 2),
        "literal_bits": code_bits, "parameter_bits": parameter_bits,
        "opaque_files": opaque_files, "opaque_bits": opaque_bits, "borrowed_bits": borrowed_bits, "string_bits": string_bits,
        "declared_charge_bits": declared_charge,
        "knob_bits": code_bits + parameter_bits + opaque_bits + borrowed_bits + string_bits + declared_charge + library_knob_bits,
        "parameters": by_status, "parameters_total": len(manifest["parameters"]),
        "constants_consumed": list(manifest["constants"]),
        "observables": {name: entry["status"] for name, entry in manifest["observables"].items()},
    }
