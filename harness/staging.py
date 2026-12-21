"""Run what is charged.

A row is charged for the length of what it runs (harness/complexity.py).  For that to be true and not merely
intended, the harness does not run a row from its directory.  It runs it from a stage: a copy that holds exactly
the charged text and nothing else.

    own       the row's run-time files.  Python source is written in canonical form (comments and docstrings
              removed), and so is Bend source (comments removed; its build compiles that form too): they are not
              charged, so they are not there to be read back.  Every other file is copied as it is and charged as
              it is.
    borrowed  of each lender, only the files granted: those the manifest lists; or, for a lender declared by bare
              name, the files the row's source names in borrow("lender", "file") calls, closed under what those
              files import or name in turn; or the whole lender when the source names none.
    sdk       the protocol module, and of the physics helpers only those the staged source names.

The sandbox lets the row read the stage and not the repository.  So a file that is not charged cannot be opened,
a comment or a docstring cannot carry code, a lender's other modules are out of reach, and a helper imported
under a computed name is not found.  harness/complexity.py charges the same plan, file for file.

Rows of kind 'engineering' are not staged: they wrap an installed library, run outside the sandbox, are flagged
'library' and take no part in any comparison of description lengths.
"""
import ast
import hashlib
import os
import re
import shutil
import time
import uuid
from pathlib import Path

from . import metadata, paths

VERSION = "stage-2"
BORROW_CALL = re.compile(r"""borrow\(\s*['"]([^'"]+)['"]\s*,\s*['"]([^'"]+)['"]""")
SDK_PHYSICS = {
    "pe_gravity": ("pe_gravity.py", "pe_geodesics.py"),
    "pe_geodesics": ("pe_geodesics.py",),
    "pe_cosmology": ("pe_cosmology.py",),
    "pe_lensing": ("pe_lensing.py",),
}
SDK_PROTOCOL = ("pe_theory.py",)
# Files of a build recipe: not part of the running theory, but a build step reads them, so a row with a build step
# is charged for them and the build sees them.
RECIPES = ("lakefile.toml", "lakefile.lean", "lake-manifest.json", "lean-toolchain", "Cargo.toml", "Cargo.lock", "Makefile")
_CANONICAL = {}


def canonical(path):
    """The text a file is charged for and staged as, or None for a file that is not readable source (charged and
    staged as bytes).  Python: comments and docstrings removed, a first line '#!...' kept.  Bend: comments removed.
    Anything else: as written."""
    path = Path(path)
    stat = path.stat()
    key = (str(path), stat.st_size, stat.st_mtime_ns)
    if key not in _CANONICAL:
        _CANONICAL[key] = _canonical(path, path.read_bytes())
    return _CANONICAL[key]


def _bend_canonical(text):
    """Bend source without its comments: every '#' outside a string or a character literal ends the line's code.
    Lines are kept (empty), so that a compiler message about the staged or built file names the line of the source."""
    lines = []
    for line in text.split("\n"):
        index, quote, cut = 0, None, len(line)
        while index < len(line):
            character = line[index]
            if quote is not None:
                if character == "\\":
                    index += 1
                elif character == quote:
                    quote = None
            elif character == '"':
                quote = '"'
            elif character == "'" and re.match(r"'(?:\\.|[^'\\])'", line[index:]):
                index += len(re.match(r"'(?:\\.|[^'\\])'", line[index:]).group(0)) - 1
            elif character == "#":
                cut = index
                break
            index += 1
        lines.append(line[:cut].rstrip())
    return "\n".join(lines).rstrip("\n") + "\n"


_LEAN_CHAR = re.compile(r"'(?:\\.|[^'\\])'")


def _lean_canonical(text):
    """Lean source without its comments: '--' to the end of the line, and nested '/- ... -/' blocks (doc comments
    '/-- -/' and '/-! -/' included), outside string and character literals.  A block comment keeps its newlines, so
    that line numbers in compiler messages still name the line of the source."""
    out, index, depth, length = [], 0, 0, len(text)
    while index < length:
        if depth:
            if text.startswith("/-", index):
                depth, index = depth + 1, index + 2
            elif text.startswith("-/", index):
                depth, index = depth - 1, index + 2
                if not depth:
                    out.append(" ")
            else:
                if text[index] == "\n":
                    out.append("\n")
                index += 1
            continue
        character = text[index]
        if text.startswith("/-", index):
            depth, index = 1, index + 2
        elif text.startswith("--", index):
            end = text.find("\n", index)
            index = length if end < 0 else end
        elif character == '"':
            end = index + 1
            while end < length and text[end] != '"':
                end += 2 if text[end] == "\\" else 1
            out.append(text[index:end + 1])
            index = end + 1
        elif character == "'" and (index == 0 or not (text[index - 1].isalnum() or text[index - 1] in "_'!?.")) \
                and _LEAN_CHAR.match(text, index):
            literal = _LEAN_CHAR.match(text, index).group(0)
            out.append(literal)
            index += len(literal)
        else:
            out.append(character)
            index += 1
    return "\n".join(line.rstrip() for line in "".join(out).split("\n")).rstrip("\n") + "\n"


