#!/usr/bin/env python3
"""audit-rows-b: is the description length computed from what really runs?

For every row that borrows, start it (outside the sandbox, with an audit hook that logs every file opened under
theories/), send the hello message, and compare
    opened   files of OTHER rows the process opened while loading, and
    charged  files of other rows that harness/complexity.py compresses into 'borrowed_bits'.
'uncharged' = opened and not charged (the row runs code it does not pay for).
'idle'      = charged and not opened at start-up (paid for, not loaded; may be loaded lazily, so only reported).
Engineering rows are skipped (their library is declared uncharged).   python3 review/audit3b_what_runs.py
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from harness import complexity, constants, paths, theory, PROTOCOL_VERSION  # noqa: E402

HOOK = '''
import os, sys
_log = open(os.environ["AUDIT3B_LOG"], "a")
_root = os.environ["PE_THEORIES"]
def _hook(event, args):
    if event == "open" and isinstance(args[0], str):
        path = os.path.abspath(args[0])
        if path.startswith(_root):
            if "__pycache__" in path:           # a cached bytecode file stands for its source
                directory, name = os.path.split(path)
                path = os.path.join(os.path.dirname(directory), name.split(".")[0] + ".py")
            _log.write(path + "\\n"); _log.flush()
sys.addaudithook(_hook)
'''


def opened_files(manifest, scratch):
    hook_directory = Path(scratch) / "hook"
    hook_directory.mkdir(exist_ok=True)
    (hook_directory / "sitecustomize.py").write_text(HOOK)
    log = Path(scratch) / (manifest["name"] + ".log")
    log.write_text("")
    command = manifest["command"] if isinstance(manifest["command"], list) else manifest["command"].split()
    environment = dict(os.environ, PE_SDK=str(paths.SDK), PYTHONDONTWRITEBYTECODE="1", PE_THEORIES=str(paths.THEORIES),
                       PYTHONPATH=os.pathsep.join([str(hook_directory), str(paths.SDK / "python")]), AUDIT3B_LOG=str(log),
                       OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
    hello = {"type": "hello", "protocol": PROTOCOL_VERSION, "constants": constants.select(manifest["constants"]),
             "parameters": {p["name"]: p["value"] for p in manifest["parameters"] if "value" in p}}
    try:
        done = subprocess.run(command, cwd=manifest["directory"], env=environment, input=(json.dumps(hello) + "\n" + json.dumps({"type": "bye"}) + "\n").encode(),
                              capture_output=True, timeout=120)
    except Exception as error:
        return None, str(error)
    if b'"ready"' not in done.stdout:
        return None, done.stderr.decode("utf-8", "replace")[-300:]
    return {Path(line) for line in log.read_text().splitlines() if line}, None


def charged_files(manifest):
    seen = []
    original = complexity.canonical_source

    def spy(path, data):
        seen.append(Path(path).resolve())
        return original(path, data)
    complexity.canonical_source = spy
    try:
        parts = complexity.description(manifest)
    finally:
        complexity.canonical_source = original
    return set(seen), parts


def main():
    rows = []
    with tempfile.TemporaryDirectory(prefix="audit3b-runs-") as scratch:
        for name in theory.discover():
            manifest = theory.load_manifest(name)
            if manifest.get("kind") == "engineering" or manifest.get("build"):
                continue
            if not manifest.get("borrows") and not any("borrow" in p.read_text(errors="replace") or "PE_THEORIES" in p.read_text(errors="replace")
                                                         for p in Path(manifest["directory"]).rglob("*.py") if "derivations" not in p.parts):
                continue
            opened, error = opened_files(manifest, scratch)
            if opened is None:
                print(f"{name}: did not start: {error}")
                continue
            own_directory = Path(manifest["directory"]).resolve()
            foreign = {path for path in opened if own_directory not in path.parents and path.is_file()}
            charged, parts = charged_files(manifest)
            charged_foreign = {path for path in charged if paths.THEORIES.resolve() in path.parents and own_directory not in path.parents}
            uncharged, idle = sorted(foreign - charged_foreign), sorted(charged_foreign - foreign)
            loaded_bits = complexity._bits([complexity.canonical_source(path, path.read_bytes()) for path in sorted(foreign) if path.suffix == ".py"])
            rows.append((name, parts, foreign, uncharged, idle, loaded_bits))
    relative = lambda path: str(path.relative_to(paths.THEORIES.resolve()))
    print(f"{'row':38s} {'own':>8s} {'borrowed(charged)':>18s} {'borrowed(loaded)':>17s} {'share charged':>14s} {'share loaded':>13s}  uncharged / idle")
    for name, parts, foreign, uncharged, idle, loaded_bits in rows:
        code = parts["own_bits"] + loaded_bits
        print(f"{name:38s} {parts['own_bits']:8.0f} {parts['borrowed_bits']:18.0f} {loaded_bits:17.0f} {100 * parts['imported_share']:13.0f}% {100 * loaded_bits / code if code else 0:12.0f}%  "
              f"{len(uncharged)} uncharged, {len(idle)} idle")
        for path in uncharged:
            print(f"      UNCHARGED {relative(path)}")
        if idle:
            print(f"      idle: {', '.join(relative(path) for path in idle[:6])}{' ...' if len(idle) > 6 else ''}")


if __name__ == "__main__":
    main()
