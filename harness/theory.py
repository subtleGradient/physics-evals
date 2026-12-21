"""Loading theories and talking to them.

A theory is a directory  theories/<name>/  with

  theory.yaml          name, version, command, constants consumed, parameters
  observables.d/*.yaml optional fragments merged into theory.yaml (so that
                       several people can extend one theory without conflicts)
  anything else        the implementation, in any language

The harness starts 'command' with the theory directory as working directory,
inside a sandbox (Landlock on Linux, Seatbelt on macOS) that can read the language
runtime, the SDK and the theory's stage, and nothing else: not data/, not evals/, not the network.
It then speaks JSON lines over stdin/stdout (docs/PROTOCOL.md).
"""
import json
import os
import selectors
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import yaml

from . import PROTOCOL_VERSION, constants, paths


class TheoryError(Exception):
    pass


def discover(include_fixtures=True, valid_only=True):
    """Names of the theories.  A theory whose manifest does not load is reported and skipped,
    so that one half-written theory cannot stop everybody else's run."""
    names = sorted(path.parent.name for path in paths.THEORIES.glob("*/theory.yaml") if not path.parent.name.startswith("_tmp_"))
    names = [name for name in names if include_fixtures or not name.startswith("_")]
    if not valid_only:
        return names
    good, manifests = [], []
    for name in names:
        try:
            manifests.append(load_manifest(name))
            good.append(name)
        except Exception as error:
            import sys
            print(f"warning: skipping theory {name}: {error}", file=sys.stderr)
    _warn_bolt_ons(manifests)
    return good


# ---------------------------------------------------------------------------------------------------------------
# tags, scope, extends (docs/TAGS.md, docs/DECOMPOSITION.md)
#
# There is no single reference row.  The rows tagged 'blessed' (today's consensus, each within its own domain) are
# the reference set: an answer identical to any of theirs is not another row's own, and an eval some blessed row
# passes firmly is not one a row can add.  harness/scoreboard.py reads every row against that set.

STANDING_TAGS = ("blessed", "superseded", "research", "fringe", "engineering", "fixture")
BLESSED = "blessed"
# Kinds retired by turn 5.  A manifest that still declares one loads, with a warning, as kind 'established'; a row of
# the old kind 'status-quo-part' with no tags yet is read as tagged 'blessed', so that the board keeps its reference set
# while the rows are being retagged.  The old combined row ('status-quo') is never blessed by default.
RETIRED_KINDS = {"status-quo": "established", "status-quo-part": "established"}
_DEFAULT_VOCABULARY = ({"blessed", "superseded", "research", "fringe", "built-here", "engineering", "fixture"},
                       ("domain:", "era:", "extends:"))
_VOCABULARY = None
_WARNED = set()


def warn(name, message):
    """A load-time warning about a row ('*': about several): printed once per process, never fatal."""
    import sys
    if (name, message) in _WARNED:
        return
    _WARNED.add((name, message))
    print(f"warning: {'theories' if name == '*' else 'theory ' + name}: {message}", file=sys.stderr)


def tag_vocabulary():
    """(plain tags, tag prefixes) as docs/TAGS.md lists them: every backquoted tag in the first column of its table, a
    tag written `prefix:<...>` giving a prefix.  The built-in list stands in when the file is missing."""
    global _VOCABULARY
    if _VOCABULARY is None:
        import re
        plain, prefixes = set(), set()
        path = paths.ROOT / "docs" / "TAGS.md"
        try:
            for line in path.read_text(encoding="utf-8").splitlines():
                match = re.match(r"\|\s*`([^`]+)`\s*\|", line)
                if not match:
                    continue
                tag = match.group(1)
                if "<" in tag:
                    prefixes.add(tag.split("<", 1)[0])
                else:
                    plain.add(tag)
        except OSError:
            pass
        _VOCABULARY = (plain, tuple(sorted(prefixes))) if plain else _DEFAULT_VOCABULARY
    return _VOCABULARY


def _names(value, name, key):
    """A row name or a list of them (extends:), or a list of strings (tags:, scope:), as a list."""
    if value is None:
        return []
    if isinstance(value, str):
        value = [value]
    if not isinstance(value, list) or not all(isinstance(item, str) and item.strip() for item in value):
        raise TheoryError(f"{name}: '{key}' must be a string or a list of strings")
    return [item.strip() for item in value]


def _read_tags(manifest, name):
    """Validate tags:, scope: and extends:, retire the old kinds, and write the derived 'extends:<row>' tags."""
    kind = manifest.get("kind")
    declared = "tags" in manifest
    tags = _names(manifest.get("tags"), name, "tags")
    if kind in RETIRED_KINDS:
        if kind == "status-quo-part" and not declared:
            tags = [BLESSED]
        manifest["kind"] = RETIRED_KINDS[kind]
        manifest["retired_kind"] = kind
    plain, prefixes = tag_vocabulary()
    for tag in tags:
        if tag not in plain and not any(tag.startswith(prefix) and len(tag) > len(prefix) for prefix in prefixes):
            raise TheoryError(f"{name}: unknown tag {tag!r} (the vocabulary is in docs/TAGS.md)")
        if tag.startswith("extends:"):
            raise TheoryError(f"{name}: the tag {tag!r} is written by the harness; declare 'extends: <row>' instead")
    standing = [tag for tag in tags if tag in STANDING_TAGS]
    if declared and len(standing) != 1:
        raise TheoryError(f"{name}: tags must hold exactly one standing tag of {', '.join(STANDING_TAGS)}; it has "
                          + (", ".join(standing) if standing else "none"))
    manifest["untagged"] = not declared
    if len(set(tags)) != len(tags):
        raise TheoryError(f"{name}: a tag is listed twice")
    extends = _names(manifest.get("extends"), name, "extends")
    for other in extends:
        if other == name:
            raise TheoryError(f"{name}: a row cannot extend itself")
        if not (paths.THEORIES / other / "theory.yaml").exists():
            raise TheoryError(f"{name}: extends unknown theory {other}")
    manifest["extends"] = extends
    manifest["scope"] = _names(manifest.get("scope"), name, "scope")
    manifest["tags"] = tags + [f"extends:{other}" for other in extends]
    manifest["standing"] = standing[0] if standing else None
    manifest["blessed"] = BLESSED in tags
    if "built-here" in tags:
        manifest["built_here"] = True


