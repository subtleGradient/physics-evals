#!/usr/bin/env python3
"""Copy the status quo's manifest fragments for a set of packs into a theory that borrows its modules.

    python3 borrow_status_quo.py general-relativity gravity dynamics cosmology galaxies --lorentz gw.polarization_content,freefall.eotvos_parameter

For every named pack this writes theories/NAME/observables.d/PACK.yaml (constants and parameters copied
verbatim from theories/status-quo/observables.d/PACK.yaml, every observable marked 'borrows: status-quo')
and theories/NAME/modules/PACK.py (a borrow() of the status quo's module).  The Lorentz pack is split
by observable, since it mixes gravity (free fall, wave polarization) with light and electrons.  The
copied parameters keep their status: a fitted number is fitted whoever carries it.
"""
import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
STATUS_QUO = ROOT / "theories" / "status-quo"
# Modules a fragment's module imports from its own directory: the borrower must name them too, since the
# sandbox lets it read only what it names.
SIBLINGS = {"atomic": ["atomic_bethe", "atomic_twoelectron"]}
# Fragments that carry parameters other fragments read.
SHARED = {"cosmology": ["_shared"], "galaxies": ["_shared"]}


def fragment(pack):
    return yaml.safe_load((STATUS_QUO / "observables.d" / f"{pack}.yaml").read_text(encoding="utf-8")) or {}


def write(name, packs, lorentz, note):
    target = ROOT / "theories" / name
    (target / "observables.d").mkdir(parents=True, exist_ok=True)
    (target / "modules").mkdir(parents=True, exist_ok=True)
    shared = sorted({extra for pack in packs for extra in SHARED.get(pack, [])})
    for extra in shared:
        data = fragment(extra)
        text = (f"# Copied from theories/status-quo/observables.d/{extra}.yaml by {Path(__file__).name}: parameters that the\n"
                f"# borrowed modules read.  {note}\n")
        (target / "observables.d" / f"{extra}.yaml").write_text(text + yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")
    for pack in packs + (["lorentz"] if lorentz else []):
        data = fragment(pack)
        observables = data.get("observables") or {}
        if pack == "lorentz":
            observables = {key: value for key, value in observables.items() if key in lorentz}
            missing = set(lorentz) - set(observables)
            if missing:
                sys.exit(f"status-quo's lorentz fragment has no {', '.join(sorted(missing))}")
        modules = sorted({entry["module"] for entry in observables.values() if entry.get("module")})
        files = sorted(set(modules) | {f"modules/{sibling}.py" for sibling in SIBLINGS.get(pack, [])})
        out = {}
        if data.get("constants"):
            out["constants"] = data["constants"]
        if data.get("parameters"):
            out["parameters"] = data["parameters"]
        out["borrows"] = {"status-quo": files}
        out["observables"] = {}
        for key, entry in observables.items():
            entry = dict(entry)
            entry["borrows"] = "status-quo"
            entry["module"] = f"modules/{pack}.py"
            out["observables"][key] = entry
        if pack == "lorentz":
            header = f"# The {pack} observables of theories/status-quo/observables.d/{pack}.yaml that this theory claims: {', '.join(sorted(lorentz))}.\n"
        else:
            header = f"# Copied from theories/status-quo/observables.d/{pack}.yaml by {Path(__file__).name}.\n"
        header += f"# Every answer is the status quo's module, borrowed; the parameters are its, copied verbatim.  {note}\n"
        (target / "observables.d" / f"{pack}.yaml").write_text(header + yaml.safe_dump(out, sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")
        lines = [f'"""{pack.capitalize()}: the status quo\'s calculation, borrowed unchanged (see observables.d/{pack}.yaml)."""',
                 "from pe_theory import borrow", ""]
        if SIBLINGS.get(pack):
            # The borrowed module imports these by name from its own directory.  The sandbox lets this theory read
            # the named files but not list the directory, which Python's import needs, so they are loaded here by path.
            lines += ["import importlib.util", "import os", "import sys", "from pathlib import Path", "",
                      'for sibling in ' + repr(SIBLINGS[pack]) + ':',
                      '    path = Path(os.environ["PE_THEORIES"]) / "status-quo" / "modules" / f"{sibling}.py"',
                      '    spec = importlib.util.spec_from_file_location(sibling, path)',
                      '    sys.modules[sibling] = importlib.util.module_from_spec(spec)',
                      '    spec.loader.exec_module(sys.modules[sibling])', ""]
        for module in modules:
            only = f", only={sorted(lorentz)!r}" if pack == "lorentz" else ""
            lines.append(f'borrow("status-quo", "{module}"{only})')
        (target / "modules" / f"{pack}.py").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (target / "modules" / "__init__.py").unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("name")
    parser.add_argument("packs", nargs="*")
    parser.add_argument("--lorentz", default="", help="comma-separated observables of the lorentz pack to take")
    parser.add_argument("--note", default="", help="sentence added to every fragment's header")
    arguments = parser.parse_args()
    write(arguments.name, arguments.packs, [item for item in arguments.lorentz.split(",") if item], arguments.note)
