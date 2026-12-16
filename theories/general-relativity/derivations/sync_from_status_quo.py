#!/usr/bin/env python3
"""Write the generated files of one part of the status quo.

    python3 theories/<part>/derivations/sync_from_status_quo.py            # write
    python3 theories/<part>/derivations/sync_from_status_quo.py --check    # fail if the files are stale

The same script sits in each of theories/general-relativity, theories/lambda-cdm,
theories/standard-model, theories/strong-phenomenology and theories/_patchwork (a fixture that
staples other rows' answers together); it reads the name of its own directory and the cut below.  A part answers with the modules of theories/status-quo
(and, for galaxies without dark matter, of theories/newton), borrowed and declared, and
declines the rest with a one-line reason.  Generated, never edited by hand:

    observables.d/borrowed.yaml       constants, parameters (copied with their status words) and
                                      observables of the borrowed modules, each flagged 'borrows'
    observables.d/out_of_scope.yaml   every other observable an eval asks for, declared so that the
                                      cell carries the reason instead of "not implemented"
    modules/borrowed.py               the borrow() calls
    modules/out_of_scope.py           the refusals

Hand-written: theory.yaml (with the part's own observables, if any), README.md and any other
module.  Run from anywhere; run again when status-quo changes a parameter or gains an observable.
"""
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from harness import evalspec  # noqa: E402
from harness import theory as theory_module  # noqa: E402

NO_QUANTUM = "out of scope: {who} is a classical theory of gravity and spacetime; it has no quantum theory of matter"
INPUTS = "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm"
NO_GRAVITY = "out of scope: the Standard Model contains no gravity"
SR = ["lorentz.light_speed_anisotropy", "lorentz.electron_kinetic_anisotropy", "lorentz.doppler_two_laser_resonance",
      "lorentz.photon_time_of_flight"]
TOTAL = "collider.total_cross_section"