def is_fixture(manifest):
    """A harness control, not a theory: its name starts with '_', or its kind or tag says so."""
    return str(manifest.get("name", "")).startswith("_") or manifest.get("kind") == "fixture" or "fixture" in (manifest.get("tags") or [])


def bolt_ons(manifest):
    """The rows this row borrows code from without extending them: what docs/DECOMPOSITION.md calls a bolt-on.  A row
    may borrow only from a row it declares in 'extends:'.  Fixtures are exempt (a control borrows to test the harness:
    _cheat_borrow_oracle)."""
    if is_fixture(manifest):
        return []
    return [other for other in manifest.get("borrows", []) if other not in manifest.get("extends", [])]


def _warn_bolt_ons(manifests):
    """Load-time warnings, one line each, never fatal (the rows are being fixed while this runs): every row that borrows
    from a row it does not extend, every row that still declares a retired kind, the rows that declare no tags yet.
    Returns {row: [lenders it does not extend]}."""
    offenders = {manifest["name"]: bolt_ons(manifest) for manifest in manifests}
    offenders = {name: found for name, found in offenders.items() if found}
    if offenders:
        listed = "; ".join(f"{name} <- {', '.join(lenders)}" for name, lenders in sorted(offenders.items()))
        warn("*", f"{len(offenders)} rows borrow from rows they do not extend (docs/DECOMPOSITION.md, no bolt-ons): {listed}")
    retired = sorted(f"{manifest['name']} ({manifest['retired_kind']})" for manifest in manifests if manifest.get("retired_kind"))
    if retired:
        warn("*", f"{len(retired)} rows declare a retired kind, read as 'established' (an untagged 'status-quo-part' as tagged "
                  f"'blessed'): {', '.join(retired)}")
    untagged = sorted(manifest["name"] for manifest in manifests if manifest.get("untagged"))
    if untagged:
        shown = ", ".join(untagged[:12]) + (f" and {len(untagged) - 12} more" if len(untagged) > 12 else "")
        warn("*", f"{len(untagged)} rows declare no tags (docs/TAGS.md; they load, but every row is to have exactly one standing tag): {shown}")
    return offenders


def blessed_names(names=None):
    """The rows tagged 'blessed': the reference set every row is read against."""
    found = []
    for name in (theory_names() if names is None else names):
        try:
            if load_manifest(name).get("blessed"):
                found.append(name)
        except Exception:
            continue
    return sorted(found)


def theory_names():
    return sorted(path.parent.name for path in paths.THEORIES.glob("*/theory.yaml") if not path.parent.name.startswith("_tmp_"))


def _merge_borrows(manifest, declared):
    """Record what a theory borrows.

    'borrows' is a list of theory names (all their run-time files) or a mapping
    {theory: [relative paths]} (those files only).  The narrower form is
    better: the borrower can read, and is charged for, only what it names.
    """
    files = manifest.setdefault("_borrowed_files", {})
    if not declared:
        return
    items = declared.items() if isinstance(declared, dict) else [(name, None) for name in declared]
    for other, wanted in items:
        if wanted is None:
            files.setdefault(other, None)          # a bare name: everything, unless files are named elsewhere
        else:
            files[other] = sorted(set(files.get(other) or []) | set(wanted))


def borrowed_files(manifest, other):
    """Paths of the lender's run-time files that this theory may read."""
    wanted = (manifest.get("_borrowed_files") or {}).get(other)
    lender = load_manifest(other)
    entries = runtime_entries(lender)
    if not wanted:
        return entries
    directory = Path(lender["directory"])
    allowed = []
    for relative in wanted:
        path = (directory / relative).resolve()
        if any(path == entry or entry in path.parents for entry in entries) and path.exists():
            allowed.append(path)
        else:
            raise TheoryError(f"{manifest['name']}: cannot borrow {relative} from {other}: not one of its run-time files")
    return allowed


