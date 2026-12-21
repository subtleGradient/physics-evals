#!/usr/bin/env python3
"""Vendor a Bend library into sdk/bend/lib, where Bend rows import it without paying for it (harness/vendored.py).

    tools/vendor_bend.py add <directory> <name> --entry <file.bend> [--entry ...] --provides "<what it gives>"
    tools/vendor_bend.py check

add    copies the entry files of <directory> (a package in a checkout under bend-stuff/math-physics, or any path) and
       the files they import with ./ paths, with the package's LICENSE, NOTICE and README, into sdk/bend/lib/<name>/;
       fetches the BendHub packages they import (bend --check-only, with the network, in a scratch HOME) into
       sdk/bend/lib/hub/, the cache every build is given; writes <name>/PROVENANCE (upstream repository, commit,
       path, licence, files and their sha256, hub packages) and a line of sdk/bend/lib/VENDORED.md; then scans.
check  scans everything vendored for measured constants and physics names (harness/vendored.py) and fails on any
       flag not listed in sdk/bend/lib/ALLOW.

Vendor what a row needs, not whole repositories: a library given for free must be general mathematics or
infrastructure (docs/WRITING_A_THEORY.md, Bend theories).
"""
import argparse
import datetime
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from harness import vendored  # noqa: E402

MATH_PHYSICS = Path(os.environ.get("PE_BEND_MATH_PHYSICS", str(Path.home() / "Developer" / "bend-stuff" / "math-physics")))
IMPORT = re.compile(r"^import\s+(\S+\.bend)\s+as\s+\S+", re.M)
NOTICES = ("LICENSE", "LICENSE.md", "LICENSE.txt", "NOTICE", "COPYING", "README.md")


def bend_binary():
    found = shutil.which("bend") or os.path.expanduser("~/.bend/bin/bend")
    if not os.access(found, os.X_OK):
        sys.exit("bend is not installed (curl -fsSL https://bend-lang.com/install.sh | sh)")
    return found


def git(directory, *arguments):
    try:
        return subprocess.run(["git", "-C", str(directory), *arguments], capture_output=True, text=True, timeout=30).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return ""


