"""One complexity score for every row: the length of everything it runs.

"Bits told" (harness/metadata.py) charges numbers: literals, parameters, fits.  That
made borrowing free: a row that imports general relativity's module pays for no
number, because general relativity has none, and a patchwork of such imports sat
up and to the left of the theories it was made of.  The description length closes
that door.  A row is charged for

    own        the source it runs, compressed (gzip or xz, whichever is shorter).  Python is taken in canonical form
               (comments and docstrings removed, so that length measures content and not
               style); every other language as written.  A build recipe and any program
               text in the manifest's command are source too.
    borrowed   the same for every file of another row that it is granted
    sdk        the same for the physics helpers of the SDK it names (geodesics of a
               metric, distances of an expansion law): shared by many rows, charged to each
    opaque     any file that is not readable source, 8 bits per compressed byte
    parameters its declared parameter values, their names and declared charges (metadata.py)

The charge and the run are one list.  harness/staging.py writes that list of files, in
that form, into a stage; the sandbox lets the row read the stage and nothing else of the
repository.  What is not charged is not there: a comment cannot carry code, a lender's
other modules cannot be opened, a helper imported under a computed name is not found.

in bits (8 per compressed byte).  A union of theories therefore costs what its parts
cost, and only a row whose one core answers many packs is cheap for what it covers.
imported_share is the borrowed part of own + borrowed.

It is a measure of this implementation, not of the theory in the abstract: a terse
programmer looks more elegant than a verbose one.  Canonical form and compression take
out most of that; what is left is the same for every row written in this repository.
"""
import gzip
import lzma

from . import metadata, staging

SDK_PHYSICS = staging.SDK_PHYSICS
canonical_source = staging._canonical          # (path, bytes) -> charged text; kept under its old name for callers


def _packed(data):
    """Compressed size in bytes under the better of two general compressors, so that a row gains nothing by carrying its
    source already packed by the stronger one."""
    return min(len(gzip.compress(data, 9)), len(lzma.compress(data, preset=6)))


def _bits(texts):
    return 8.0 * _packed("\n".join(texts).encode("utf-8")) if texts else 0.0


def _bits_opaque(data):
    return 8.0 * _packed(data)


def command_text(manifest):
    """Program text carried in the manifest itself: every argument of the command (and of a build command), beyond the
    first, that is not the name of a file of the row.  (Short arguments too: a program cut into eight-character
    pieces is still a program.  A switch costs its sixteen bits.)"""
    from pathlib import Path
    directory = Path(manifest["directory"])
    found = []
    for command in (manifest.get("command"), (manifest.get("build") or {}).get("command")):
        if not command:
            continue
        arguments = command if isinstance(command, list) else str(command).split()
        for argument in arguments[1:]:
            argument = str(argument)
            if len(argument) > 200 or "\n" in argument or not (directory / argument).exists():
                found.append(argument)
    return found


def command_bits(manifest):
    """8 bits a character of command_text: 'python3 main.py' costs nothing, 'python3 -c <program>' costs the program."""
    return 8.0 * sum(len(argument) for argument in command_text(manifest))


def description(manifest):
    """The description length of a row, by component, in bits: of exactly the files its stage holds."""
    from pathlib import Path
    from . import paths
    found = staging.plan(manifest)
    opaque = 0.0

    def take(files):
        nonlocal opaque
        texts = []
        # The names of the files are in the stage too, and can carry text (a program spelled in the names of empty
        # files, read back with a directory listing): they are charged with the contents.
        names = "\n".join(relative for relative, _ in files)
        if names:
            texts.append(names)
        for _, path in files:
            text = staging.canonical(path)
            if text is None:
                opaque += _bits_opaque(Path(path).read_bytes())
            else:
                texts.append(text)
        return texts

    own = take(found["own"])
    # The names of the declared parameters reach the row with their values.  They are compressed with the row's own
    # source: a name the source uses costs next to nothing twice, a name that carries a table costs its entropy.
    labels = sorted(str(parameter.get("name", "")) for parameter in manifest.get("parameters", []))
    if labels:
        own.append("\n".join(labels))
    borrowed = take([item for _, files in sorted(found["borrowed"].items()) for item in files])
    sdk = take([(name, paths.SDK / "python" / name) for name in found["sdk"] if (paths.SDK / "python" / name).is_file()])
    if sdk:
        sdk = sdk[1:]                                                # the SDK's own file names are the same for every row
    measured = metadata.analyse(manifest)
    parts = {
        "own_bits": _bits(own) + command_bits(manifest), "borrowed_bits": _bits(borrowed), "sdk_bits": _bits(sdk), "opaque_bits": opaque,
        "parameter_bits": measured["parameter_bits"], "charge_bits": measured["declared_charge_bits"],
    }
    parts["description_bits"] = sum(parts.values())
    code = parts["own_bits"] + parts["borrowed_bits"]
    parts["imported_share"] = parts["borrowed_bits"] / code if code > 0 else 0.0
    parts["files_own"], parts["files_borrowed"], parts["sdk_modules"] = len(own), len(borrowed), list(found["sdk"])
    parts["lenders_whole"] = list(found["whole"])
    return parts