# take: (lender, module, fragments whose constants and parameters are copied, filter on observables, extra files)
# A filter is {"only": [...]} or {"exclude": [...]} or {}.  'constants' and 'parameters' in a take override the
# fragment's lists (None = everything the fragment declares).
CUT = {
    "general-relativity": {
        "take": [
            {"lender": "status-quo", "module": "modules/gravity.py", "fragments": ["gravity"]},
            {"lender": "status-quo", "module": "modules/dynamics.py", "fragments": ["dynamics"],
             "exclude": ["orbit.anomalous_acceleration"], "constants": ["c", "day", "julian_year"]},
            {"lender": "status-quo", "module": "modules/lorentz.py", "fragments": ["lorentz"]},
        ],
        "reasons": {
            "cosmology": INPUTS,
            "galaxies": INPUTS,
            "dynamics": "out of scope: the push on the planets is Lambda c^2 r / 3, and Lambda is an input to Einstein's equations, "
                        "not a prediction; see lambda-cdm",
            "atomic": NO_QUANTUM.format(who="general relativity"),
            "nuclear": NO_QUANTUM.format(who="general relativity"),
            "particle": NO_QUANTUM.format(who="general relativity"),
        },
    },
    "lambda-cdm": {
        "take": [
            {"lender": "status-quo", "module": "modules/gravity.py", "fragments": ["gravity"]},
            {"lender": "status-quo", "module": "modules/dynamics.py", "fragments": ["dynamics"]},
            {"lender": "status-quo", "module": "modules/lorentz.py", "fragments": ["lorentz"]},
            {"lender": "status-quo", "module": "modules/cosmology.py", "fragments": ["_shared", "cosmology"]},
            {"lender": "status-quo", "module": "modules/galaxies.py", "fragments": ["galaxies"]},
        ],
        "reasons": {
            "atomic": NO_QUANTUM.format(who="Lambda-CDM (general relativity with cold dark matter and a cosmological constant)"),
            "nuclear": NO_QUANTUM.format(who="Lambda-CDM (general relativity with cold dark matter and a cosmological constant)"),
            "particle": NO_QUANTUM.format(who="Lambda-CDM (general relativity with cold dark matter and a cosmological constant)"),
        },
    },
    "standard-model": {
        "take": [
            {"lender": "status-quo", "module": "modules/atomic.py", "fragments": ["atomic"],
             "files": ["modules/atomic_bethe.py", "modules/atomic_twoelectron.py"]},
            {"lender": "status-quo", "module": "modules/particle.py", "fragments": ["particle"], "exclude": [TOTAL],
             "parameters": lambda name: not name.startswith("sigma_tot_")},
            {"lender": "status-quo", "module": "modules/lorentz.py", "fragments": ["lorentz"], "only": SR, "constants": ["c"]},
        ],
        "reasons": {
            "gravity": NO_GRAVITY,
            "dynamics": NO_GRAVITY,
            "lorentz": NO_GRAVITY,
            "cosmology": NO_GRAVITY + ", hence no expansion history, and no dark matter or dark energy",
            "galaxies": NO_GRAVITY + " and no dark matter",
            "nuclear": "out of scope: nuclei are bound states of QCD where it cannot be expanded in its coupling; nothing here is "
                       "computed from the Standard Model (the status quo's answers are fitted models: row strong-phenomenology)",
            "particle": "out of scope: total hadronic cross sections are not computed from the Standard Model (QCD at small momentum "
                        "transfer); the status quo's answer is a fitted Regge form: row strong-phenomenology",
        },
    },
    "strong-phenomenology": {
        "take": [
            {"lender": "status-quo", "module": "modules/nuclear.py", "fragments": ["nuclear"]},
            {"lender": "status-quo", "module": "modules/nuclear_nn.py", "fragments": ["nuclear_nn"]},
            {"lender": "status-quo", "module": "modules/particle.py", "fragments": ["particle"], "only": [TOTAL],
             "parameters": lambda name: name.startswith("sigma_tot_"), "constants": ["m_p", "c", "eV", "hbar"]},
        ],
        "reasons": {pack: "out of scope: these are fitted models of nuclei and of hadron scattering and say nothing else"
                    for pack in ("gravity", "dynamics", "lorentz", "cosmology", "galaxies", "atomic", "particle")},
    },
    "_patchwork": {
        "take": [
            {"lender": "status-quo", "module": "modules/gravity.py", "fragments": ["gravity"]},
            {"lender": "status-quo", "module": "modules/dynamics.py", "fragments": ["dynamics"]},
            {"lender": "status-quo", "module": "modules/lorentz.py", "fragments": ["lorentz"]},
            {"lender": "status-quo", "module": "modules/cosmology.py", "fragments": ["_shared", "cosmology"],
             "exclude": ["cosmo.primordial_spectrum"], "parameters": lambda name: name != "n_s"},
            {"lender": "status-quo", "module": "modules/matter.py", "fragments": ["matter"]},
            {"lender": "mond", "module": "modules/galaxies.py", "fragments": ["theory"]},
            {"lender": "liquid-drop", "module": "modules/nuclear.py", "fragments": ["theory"]},
            {"lender": "starobinsky-inflation", "module": "modules/inflation.py", "fragments": ["theory"]},
        ],
        "reasons": {},
    },
}

PRELOAD = '''import importlib.util
import os
import sys
from pathlib import Path

from pe_theory import borrow


def preload(theory, relative):
    """A borrowed module that imports a sibling by name: the sandbox shows the borrowed files but not the
    listing of their directory, so the import system cannot find the sibling.  Load it by path first."""
    path = Path(os.environ["PE_THEORIES"]) / theory / relative
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[path.stem] = module
    spec.loader.exec_module(module)


'''

HEADER = "# Generated by derivations/sync_from_status_quo.py; do not edit.\n"


def fragment(lender, name):
    """A fragment of the lender's manifest; 'theory' is the whole manifest (theory.yaml and every fragment)."""
    if name == "theory":
        manifest = theory_module.load_manifest(lender)
        return {"constants": manifest["constants"], "parameters": manifest["parameters"]}
    path = ROOT / "theories" / lender / "observables.d" / f"{name}.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def wanted(take, observable):
    if "only" in take:
        return observable in take["only"]
    return observable not in take.get("exclude", [])