def load_manifest(name):
    directory = paths.THEORIES / name
    path = directory / "theory.yaml"
    if not path.exists():
        raise TheoryError(f"no such theory: {name}")
    manifest = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    manifest.setdefault("constants", [])
    manifest.setdefault("parameters", [])
    manifest["charges"] = list(manifest.get("charges") or [])
    manifest.setdefault("observables", {})
    for fragment in sorted((directory / "observables.d").glob("*.yaml")):
        extra = yaml.safe_load(fragment.read_text(encoding="utf-8")) or {}
        for constant in extra.get("constants", []):
            if constant not in manifest["constants"]:
                manifest["constants"].append(constant)
        manifest["parameters"].extend(extra.get("parameters", []))
        for observable, entry in (extra.get("observables") or {}).items():
            if observable in manifest["observables"]:
                raise TheoryError(f"{name}: observable {observable} declared twice ({fragment.name})")
            manifest["observables"][observable] = entry
        _merge_borrows(manifest, extra.get("borrows"))
        manifest.setdefault("charges", [])
        manifest["charges"] += list(extra.get("charges") or [])
    for key in ("name", "version", "command", "summary"):
        if key not in manifest:
            raise TheoryError(f"{name}/theory.yaml lacks '{key}'")
    if manifest["name"] != name:
        raise TheoryError(f"{name}/theory.yaml declares name {manifest['name']!r}")
    _read_tags(manifest, name)
    seen = set()
    for parameter in manifest["parameters"]:
        if "name" not in parameter or "status" not in parameter:
            raise TheoryError(f"{name}: every parameter needs name and status")
        if parameter["status"] not in ("fitted", "postulated", "measured", "derived"):
            raise TheoryError(f"{name}: parameter {parameter['name']}: status must be fitted, postulated, measured or derived")
        if parameter["name"] in seen:
            raise TheoryError(f"{name}: parameter {parameter['name']} declared twice")
        seen.add(parameter["name"])
    for observable, entry in manifest["observables"].items():
        if (entry or {}).get("status") not in ("derived", "postulated", "fitted", "lookup", "noise"):
            raise TheoryError(f"{name}: observable {observable}: status must be derived, postulated, fitted, lookup or noise")
    if manifest.get("receives_priors") and not name.startswith("_"):
        raise TheoryError(f"{name}: only fixtures (names starting with '_') may receive the evals' priors")
    if "sandbox_read" in manifest:
        raise TheoryError(f"{name}: 'sandbox_read' is not supported; a theory reads its own run-time files and declared borrows only")
    top = manifest.pop("borrows", None)
    files = manifest.pop("_borrowed_files", {})
    manifest["_borrowed_files"] = files
    _merge_borrows(manifest, top)
    for observable, entry in manifest["observables"].items():
        borrowed = entry.get("borrows") or []
        _merge_borrows(manifest, [borrowed] if isinstance(borrowed, str) else borrowed)
    manifest["borrows"] = sorted(manifest["_borrowed_files"])
    for other in manifest["borrows"]:
        if not (paths.THEORIES / other / "theory.yaml").exists():
            raise TheoryError(f"{name}: borrows from unknown theory {other}")
    manifest["directory"] = str(directory)
    return manifest


# What a sandboxed theory may read of the system: programs and libraries, not documents.  /usr is not granted whole:
# /usr/share holds, on an ordinary installation, CODATA constants and a nuclear mass table as plain text (TeX Live's
# lua-physical and nucleardata packages; found by the second reviewer of session 3, who had a row with no declared
# constant return G and 3,438 nuclear masses).  tests/test_harness.py keeps those two paths as files that must not open.
RUNTIME_READ = ["/usr/bin", "/usr/sbin", "/usr/lib", "/usr/lib32", "/usr/lib64", "/usr/libexec", "/usr/local/bin", "/usr/local/lib",
                "/usr/share/zoneinfo", "/lib", "/lib64", "/bin", "/sbin", "/etc/ld.so.cache", "/etc/ld.so.conf", "/etc/ld.so.conf.d",
                "/etc/localtime", "/etc/python3", "/etc/python3.12", "/etc/ssl", "/etc/alternatives", "/etc/passwd", "/etc/nsswitch.conf",
                "/proc/self", "/proc/cpuinfo", "/proc/meminfo", "/sys/devices/system/cpu", "/dev/null", "/dev/urandom", "/dev/stdin", "/dev/fd"]

# Parts of the language runtime that carry measured physical constants or fitted cosmological
# parameters.  A theory that could import them would consume constants without declaring them
# (and could "predict" the fine-structure constant by reading it).  The sandbox therefore runs in a
# private mount namespace in which each of these is hidden behind a stub.
CONSTANT_LIBRARIES = {"scipy/constants": "scipy_constants", "astropy": "empty", "astropy_iers_data": "empty",
                      "sympy/physics": "empty", "periodictable": "empty", "pint": "empty", "iapws": "empty",
                      "CoolProp": "empty", "xraylib": "empty"}   # fluid and X-ray property tables: measured data

_MASK_CACHE = None


def mask_command():
    """argv prefix that hides CONSTANT_LIBRARIES in a private mount namespace; [] where that is not possible."""
    global _MASK_CACHE
    if _MASK_CACHE is None:
        import shutil
        import site
        import sysconfig
        unshare = shutil.which("unshare")
        works = bool(unshare) and subprocess.run([unshare, "-Urm", "true"], capture_output=True).returncode == 0
        if not works:
            _MASK_CACHE = []
        else:
            roots = {os.path.realpath(path) for path in site.getsitepackages() + [sysconfig.get_paths()["purelib"]]
                     + ["/usr/lib/python3/dist-packages", "/usr/local/lib/python3.12/dist-packages"] if os.path.isdir(path)}
            mounts = [(str(paths.SDK / "stubs" / stub), os.path.join(root, name))
                      for root in sorted(roots) for name, stub in CONSTANT_LIBRARIES.items()
                      if os.path.isdir(os.path.join(root, name))]
            script = "".join(f"mount --bind '{source}' '{target}' && " for source, target in mounts) + 'exec "$@"'
            _MASK_CACHE = [unshare, "-Urm", "sh", "-c", script, "sh"]
    return list(_MASK_CACHE)


# Entries of a theory directory that are not part of the running theory: notes, tests, manifests,
# build recipes.  The sandbox does not let the theory read them and the scoreboard does not charge them.
# Markdown files (NOT_RUNTIME_SUFFIXES), at any depth, are notes too: prose for people and agents, not code.  If a
# row is ever caught hiding answers in Markdown, tighten this rule.
NOT_RUNTIME_SUFFIXES = {".md"}
NOT_RUNTIME = {"derivations", "tests", "docs", "__pycache__", "README.md", "theory.yaml", "observables.d",
               "lakefile.toml", "lakefile.lean", "lake-manifest.json", "lean-toolchain", "Cargo.toml", "Cargo.lock", "Makefile"}