def closure(source, entries):
    """The entry files and every file they import by a ./ path, as paths relative to source."""
    pending, found = list(entries), []
    while pending:
        relative = os.path.normpath(pending.pop())
        if relative.startswith(".."):
            sys.exit(f"{relative} lies outside {source}: vendor the common parent directory instead")
        if relative in found:
            continue
        path = source / relative
        if not path.is_file():
            sys.exit(f"no such file: {path}")
        found.append(relative)
        for target in IMPORT.findall(path.read_text(encoding="utf-8")):
            if target.startswith(("./", "../")):
                pending.append(os.path.join(os.path.dirname(relative), target))
    return sorted(found)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def add(arguments):
    source = Path(arguments.directory)
    if not source.is_absolute() and not source.exists():
        source = MATH_PHYSICS / source
    source = source.resolve()
    name = arguments.name
    if not re.fullmatch(r"[a-z][a-z0-9_-]*", name) or name == "hub":
        sys.exit("the name must be lower-case letters, digits, '_' or '-', start with a letter, and not be 'hub'")
    files = closure(source, arguments.entry)
    target = vendored.LIB / name
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    for relative in files:
        (target / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source / relative, target / relative)
    repository = Path(git(source, "rev-parse", "--show-toplevel") or source)
    notices = []
    for directory in (source, repository):
        for notice in NOTICES:
            if (directory / notice).is_file() and notice not in notices:
                shutil.copy2(directory / notice, target / notice)
                notices.append(notice)
    if not any(notice.startswith(("LICENSE", "COPYING")) for notice in notices):
        print("warning: no licence file found; check the upstream licence before using this package", file=sys.stderr)
    licence = ""
    for notice in notices:
        if notice.startswith(("LICENSE", "COPYING")):
            first = (target / notice).read_text(encoding="utf-8", errors="replace").strip().splitlines()
            licence = next((line.split(":", 1)[1].strip() for line in first if line.startswith("SPDX-License-Identifier")),
                           first[0].strip() if first else "")
            break
    # BendHub packages the files import: fetched once here, with the network, into the cache every build is given.
    with tempfile.TemporaryDirectory(prefix="pe-vendor-") as scratch:
        environment = dict(os.environ, HOME=scratch)
        for entry in arguments.entry:
            done = subprocess.run([bend_binary(), entry, "--check-only"], cwd=target, env=environment, capture_output=True,
                                  text=True, timeout=600)
            if "Error" in done.stdout + done.stderr and "rely on unsafe" not in done.stdout + done.stderr:
                sys.exit(f"bend cannot check {entry}:\n{(done.stdout + done.stderr)[-1500:]}")
        cache = Path(scratch) / ".bend" / "lib"
        hub = []
        if cache.is_dir():
            for entry in sorted(cache.rglob("*")):
                if entry.is_file():
                    relative = entry.relative_to(cache)
                    destination = vendored.HUB / relative
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(entry, destination)
                    if relative.parts[0] == "names":
                        hub.append(f"{relative.parts[1]} = {entry.read_text().strip()}")
                    elif len(relative.parts) == 2:
                        hub.append(f"{relative.as_posix()} sha256 {sha256(entry)}")
    commit = git(source, "rev-parse", "HEAD")
    remote = git(source, "remote", "get-url", "origin")
    path_in_repository = source.relative_to(repository).as_posix() if source != repository else "."
    lines = [f"name: {name}", f"upstream: {remote or source}", f"commit: {commit or 'unknown (not a git checkout)'}",
             f"path: {path_in_repository}", f"licence: {licence or 'unknown'}",
             f"vendored: {datetime.date.today().isoformat()} by tools/vendor_bend.py",
             f"provides: {arguments.provides}", "files:"]
    lines += [f"  {relative} sha256 {sha256(target / relative)}" for relative in files]
    lines += ["hub packages (sdk/bend/lib/hub):"] + [f"  {item}" for item in hub or ["none"]]
    (target / "PROVENANCE").write_text("\n".join(lines) + "\n", encoding="utf-8")
    entry_lines = [f"import ./pe_sdk/lib/{name}/{entry} as X" for entry in arguments.entry]
    row = (f"| `{name}` | {remote or source} @ `{(commit or '?')[:12]}`, `{path_in_repository}` | {licence or '?'} | "
           f"{arguments.provides} | {', '.join('`' + line + '`' for line in entry_lines)} |")
    table = vendored.LIB / "VENDORED.md"
    text = table.read_text(encoding="utf-8") if table.is_file() else ""
    kept = [line for line in text.splitlines() if not line.startswith(f"| `{name}` |")]
    table.write_text("\n".join(kept).rstrip("\n") + "\n" + row + "\n", encoding="utf-8")
    print(f"vendored {name}: {len(files)} files, {len(hub)} hub entries")
    return check(None)


def check(_arguments):
    found = vendored.scan()
    for relative, count in sorted(found["dense"].items()):
        print(f"  {count:5d} literals of five or more significant digits in {relative} (review: coefficients, not data)")
    for relative, kind, token, why in found["flags"]:
        print(f"FLAG {kind:8s} {relative}: {token}  ({why})")
    if found["flags"]:
        print(f"{len(found['flags'])} flags.  A vendored library must carry no measured constant and no physics table; "
              f"if a flag is a coincidence, list it in sdk/bend/lib/ALLOW with the reason.")
        return 1
    print(f"scan clean: {found['files']} files")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    adding = commands.add_parser("add")
    adding.add_argument("directory")
    adding.add_argument("name")
    adding.add_argument("--entry", action="append", required=True, help="a file of the package a row imports")
    adding.add_argument("--provides", required=True, help="one line: what the package gives a theory")
    adding.set_defaults(run=add)
    commands.add_parser("check").set_defaults(run=check)
    arguments = parser.parse_args()
    return arguments.run(arguments)


if __name__ == "__main__":
    sys.exit(main())