CANONICAL_SUFFIXES = (".py", ".bend", ".lean")      # staged (and built) in canonical form; every other file as it is


def _canonical(path, data):
    if metadata.SOURCE_EXTENSIONS.get(path.suffix) is None:
        return None
    text = data.decode("utf-8", "replace")
    if path.suffix == ".bend":
        return _bend_canonical(text)
    if path.suffix == ".lean":
        return _lean_canonical(text)
    if path.suffix != ".py":
        return text
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return text
    for node in ast.walk(tree):
        body = getattr(node, "body", None)
        if (isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and body
                and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant)
                and isinstance(body[0].value.value, str)):
            node.body = body[1:] or [ast.Pass()]
    first = text.split("\n", 1)[0]
    return (first + "\n" if first.startswith("#!") else "") + ast.unparse(tree) + "\n"


def _walk(entries):
    from .theory import is_runtime_file
    for entry in entries:
        for path in ([entry] if entry.is_file() else sorted(entry.rglob("*"))):
            if is_runtime_file(path):
                yield path


def _named(text, python):
    """(string constants, imported module names) of a source text."""
    strings, modules = set(), set()
    if python:
        try:
            tree = ast.parse(text)
        except SyntaxError:
            tree = None
        if tree is not None:
            for node in ast.walk(tree):
                if isinstance(node, ast.Constant) and isinstance(node.value, str) and 0 < len(node.value) < 200:
                    strings.add(node.value)
                elif isinstance(node, ast.Import):
                    modules.update(alias.name for alias in node.names)
                elif isinstance(node, ast.ImportFrom):
                    base = node.module or ""
                    modules.add(base)
                    modules.update((base + "." if base else "") + alias.name for alias in node.names)
            return strings, modules
    strings.update(match for groups in metadata.QUOTED.findall(text) for match in groups if 0 < len(match) < 200)
    return strings, modules


def plan(manifest):
    """What the row runs: {'own': [(relative, path)], 'borrowed': {lender: [(relative, path)]}, 'whole': [lenders taken
    whole], 'sdk': [file names], 'product': relative or None}.  The stage holds exactly this; the charge is for exactly this."""
    from .theory import TheoryError, load_manifest, runtime_entries
    directory = Path(manifest["directory"])
    own = [(path.relative_to(directory).as_posix(), path) for path in _walk(runtime_entries(manifest))]
    if manifest.get("build"):
        own += [(name, directory / name) for name in RECIPES if (directory / name).is_file()]
    lenders = {}
    for other in manifest.get("borrows", []):
        try:
            lender = load_manifest(other)
        except TheoryError:
            continue
        base = Path(lender["directory"])
        available = {path.relative_to(base).as_posix(): path for path in _walk(runtime_entries(lender))}
        wanted = (manifest.get("_borrowed_files") or {}).get(other)
        granted = set()
        for relative in wanted or []:
            inside = [name for name in available if name == relative or name.startswith(relative.rstrip("/") + "/")]
            if not inside:
                raise TheoryError(f"{manifest['name']}: cannot borrow {relative} from {other}: not one of its run-time files")
            granted.update(inside)
        lenders[other] = {"available": available, "explicit": bool(wanted), "granted": granted, "whole": False}

    def texts(files):
        for relative, path in files:
            text = canonical(path)
            if text is not None:
                yield relative, path, text

    own_texts = list(texts(own))

    def close():
        """Grant what the granted files name, to a fixed point."""
        for _ in range(12):
            before = sum(len(info["granted"]) for info in lenders.values())
            everything = [text for _, _, text in own_texts]
            for info in lenders.values():
                everything += [text for _, _, text in texts((name, info["available"][name]) for name in sorted(info["granted"]))]
            calls = {}
            for lender_name, relative in BORROW_CALL.findall("\n".join(everything)):
                calls.setdefault(lender_name, set()).add(relative)
            for other, info in lenders.items():
                if info["explicit"] or info["whole"]:
                    continue
                available = info["available"]
                info["granted"].update(name for name in calls.get(other, ()) if name in available)
                for relative, path, text in list(texts((name, available[name]) for name in sorted(info["granted"]))):
                    strings, modules = _named(text, path.suffix == ".py")
                    folder = relative.rsplit("/", 1)[0] + "/" if "/" in relative else ""
                    for string in strings:
                        for candidate in (string, folder + string):
                            candidate = os.path.normpath(candidate).replace(os.sep, "/") if candidate else candidate
                            if candidate in available:
                                info["granted"].add(candidate)
                            else:
                                info["granted"].update(name for name in available if name.startswith(candidate.rstrip("/") + "/"))
                    for module in modules:
                        stem = module.lstrip(".").replace(".", "/")
                        if not stem:
                            continue
                        for candidate in (stem + ".py", stem + "/__init__.py", folder + stem + ".py", folder + stem + "/__init__.py"):
                            if candidate in available:
                                info["granted"].add(candidate)
            if sum(len(info["granted"]) for info in lenders.values()) == before:
                break

    close()
    # A lender declared by bare name of which the source names no file: its files named as plain strings in the row's
    # own source (a list of modules borrowed in a loop); failing that, everything the lender runs.
    own_strings = set()
    for _, path, text in own_texts:
        own_strings |= _named(text, path.suffix == ".py")[0]
    for other, info in lenders.items():
        if not info["explicit"] and not info["granted"]:
            info["granted"].update(name for name in info["available"] if name in own_strings)
    close()
    for other, info in lenders.items():
        if not info["explicit"] and not info["granted"]:
            info["granted"].update(info["available"])
            info["whole"] = True
    close()
    borrowed = {other: [(name, info["available"][name]) for name in sorted(info["granted"])] for other, info in lenders.items()}
    used = set()
    for _, _, text in own_texts + [item for files in borrowed.values() for item in texts(files)]:
        for name, files in SDK_PHYSICS.items():
            if re.search(r"\b" + name + r"\b", text):
                used.update(files)
    return {"own": own, "borrowed": borrowed, "whole": sorted(other for other, info in lenders.items() if info["whole"]),
            "sdk": sorted(used), "product": (manifest.get("build") or {}).get("creates")}