def runtime_entries(manifest):
    """Files and directories of a theory that exist for it at run time.

    Everything in its directory except NOT_RUNTIME and hidden entries, plus a
    declared build product.  One rule serves two purposes: the sandbox lets
    the theory read exactly these, and harness/metadata.py charges exactly
    these.  What a theory can read, it pays for.
    """
    directory = Path(manifest["directory"])
    entries = [path for path in sorted(directory.iterdir())
               if path.name not in NOT_RUNTIME and not path.name.startswith(".") and not path.is_symlink()
               and not (path.is_file() and path.suffix.lower() in NOT_RUNTIME_SUFFIXES)]
    return entries


def is_runtime_file(path):
    """A file inside a run-time directory that is part of the running theory (not a note, cache or link)."""
    return (path.is_file() and "__pycache__" not in path.parts and not path.is_symlink()
            and path.suffix.lower() not in NOT_RUNTIME_SUFFIXES)


def build_home(manifest):
    """Where the harness keeps what a build step made from this state of the row's files: a directory named by a
    digest of the files the build may read (the run-time files and the recipe), the command and the product's name.
    Only the harness writes there.  A product lying in the row's own directory is never used: nobody can say what
    it was built from."""
    import hashlib
    from . import staging
    build = manifest["build"]
    directory = Path(manifest["directory"])
    digest = hashlib.sha1(("build-1|" + json.dumps(build, sort_keys=True)).encode())
    sources = _build_sources(manifest)
    for path in sources:
        digest.update(path.relative_to(directory).as_posix().encode() + b"|" + hashlib.sha1(path.read_bytes()).digest())
    if any(path.suffix == ".bend" for path in sources):
        for path in bend_sdk_files():                                # the SDK and its libraries are compiled into the product
            relative = path.relative_to(paths.SDK / "bend").as_posix()
            digest.update(b"sdk/bend/" + relative.encode() + b"|" + hashlib.sha1(path.read_bytes()).digest())
    return paths.CACHE / "build" / manifest["name"] / digest.hexdigest()[:20]


def _build_sources(manifest):
    from . import staging
    directory = Path(manifest["directory"])
    sources = [path for entry in runtime_entries(manifest) for path in ([entry] if entry.is_file() else sorted(entry.rglob("*")))
               if is_runtime_file(path)]
    return sources + [directory / name for name in staging.RECIPES if (directory / name).is_file()]


def build_product(manifest):
    build = manifest.get("build")
    return build_home(manifest) / build["creates"] if build else None


def _landrun_prefix(read, write, environment_keys):
    landrun = paths.landrun_binary()
    if landrun is None:
        return None
    argv = [landrun, "--ignore-missing"]
    for path in read:
        argv += ["--rox", str(path)]
    for path in write:
        argv += ["--rwx", str(path)]
    for key in environment_keys:
        argv += ["--env", key]
    return argv + ["--"]


# ---------------------------------------------------------------------------------------------------------------
# macOS: Seatbelt (sandbox-exec) with a profile generated per run.
#
# Landlock does not exist on macOS.  The kernel's own sandbox (the one App Sandbox is built on) does, and
# /usr/bin/sandbox-exec applies a profile in its Scheme-like language (SBPL) to a process and everything it starts.
# The profile denies everything by default and then allows: reading the stage, the interpreter, the system's
# libraries and frameworks; writing the run's scratch directory; nothing on the network.  File metadata (stat) is
# allowed only on what may be read and on the directories above it, so that neither the existence nor the size nor
# the time stamp of a file in the repository can be read (reviewer's trick b12 carried numbers as time stamps).
# The libraries of measured constants (CONSTANT_LIBRARIES) are denied by name inside every site directory, and a
# harness-provided sitecustomize (sdk/stubs/seatbelt) answers 'import scipy.constants' with the same stub as Linux.
# ---------------------------------------------------------------------------------------------------------------
SANDBOX_EXEC = "/usr/bin/sandbox-exec"
SEATBELT_READ = ["/usr/lib", "/usr/bin", "/bin", "/usr/libexec/rosetta", "/System/Library/Frameworks", "/System/Library/PrivateFrameworks",
                 "/System/Library/dyld", "/System/Volumes/Preboot/Cryptexes", "/private/var/db/dyld", "/private/var/db/timezone",
                 "/usr/share/zoneinfo", "/private/etc/localtime", "/private/etc/ssl", "/dev/null", "/dev/urandom", "/dev/random", "/dev/zero",
                 # a process's own open descriptors (a runtime without a stdin handle opens /dev/stdin: Bend)
                 "/dev/stdin", "/dev/fd"]
SEATBELT_WRITE = ["/dev/null"]
_BACKEND = []


def sandbox_backend():
    """'landlock' (Linux, landrun), 'seatbelt' (macOS, sandbox-exec) or None (no sandbox: every cell is flagged)."""
    if not _BACKEND:
        import sys
        backend = None
        if sys.platform == "darwin":
            if os.access(SANDBOX_EXEC, os.X_OK):
                try:
                    probe = subprocess.run([SANDBOX_EXEC, "-p", _seatbelt_profile([], []), "/usr/bin/true"],
                                           capture_output=True, timeout=20)
                    backend = "seatbelt" if probe.returncode == 0 else None
                except (OSError, subprocess.TimeoutExpired):
                    backend = None
        elif paths.landrun_binary() is not None:
            backend = "landlock"
        _BACKEND.append(backend)
    return _BACKEND[0]


def _sbpl(text):
    return '"' + str(text).replace("\\", "\\\\").replace('"', '\\"') + '"'


