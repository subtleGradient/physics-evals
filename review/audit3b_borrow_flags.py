#!/usr/bin/env python3
"""audit-rows-b: does every cell that is run from another row's code say so?

The 'borrows:<row>' flag on a cell (which decides 'imported answers', own firm passes and cross-sector credit) is
read from the manifest entry of the observable, not measured.  This script starts every row outside the sandbox
with a patched pe_theory that records, for each registered observable, the file its function was defined in, and
lists observables whose function comes from another row's file while the manifest entry has no 'borrows' (or names
a different lender).  Wrappers defined in the row's own file around a borrowed function are found by a second,
weaker test: the wrapper's code or closure refers to a module loaded from another row.
    python3 review/audit3b_borrow_flags.py
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from harness import constants, paths, theory, PROTOCOL_VERSION  # noqa: E402

HOOK = r'''
import atexit, inspect, json, os, sys, types
def _report():
    try:
        import pe_theory
    except Exception:
        return
    root = os.environ["PE_THEORIES"]
    out = {}
    def owner(path):
        path = os.path.abspath(path or "")
        return path[len(root) + 1:].split(os.sep)[0] if path.startswith(root) else None
    for name, function in pe_theory._REGISTRY.items():
        try:
            defined = owner(inspect.getsourcefile(function))
        except Exception:
            defined = None
        reaches = set()
        seen, stack = set(), [function]
        while stack and len(seen) < 400:
            item = stack.pop()
            if id(item) in seen:
                continue
            seen.add(id(item))
            if isinstance(item, types.ModuleType):
                who = owner(getattr(item, "__file__", None))
                if who:
                    reaches.add(who)
                continue
            if isinstance(item, (types.FunctionType, types.MethodType)):
                item = getattr(item, "__func__", item)
                who = owner(item.__code__.co_filename)
                if who:
                    reaches.add(who)
                for cell in item.__closure__ or ():
                    try:
                        stack.append(cell.cell_contents)
                    except ValueError:
                        pass
                for global_name in item.__code__.co_names:
                    if global_name in item.__globals__:
                        value = item.__globals__[global_name]
                        if isinstance(value, (types.ModuleType, types.FunctionType)):
                            stack.append(value)
        out[name] = {"defined": defined, "reaches": sorted(reaches)}
    with open(os.environ["AUDIT3B_OUT"], "w") as handle:
        json.dump(out, handle)
atexit.register(_report)
'''


def main():
    with tempfile.TemporaryDirectory(prefix="audit3b-flags-") as scratch:
        hook = Path(scratch) / "hook"
        hook.mkdir()
        (hook / "sitecustomize.py").write_text(HOOK)
        for name in theory.discover():
            manifest = theory.load_manifest(name)
            if manifest.get("kind") == "engineering" or manifest.get("build") or name.startswith("_"):
                continue
            out = Path(scratch) / (name + ".json")
            command = manifest["command"] if isinstance(manifest["command"], list) else manifest["command"].split()
            environment = dict(os.environ, PE_SDK=str(paths.SDK), PYTHONDONTWRITEBYTECODE="1", PE_THEORIES=str(paths.THEORIES),
                               PYTHONPATH=os.pathsep.join([str(hook), str(paths.SDK / "python")]), AUDIT3B_OUT=str(out),
                               OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
            hello = {"type": "hello", "protocol": PROTOCOL_VERSION, "constants": constants.select(manifest["constants"]),
                     "parameters": {p["name"]: p["value"] for p in manifest["parameters"] if "value" in p}}
            try:
                subprocess.run(command, cwd=manifest["directory"], env=environment, capture_output=True, timeout=120,
                               input=(json.dumps(hello) + "\n" + json.dumps({"type": "bye"}) + "\n").encode())
                registry = json.loads(out.read_text())
            except Exception as error:
                print(f"{name}: could not inspect ({type(error).__name__})")
                continue
            for observable, found in sorted(registry.items()):
                entry = manifest["observables"].get(observable)
                if entry is None:
                    continue            # registered but not declared: the harness never asks it
                declared = entry.get("borrows") or []
                declared = {declared} if isinstance(declared, str) else set(declared)
                others = {who for who in found["reaches"] if who != name}
                direct = found["defined"] not in (None, name)
                missing = sorted(others - declared) if not direct else sorted(({found["defined"]} | others) - declared)
                if missing:
                    kind = "RUN FROM" if direct else "reaches code of"
                    print(f"{name:34s} {observable:40s} {kind} {', '.join(missing)}; manifest says borrows: {sorted(declared) or 'nothing'}"
                          f"{'; same_physics_as ' + str(entry.get('same_physics_as')) if entry.get('same_physics_as') else ''}")


if __name__ == "__main__":
    main()