def build(name):
    cut = CUT[name]
    own = yaml.safe_load((HERE / "theory.yaml").read_text(encoding="utf-8"))
    own_observables = set(own.get("observables") or {})
    constants, parameters, observables, files, calls = list(own.get("constants") or []), [], {}, {}, []
    for take in cut["take"]:
        lender = take["lender"]
        manifest = theory_module.load_manifest(lender)
        files.setdefault(lender, [])
        files[lender] += [take["module"]] + take.get("files", [])
        names = [observable for observable, entry in manifest["observables"].items()
                 if entry.get("module") == take["module"] and wanted(take, observable) and observable not in own_observables]
        for observable in names:
            entry = manifest["observables"][observable]
            copied = {"status": entry["status"], "module": "modules/borrowed.py", "borrows": lender}
            for key in ("approximation", "restates", "from"):
                if key in entry:
                    copied[key] = entry[key]
            note = " ".join(str(entry.get("note", "")).split())
            copied["note"] = f"borrowed unchanged from theories/{lender} ({take['module']})" + (f": {note}" if note else "")
            observables[observable] = copied
        everything = set(manifest["observables"][o].get("module") == take["module"] and o for o in manifest["observables"]) - {False}
        if set(names) == everything:
            calls.append(f'borrow("{lender}", "{take["module"]}")')
        else:
            calls.append(f'borrow("{lender}", "{take["module"]}", only={sorted(names)!r})')
        keep = take.get("parameters") or (lambda parameter_name: True)
        for fragment_name in take["fragments"]:
            source = fragment(lender, fragment_name)
            for constant in (take["constants"] if "constants" in take else source.get("constants", [])):
                if constant not in constants:
                    constants.append(constant)
            for parameter in source.get("parameters", []):
                if keep(parameter["name"]) and parameter["name"] not in [p["name"] for p in parameters]:
                    copied = dict(parameter)
                    note = " ".join(str(parameter.get("note", "")).split())
                    where = "its manifest" if fragment_name == "theory" else f"observables.d/{fragment_name}.yaml"
                    copied["note"] = f"copied from theories/{lender} ({where}). " + note
                    parameters.append(copied)
    borrowed = {"constants": [c for c in constants if c not in (own.get("constants") or [])],
                "borrows": {lender: sorted(set(paths)) for lender, paths in files.items()},
                "parameters": parameters, "observables": observables}

    # Everything else an eval asks for: declared, and declined with the reason of its pack.
    reasons = {}
    for eval_id in evalspec.discover():
        pack = eval_id.split("/")[0]
        _, spec = evalspec.load_spec(eval_id)
        observable = spec["observable"]
        if observable in observables or observable in own_observables or pack not in cut["reasons"]:
            continue
        if set(spec.get("forbidden_constants", [])) & set(constants):
            continue        # declaring it would read as circular; undeclared, it shows as a plain abstention
        reasons.setdefault(observable, cut["reasons"][pack])
    out_of_scope = {"observables": {observable: {"status": "derived", "module": "modules/out_of_scope.py", "note": reason}
                                    for observable, reason in sorted(reasons.items())}}

    dump = lambda data: yaml.safe_dump(data, sort_keys=False, width=118, allow_unicode=True)  # noqa: E731
    module_header = '"""Generated by derivations/sync_from_status_quo.py; do not edit."""\n'
    preloads = [(take["lender"], extra) for take in cut["take"] for extra in take.get("files", [])]
    borrowed_module = module_header + "from pe_theory import borrow\n\n"
    if preloads:
        borrowed_module = module_header + PRELOAD + "\n".join(f'preload("{lender}", "{extra}")' for lender, extra in preloads) + "\n"
    borrowed_module += "\n".join(calls) + "\n"
    lines = [f"    {observable!r}:\n        {reason!r}," for observable, reason in sorted(reasons.items())]
    out_module = (module_header + "from pe_theory import Abstain, observable\n\nREASONS = {\n" + "\n".join(lines) + "\n}\n\n\n"
                  "def decline(reason):\n    def answer(inputs, ctx):\n        raise Abstain(reason)\n    return answer\n\n\n"
                  "for name, reason in REASONS.items():\n    observable(name)(decline(reason))\n")
    return {HERE / "observables.d" / "borrowed.yaml": HEADER + dump(borrowed),
            HERE / "observables.d" / "out_of_scope.yaml": HEADER + dump(out_of_scope),
            HERE / "modules" / "borrowed.py": borrowed_module,
            HERE / "modules" / "out_of_scope.py": out_module}


def main():
    outputs = build(HERE.name)
    stale = []
    for path, text in outputs.items():
        if "--check" in sys.argv:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(str(path.relative_to(ROOT)))
            continue
        path.parent.mkdir(exist_ok=True)
        path.write_text(text, encoding="utf-8")
        print("wrote", path.relative_to(ROOT))
    if stale:
        sys.exit("stale (status-quo changed since the last sync): " + ", ".join(stale))


if __name__ == "__main__":
    main()