def _link_chain(path, links):
    """The real path of 'path', adding to 'links' every symbolic link met on the way (each is a path the process will
    stat while the kernel follows it: /tmp, /var, a venv's bin/python, uv's cpython-3.12 alias)."""
    current = "/"
    pending = list(Path(os.path.abspath(path)).parts[1:])
    hops = 0
    while pending:
        part = pending.pop(0)
        candidate = os.path.join(current, part)
        if os.path.islink(candidate) and hops < 40:
            hops += 1
            links.add(candidate)
            target = os.readlink(candidate)
            target = target if os.path.isabs(target) else os.path.join(current, target)
            pending = list(Path(os.path.normpath(target)).parts[1:]) + pending
            current = "/"
        else:
            current = candidate
    return current


def python_roots(command=None, environment=None):
    """Directories of the Python a row runs: the harness's own (prefix, base prefix, site directories) and, when the
    row's command names an interpreter, that interpreter's installation (the parent of its bin directory, before and
    after symbolic links)."""
    import site
    import sys
    import sysconfig
    roots = {sys.prefix, sys.base_prefix, sysconfig.get_paths()["stdlib"]} | set(site.getsitepackages())
    if command:
        found = shutil.which(command[0], path=(environment or os.environ).get("PATH"))
        if found and not found.startswith(("/usr/bin/", "/bin/")):
            roots.add(os.path.dirname(os.path.dirname(os.path.abspath(found))))
            roots.add(os.path.dirname(os.path.dirname(os.path.realpath(found))))
    return sorted(root for root in roots if root and os.path.isdir(root))


def site_directories(roots):
    found = set()
    for root in roots:
        for pattern in ("lib/python3*/site-packages", "lib/python3*/dist-packages", "site-packages"):
            found.update(str(path) for path in Path(root).glob(pattern) if path.is_dir())
    return sorted(found)


def _seatbelt_profile(read, write, deny=()):
    """The SBPL text: deny by default; read 'read', write 'write', never read 'deny'; no network."""
    links, real_read, real_write = set(), set(), set()
    for path in read:
        if os.path.exists(path):
            real_read.add(_link_chain(path, links))
    for path in write:
        if os.path.exists(path):
            real_write.add(_link_chain(path, links))
    ancestors = {"/"}
    for path in real_read | real_write | links:
        parent = os.path.dirname(path)
        while parent and parent != "/":
            ancestors.add(parent)
            parent = os.path.dirname(parent)
    real_deny = {os.path.realpath(path) for path in deny if os.path.exists(path)}
    lines = ["(version 1)", "(deny default)",
             "(allow process-fork)", "(allow process-exec)", "(allow signal (target same-sandbox))",
             "(allow sysctl-read)", "(allow ipc-posix-sem)",
             # dyld reads the root directory itself when it starts a program
             '(allow file-read* (literal "/"))']
    if ancestors or links:
        lines.append("(allow file-read-metadata " + " ".join(f"(literal {_sbpl(path)})" for path in sorted(ancestors | links)) + ")")
    if real_read:
        lines.append("(allow file-read* " + " ".join(f"(subpath {_sbpl(path)})" for path in sorted(real_read)) + ")")
    if real_write:
        lines.append("(allow file-read* file-write* " + " ".join(f"(subpath {_sbpl(path)})" for path in sorted(real_write)) + ")")
    lines.append("(allow file-write-data " + " ".join(f"(literal {_sbpl(path)})" for path in SEATBELT_WRITE) + ")")
    if real_deny:
        # Later rules win: these hold even inside a site directory that is readable as a whole.
        lines.append("(deny file-read* " + " ".join(f"(subpath {_sbpl(path)})" for path in sorted(real_deny)) + ")")
    return "\n".join(lines) + "\n"


def _seatbelt_prefix(read, write, command=None, environment=None, mask=True):
    roots = python_roots(command, environment)
    deny = []
    if mask:
        for directory in site_directories(roots):
            deny += [os.path.join(directory, name) for name in CONSTANT_LIBRARIES]
    executable = shutil.which(command[0], path=(environment or os.environ).get("PATH")) if command else None
    programs = [executable] if executable else []                  # its symbolic links are followed, so they are listed
    profile = _seatbelt_profile(list(SEATBELT_READ) + roots + programs + [str(path) for path in read], [str(path) for path in write], deny)
    return [SANDBOX_EXEC, "-p", profile]


def confined_environment(environment, keys=None):
    """What a sandboxed process is started with.  landrun passes on only the named keys; sandbox-exec passes on
    everything, so the harness does the filtering for it."""
    keys = ENVIRONMENT_KEYS if keys is None else keys
    if sandbox_backend() != "seatbelt":
        return environment
    kept = {key: environment[key] for key in keys if key in environment}
    if "PYTHONPATH" in kept:
        kept["PYTHONPATH"] = os.pathsep.join([kept["PYTHONPATH"], str(paths.SDK / "stubs" / "seatbelt")])
    return kept


ENVIRONMENT_KEYS = ("PATH", "HOME", "LANG", "PYTHONPATH", "TMPDIR", "PE_SDK", "PYTHONDONTWRITEBYTECODE",
                    "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MPLCONFIGDIR", "PE_THEORIES")


