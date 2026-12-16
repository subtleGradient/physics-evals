"""One complexity score for every row: the length of everything it runs.

"Bits told" (harness/metadata.py) charges numbers: literals, parameters, fits.  That
made borrowing free: a row that imports general relativity's module pays for no
number, because general relativity has none, and a patchwork of such imports sat
up and to the left of the theories it was made of.  The description length closes
that door.  A row is charged for

    own        the source it runs, in canonical form (comments, docstrings and layout
               removed, so that length measures content and not style), gzip-compressed
    borrowed   the same for every file it borrows from another row, in full
    sdk        the same for the physics helpers of the SDK it imports (geodesics of a
               metric, distances of an expansion law): shared by many rows, charged to each
    opaque     any file that is not readable source, 8 bits per compressed byte
    parameters its declared parameter values and declared charges, as in metadata.py

in bits (8 per compressed byte).  A union of theories therefore costs what its parts
cost, and only a row whose one core answers many packs is cheap for what it covers.
imported_share is the borrowed part of own + borrowed.

It is a measure of this implementation, not of the theory in the abstract: a terse
programmer looks more elegant than a verbose one.  Canonical form and compression take
out most of that; what is left is the same for every row written in this repository.
"""
import ast
import gzip
import re

from . import metadata, paths

SDK_PHYSICS = {
    "pe_gravity": ("pe_gravity.py", "pe_geodesics.py"),
    "pe_geodesics": ("pe_geodesics.py",),
    "pe_cosmology": ("pe_cosmology.py",),
    "pe_lensing": ("pe_lensing.py",),
}


def canonical_source(path, data):
    """Source text with comments, docstrings and layout removed."""
    text = data.decode("utf-8", "replace")
    if path.suffix == ".py":
        try:
            tree = ast.parse(text)
        except SyntaxError:
            tree = None
        if tree is not None:
            for node in ast.walk(tree):
                body = getattr(node, "body", None)
                if (isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and body
                        and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant)
                        and isinstance(body[0].value.value, str)):
                    node.body = body[1:] or [ast.Pass()]
            return ast.unparse(tree)
    if metadata.SOURCE_EXTENSIONS.get(path.suffix) == "data":
        return text
    return "\n".join(line.strip() for line in metadata.LINE_COMMENT.sub("", text).splitlines() if line.strip())


def _bits(texts):
    return 8.0 * len(gzip.compress("\n".join(texts).encode("utf-8"), 9)) if texts else 0.0


def description(manifest):
    """The description length of a row, by component, in bits."""
    from .theory import borrowed_files
    own, borrowed, opaque = [], [], 0.0

    def take(path, into):
        nonlocal opaque
        data = path.read_bytes()
        if metadata.SOURCE_EXTENSIONS.get(path.suffix) is None:
            opaque += 8.0 * len(gzip.compress(data, 9))
        else:
            into.append(canonical_source(path, data))

    for path, _ in metadata.runtime_files(manifest):
        take(path, own)
    # What is borrowed: the files the manifest lists; failing that, the files the row's own source names in its
    # borrow("lender", "modules/x.py") calls; failing that, everything the lender runs.  (A row that declares a lender
    # by bare name and calls two of its modules is charged for the two, as a row that lists the two is.)
    pattern = r"""borrow\(\s*['"]([^'"]+)['"]\s*,\s*['"]([^'"]+)['"]"""

    def gather(called):
        texts, heavy = [], 0.0
        for other in manifest.get("borrows", []):
            try:
                entries = borrowed_files(manifest, other)
                if not (manifest.get("_borrowed_files") or {}).get(other) and called.get(other):
                    lender_directory = paths.THEORIES / other
                    narrowed = [lender_directory / relative for relative in sorted(called[other]) if (lender_directory / relative).is_file()]
                    entries = narrowed or entries
            except Exception:
                continue
            for entry in entries:
                for path in ([entry] if entry.is_file() else sorted(entry.rglob("*"))):
                    if path.is_file() and "__pycache__" not in path.parts:
                        data = path.read_bytes()
                        if metadata.SOURCE_EXTENSIONS.get(path.suffix) is None:
                            heavy += 8.0 * len(gzip.compress(data, 9))
                        else:
                            texts.append(canonical_source(path, data))
        return texts, heavy

    def calls(texts):
        found = {}
        for lender, relative in re.findall(pattern, "\n".join(texts)):
            found.setdefault(lender, set()).add(relative)
        return found

    # A borrowed module may itself call borrow() on a third row (a variant of a variant): follow the calls to a fixed
    # point, so that the chain is charged for the files it runs and not for everything its lenders could run.
    called = calls(own)
    for _ in range(4):
        borrowed, heavy = gather(called)
        wider = calls(own + borrowed)
        if wider == called:
            break
        called = wider
    opaque += heavy
    used = set()
    for text in own + borrowed:
        for name, files in SDK_PHYSICS.items():
            if re.search(r"\b" + name + r"\b", text):
                used.update(files)
    sdk = []
    for name in sorted(used):
        path = paths.ROOT / "sdk" / "python" / name
        if path.is_file():
            sdk.append(canonical_source(path, path.read_bytes()))
    measured = metadata.analyse(manifest)
    parts = {
        "own_bits": _bits(own), "borrowed_bits": _bits(borrowed), "sdk_bits": _bits(sdk), "opaque_bits": opaque,
        "parameter_bits": measured["parameter_bits"], "charge_bits": measured["declared_charge_bits"],
    }
    parts["description_bits"] = sum(parts.values())
    code = parts["own_bits"] + parts["borrowed_bits"]
    parts["imported_share"] = parts["borrowed_bits"] / code if code > 0 else 0.0
    parts["files_own"], parts["files_borrowed"], parts["sdk_modules"] = len(own), len(borrowed), sorted(used)
    return parts