STAMP = 946684800                                                   # every staged file and directory carries this time


def _place(source, target, text):
    """One file of the stage: the canonical text of a Python file, the bytes of any other.  Copied, not linked, with
    one fixed time and one of two modes, so that a file's time stamp or permission bits carry nothing into the stage
    (forty numbers were once carried as the modification times of forty empty files: reviewer's trick b12)."""
    target.parent.mkdir(parents=True, exist_ok=True)
    if text is not None and Path(source).suffix in CANONICAL_SUFFIXES:
        target.write_text(text, encoding="utf-8")
    else:
        shutil.copyfile(source, target)
    os.chmod(target, 0o755 if os.stat(source).st_mode & 0o100 else 0o644)
    os.utime(target, (STAMP, STAMP))


def stage(manifest, found=None):
    """The directory the row is run from (built once per state of its files).  Layout: theories/<row>/..., theories/<lender>/...,
    sdk/python/...  Returns the stage root."""
    found = plan(manifest) if found is None else found
    name = manifest["name"]
    directory = Path(manifest["directory"])
    sdk = paths.SDK / "python"
    listed = [("own", name, relative, path) for relative, path in found["own"]]
    if found["product"]:
        from .theory import build_product
        built = build_product(manifest)                              # in the harness's cache, never in the row's directory
        if built is not None and built.is_file():
            listed.append(("product", name, found["product"], built))
    listed += [("borrowed", other, relative, path) for other, files in sorted(found["borrowed"].items()) for relative, path in files]
    listed += [("sdk", "", file, sdk / file) for file in list(SDK_PROTOCOL) + found["sdk"] if (sdk / file).is_file()]
    digest = hashlib.sha1(VERSION.encode())
    for kind, owner, relative, path in listed:
        stat = os.stat(path)
        digest.update(f"{kind}|{owner}|{relative}|{stat.st_size}|{stat.st_mtime_ns}\n".encode())
    home = paths.CACHE / "stage" / name
    root = home / digest.hexdigest()[:20]
    if (root / ".complete").is_file():
        return root
    home.mkdir(parents=True, exist_ok=True)
    draft = home / f".draft-{os.getpid()}-{uuid.uuid4().hex[:8]}"
    try:
        for kind, owner, relative, path in listed:
            if kind == "sdk":
                _place(path, draft / "sdk" / "python" / relative, canonical(path))
            elif kind == "product":
                _place(path, draft / "theories" / owner / relative, None)
            else:
                _place(path, draft / "theories" / owner / relative, canonical(path))
        (draft / "theories" / name).mkdir(parents=True, exist_ok=True)
        (draft / ".complete").write_text(VERSION + "\n", encoding="utf-8")
        for folder, _, _ in os.walk(draft, topdown=False):
            os.chmod(folder, 0o755)
            os.utime(folder, (STAMP, STAMP))
        os.utime(draft / ".complete", (STAMP, STAMP))
        try:
            os.rename(draft, root)
        except OSError:                                               # another process staged the same state first
            pass
    finally:
        if draft.exists():
            shutil.rmtree(draft, ignore_errors=True)
    now = time.time()
    for old in home.iterdir():                                        # stages of earlier states of the row
        try:
            made = (old / ".made").stat().st_mtime if (old / ".made").exists() else old.stat().st_ctime
            if old != root and now - made > 6 * 3600:
                shutil.rmtree(old, ignore_errors=True)
        except OSError:
            pass
    return root