def sandbox_command(manifest, scratch, stage=None, environment=None):
    """argv prefix that confines the theory, or None when no sandbox is available.

    With a stage (harness/staging.py) the theory reads the stage and nothing of the repository: its own files in
    the form they are charged for, the granted files of its lenders, the SDK modules it names.  Without one (a row
    of kind 'engineering' run by hand inside the sandbox) it reads its directory and its lenders as they are.
    The backend is Landlock on Linux and Seatbelt on macOS (sandbox_backend)."""
    if stage is not None:
        allowed = [stage, paths.SDK / "stubs"]
    else:
        allowed = [paths.SDK] + runtime_entries(manifest)
        product = build_product(manifest)
        if product is not None:
            allowed.append(product)
        for other in manifest.get("borrows", []):
            allowed += borrowed_files(manifest, other)
    backend = sandbox_backend()
    if backend == "seatbelt":
        command = manifest.get("command")
        command = command if isinstance(command, list) else str(command or "").split()
        return _seatbelt_prefix(allowed, [scratch], command, environment)
    if backend == "landlock":
        prefix = _landrun_prefix(list(RUNTIME_READ) + allowed, [scratch], ENVIRONMENT_KEYS)
        return None if prefix is None else mask_command() + prefix
    return None


def toolchain_directories():
    """Compiler toolchains a build step may use: PE_TOOLCHAINS and those referenced under the uploads root."""
    extra = [entry for entry in os.environ.get("PE_TOOLCHAINS", "").split(os.pathsep) if entry]
    extra += [str(path) for path in sorted(paths.uploads_root().glob("01_lean-toolchain-*/lean-*/bin"))]
    return extra


BEND_SDK_DIRECTORY = "pe_sdk"          # where a Bend row's build finds sdk/bend: 'import ./pe_sdk/pe.bend as PE'


BEND_HUB = Path("lib") / "hub"        # under sdk/bend: the BendHub cache of the vendored libraries (harness/vendored.py)


def bend_sdk_files():
    """Every file of sdk/bend: the protocol module, the vendored libraries (lib/<name>/) and their hub cache (lib/hub/)."""
    root = paths.SDK / "bend"
    return sorted(path for path in root.rglob("*") if path.is_file() and not path.name.startswith(".")
                  and "__pycache__" not in path.parts)


_MACOS_COMPILER = []


def macos_compiler():
    """(bin directory, SDKROOT, read roots) of the C compiler of macOS's developer tools, or (None, None, []).

    /usr/bin/clang is a shim: xcrun reads /var/select, the Xcode licence, the system version and a cache, and may start
    xcodebuild, none of which works inside the build's sandbox.  So the harness asks xcrun once, outside, where the real
    clang and the SDK are, puts that clang first on the build's PATH and names the SDK in SDKROOT (which clang reads)."""
    import sys
    if not _MACOS_COMPILER:
        found = (None, None, [])
        if sys.platform == "darwin" and os.access("/usr/bin/xcrun", os.X_OK):
            try:
                clang = subprocess.run(["/usr/bin/xcrun", "-f", "clang"], capture_output=True, text=True, timeout=30).stdout.strip()
                sdk = subprocess.run(["/usr/bin/xcrun", "--show-sdk-path"], capture_output=True, text=True, timeout=30).stdout.strip()
            except (OSError, subprocess.TimeoutExpired):
                clang, sdk = "", ""
            if clang and os.access(clang, os.X_OK):
                roots = []
                for path in (clang, sdk):
                    if path and os.path.exists(path):
                        # the whole Xcode.app or CommandLineTools: the compiler's headers, libraries and linker live there
                        roots.append(path.split(".app/", 1)[0] + ".app" if ".app/" in path
                                     else "/Library/Developer/CommandLineTools" if path.startswith("/Library/Developer/CommandLineTools")
                                     else os.path.dirname(path))
                found = (os.path.dirname(clang), sdk if sdk and os.path.isdir(sdk) else None, sorted(set(roots)))
        _MACOS_COMPILER.append(found)
    return _MACOS_COMPILER[0]


def build_program(command, environment):
    """(argv, extra PATH entries, extra read roots) for a build command whose program is installed in a home of its
    own (bend in ~/.bend/bin, say): the program is found on PATH or, for bend, in ~/.bend/bin, and its installation
    (the parent of its bin directory, before and after symbolic links) is put on PATH and made readable."""
    program = command[0]
    found = shutil.which(program, path=environment.get("PATH"))
    if found is None and program == "bend":
        candidate = os.path.join(os.environ.get("BEND_HOME") or os.path.expanduser("~/.bend"), "bin", "bend")
        found = candidate if os.access(candidate, os.X_OK) else None
    if found is None or found.startswith(("/usr/bin/", "/bin/", "/usr/sbin/", "/sbin/")):
        return command, [], []
    bins = {os.path.dirname(os.path.abspath(found)), os.path.dirname(os.path.realpath(found))}
    return [found] + list(command[1:]), sorted(bins), sorted({os.path.dirname(directory) for directory in bins})


def ensure_built(manifest):
    """Run the theory's declared build step if its product is missing or older than its sources.

    theory.yaml:   build: {command: [lake, build], creates: .lake/build/bin/name}

    The build is sandboxed too, and it does not run in the theory's directory.  It runs in a copy that holds the
    theory's run-time files and its build recipe and nothing else (no derivations/, docs/, README, hidden entries):
    exactly what the row is charged for.  It can read the system and the toolchains, write only inside that copy,
    and reach neither data/, evals/, results/ nor the network.  So a build step can bake into the product neither
    answers nor anything the row keeps in a folder that is not charged.  The top-level directory of the product is
    then moved back into the theory's directory.  Interpreted theories need no build step.
    """
    build = manifest.get("build")
    if not build:
        return
    directory = Path(manifest["directory"])
    home = build_home(manifest)
    product = home / build["creates"]
    if product.exists():
        return
    sources = _build_sources(manifest)
    command = build["command"] if isinstance(build["command"], list) else build["command"].split()
    toolchains = toolchain_directories()
    environment = dict(os.environ, PATH=os.pathsep.join([os.environ.get("PATH", "")] + toolchains))
    command, program_bins, program_roots = build_program(command, environment)
    if program_bins:
        environment["PATH"] = os.pathsep.join(program_bins + [environment["PATH"]])
    bend = any(source.suffix == ".bend" for source in sources)
    if bend:
        # bend compiles through clang (C, then a native binary).  On macOS the sandbox needs the real clang (macos_compiler).
        compiler_bin, sdkroot, compiler_roots = macos_compiler()
        if compiler_bin:
            environment["PATH"] = os.pathsep.join([compiler_bin, environment["PATH"]])
            program_roots = program_roots + compiler_roots
        if sdkroot and "SDKROOT" not in environment:
            environment["SDKROOT"] = sdkroot
    home.parent.mkdir(parents=True, exist_ok=True)
    copy = home.parent / f".draft-{os.getpid()}-{int(time.time() * 1000) % 100000000}"
    try:
        with tempfile.TemporaryDirectory(prefix="pe-build-") as scratch:
            from . import staging
            for source in sources:
                target = copy / source.relative_to(directory)
                target.parent.mkdir(parents=True, exist_ok=True)
                if source.suffix in staging.CANONICAL_SUFFIXES and source.suffix != ".py":
                    # Built from the form it is charged for (comments removed), as Python is run from it.
                    target.write_text(staging.canonical(source), encoding="utf-8")
                else:
                    shutil.copy2(source, target)
            copy.mkdir(parents=True, exist_ok=True)
            if bend:
                # The protocol plumbing (sdk/bend) and the vendored libraries (sdk/bend/lib, harness/vendored.py) are the
                # harness's, like sdk/python/pe_theory.py and numpy, and are not charged.  A link of that name in the
                # row's directory (for local work) is not a run-time file and is not copied.  The libraries' BendHub
                # imports resolve from their vendored cache, given to bend as its own ($HOME/.bend/lib): the build has
                # no network.
                for path in bend_sdk_files():
                    relative = path.relative_to(paths.SDK / "bend")
                    if relative.parts[:2] == BEND_HUB.parts:
                        destination = Path(scratch) / ".bend" / "lib" / Path(*relative.parts[2:])
                    else:
                        destination = copy / BEND_SDK_DIRECTORY / relative
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(path, destination)
            (copy / build["creates"]).parent.mkdir(parents=True, exist_ok=True)   # a compiler need not make it
            # A toolchain manager (elan) finds its toolchains under its home, not under the scratch HOME.
            elan = os.environ.get("ELAN_HOME") or os.path.expanduser("~/.elan")
            if os.path.isdir(elan):
                environment["ELAN_HOME"] = elan
            environment.update({"HOME": scratch, "TMPDIR": scratch})
            toolchain_roots = [str(Path(entry).parent) for entry in toolchains] + ([elan] if os.path.isdir(elan) else []) \
                + program_roots
            keys = ("PATH", "HOME", "LANG", "TMPDIR", "ELAN_HOME", "SDKROOT")
            if sandbox_backend() == "seatbelt":
                prefix = _seatbelt_prefix(toolchain_roots + ["/usr/libexec", "/Library/Developer/CommandLineTools"], [copy, scratch],
                                          command, environment, mask=False)
                environment = {key: environment[key] for key in keys if key in environment}
            else:
                prefix = _landrun_prefix(list(RUNTIME_READ) + ["/proc"] + toolchain_roots, [copy, scratch], keys) or []
            try:
                done = subprocess.run(prefix + command, cwd=copy, env=environment, capture_output=True, text=True,
                                      timeout=float(build.get("timeout_s", 900)))
            except (OSError, subprocess.TimeoutExpired) as error:
                raise TheoryError(f"build step {' '.join(command)} could not run: {error}") from None
            if done.returncode != 0 or not (copy / build["creates"]).exists():
                raise TheoryError(f"build step {' '.join(command)} failed: {(done.stdout + done.stderr)[-600:]}")
        try:
            os.rename(copy, home)
        except OSError:                                               # another process built the same state first
            pass
    finally:
        if copy.exists():
            shutil.rmtree(copy, ignore_errors=True)
    if not product.exists():
        raise TheoryError(f"build step {' '.join(command)} left no product {build['creates']}")


class TheoryProcess:
    """One running theory.  Use as a context manager."""

    def __init__(self, manifest, sandbox=True, request_timeout=120.0, startup_timeout=60.0):
        self.manifest = manifest
        self.request_timeout = request_timeout
        self.startup_timeout = startup_timeout
        self.sandbox_requested = sandbox
        self.sandboxed = False
        self.process = None
        self.requests = 0
        self.seconds = 0.0
        self._counter = 0

    def __enter__(self):
        ensure_built(self.manifest)
        self.scratch = tempfile.TemporaryDirectory(prefix="pe-theory-")
        self.stderr_file = tempfile.TemporaryFile()
        command = self.manifest["command"]
        command = command if isinstance(command, list) else command.split()
        environment = dict(os.environ)
        # A row's `python3` is the harness's own interpreter (the repository's .venv when ./pe runs under it), so that a
        # theory gets the same numpy and scipy as the harness whatever python3 is first on the caller's PATH.
        interpreter_bin = os.path.dirname(os.path.abspath(sys.executable))
        environment["PATH"] = os.pathsep.join([interpreter_bin] + [entry for entry in environment.get("PATH", "").split(os.pathsep)
                                                                    if entry and entry != interpreter_bin])
        # An engineering row (kind 'engineering') wraps an installed library: it is an implementation, not a theory, and
        # is run outside the sandbox, from its own directory, so that it can load that library.  Its results are flagged
        # 'library'.  Every other row is run from its stage (harness/staging.py): the text it is charged for and no more.
        if self.manifest.get("kind") == "engineering":
            self.sandbox_requested = False
            self.stage, sdk, theories, directory = None, paths.SDK, paths.THEORIES, self.manifest["directory"]
        else:
            from . import staging
            self.stage = staging.stage(self.manifest)
            sdk, theories = self.stage / "sdk", self.stage / "theories"
            directory = str(theories / self.manifest["name"])
        environment.update({
            "PE_SDK": str(sdk), "TMPDIR": self.scratch.name, "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONPATH": str(sdk / "python"), "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1",
            "MPLCONFIGDIR": self.scratch.name, "HOME": self.scratch.name, "PE_THEORIES": str(theories)})
        prefix = sandbox_command(self.manifest, self.scratch.name, self.stage, environment) if self.sandbox_requested else None
        self.sandboxed = prefix is not None
        if self.sandboxed:
            environment = confined_environment(environment)
        self.process = subprocess.Popen(
            (prefix or []) + command, cwd=directory, env=environment,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.stderr_file, bufsize=0)
        self._buffer = b""
        self._selector = selectors.DefaultSelector()
        self._selector.register(self.process.stdout, selectors.EVENT_READ)
        try:
            try:
                wanted = constants.select(self.manifest["constants"])
            except KeyError as error:
                raise TheoryError(str(error).strip('"')) from None
            declared = {parameter["name"]: parameter["value"] for parameter in self.manifest["parameters"] if "value" in parameter}
            # In alphabetical order: the order in which a manifest lists its names is not charged, so it is not sent.
            wanted, declared = dict(sorted(wanted.items())), dict(sorted(declared.items()))
            self._send({"type": "hello", "protocol": PROTOCOL_VERSION, "constants": wanted, "parameters": declared})
            ready = self._receive(self.startup_timeout)
            if ready.get("type") != "ready":
                raise TheoryError(f"expected a 'ready' message, got {str(ready)[:200]}")
        except Exception:
            self.__exit__(None, None, None)
            raise
        return self

    def __exit__(self, *exc):
        if self.process is not None:
            try:
                if self.process.poll() is None:
                    try:
                        self._send({"type": "bye"})
                        self.process.stdin.close()
                        self.process.wait(timeout=3)
                    except Exception:
                        pass
                if self.process.poll() is None:
                    self.process.kill()
                    self.process.wait(timeout=5)
            finally:
                self._selector.close()
                for stream in (self.process.stdout, self.process.stdin):
                    try:
                        stream.close()
                    except Exception:
                        pass
                self.stderr_file.close()
                self.scratch.cleanup()
                self.process = None
        return False

    def _stderr_tail(self):
        try:
            self.stderr_file.seek(0)
            text = self.stderr_file.read().decode("utf-8", "replace")
            lines = [line for line in text.splitlines() if "[landrun:warn]" not in line]
            return " | ".join(lines[-6:])[-600:]
        except Exception:
            return ""

    def _send(self, message):
        try:
            self.process.stdin.write((json.dumps(message, separators=(",", ":")) + "\n").encode())
            self.process.stdin.flush()
        except (BrokenPipeError, OSError) as error:
            raise TheoryError(f"theory process is gone ({error}); stderr: {self._stderr_tail()}") from None

    def _receive(self, timeout):
        deadline = time.monotonic() + timeout
        while b"\n" not in self._buffer:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError(f"no reply within {timeout:.0f} s")
            if not self._selector.select(remaining):
                continue
            chunk = os.read(self.process.stdout.fileno(), 1 << 16)
            if not chunk:
                raise TheoryError(f"theory process exited (code {self.process.poll()}); stderr: {self._stderr_tail()}")
            self._buffer += chunk
        line, self._buffer = self._buffer.split(b"\n", 1)
        try:
            return json.loads(line)
        except json.JSONDecodeError:
            raise TheoryError(f"reply is not JSON: {line[:200]!r}") from None

    def ask(self, observable, inputs, outputs, calibration=None):
        """One question.  Returns {"outputs": ...} | {"abstain": reason} | {"error": text}."""
        self._counter += 1
        if not self.manifest.get("receives_priors"):
            # The eval's ignorance prior would give away the answer to a null test (zero sits at its
            # centre).  Only the noise fixture, which has to sample it, is sent the prior.
            outputs = {name: {key: value for key, value in spec.items() if key != "prior"} for name, spec in outputs.items()}
        request = {"type": "predict", "id": f"q{self._counter}", "observable": observable,
                   "inputs": inputs, "outputs": outputs}
        if calibration is not None:
            request["calibration"] = calibration
        started = time.monotonic()
        try:
            self._send(request)
            reply = self._receive(self.request_timeout)
        except TimeoutError as error:
            self.process.kill()
            return {"error": f"timeout: {error}", "fatal": True}
        except TheoryError as error:
            return {"error": str(error), "fatal": True}
        finally:
            self.requests += 1
            self.seconds += time.monotonic() - started
        if reply.get("id") != request["id"]:
            return {"error": f"reply id {reply.get('id')!r} does not match request {request['id']!r}"}
        if "abstain" in reply:
            return {"abstain": reply["abstain"] or "no reason given"}
        if "error" in reply:
            return {"error": f"theory reported: {reply['error']}"}
        if not isinstance(reply.get("outputs"), dict):
            return {"error": "reply has neither 'outputs' nor 'abstain'"}
        answer = {"outputs": reply["outputs"]}
        if isinstance(reply.get("sigma"), dict):
            answer["sigma"] = reply["sigma"]
        if "fitted" in reply:
            answer["fitted"] = reply["fitted"]
        return answer
