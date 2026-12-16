#!/usr/bin/env python3
"""Write the generated files of one part of the status quo.

    python3 theories/<part>/derivations/sync_from_status_quo.py            # write
    python3 theories/<part>/derivations/sync_from_status_quo.py --check    # fail if the files are stale

The same script sits in each of theories/general-relativity, theories/lambda-cdm,
theories/standard-model, theories/strong-phenomenology, theories/thermodynamics and theories/_patchwork
(a fixture that staples other rows' answers together); it reads the name of its own directory and the cut below.  A part answers with the modules of theories/status-quo
(and, for galaxies without dark matter, of theories/newton), borrowed and declared, and
declines the rest with a one-line reason.  Generated, never edited by hand:

    observables.d/borrowed_<module>.yaml   one per borrowed module: its constants, its parameters (copied with
                                      their status words) and its observables, each flagged 'borrows'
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
NO_MATTER = ("out of scope: {who} says how matter and fields move in a metric, not what they are; it has no theory of "
             "charges, of the electromagnetic field equations, of heat or of circuits (rows classical-electrodynamics, thermodynamics)")
INPUTS = "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm"
NO_INTERIOR = ("out of scope: {who} gives the gravity; this question also needs a property of the matter (the equation of "
               "state of a planet's interior, the viscosity of a fluid), which is an input to it and not a prediction")
NO_GRAVITY = "out of scope: the Standard Model contains no gravity"
NO_BULK = ("out of scope here: matter in bulk (media, circuits, heat, solids) is not computed from the Standard Model in this "
           "repository; rows classical-electrodynamics and thermodynamics")
NOT_PARTICLE_SIDE = ("out of scope here: this row takes the status quo's calculations for photons, electrons and single atoms; "
                     "entanglement, matter-wave interference, the quantum Hall effect and the collapse question are the "
                     "general quantum theory (row quantum-theory) or solid-state physics")
NO_FIELDS = ("out of scope: classical thermodynamics and continuum mechanics relate the measured bulk properties of "
             "matter; they contain no theory of gravity, of light or of spacetime")
NO_CONSTITUENTS = ("out of scope: classical thermodynamics and continuum mechanics relate the measured bulk properties "
                   "of matter; they say nothing about what matter is made of")
NO_COUNTING = ("out of scope: this question needs the number of molecules, the charge of an ion or the quanta of radiation "
               "(kinetic theory, Planck's law), which classical thermodynamics does not contain")
SR = ["lorentz.light_speed_anisotropy", "lorentz.electron_kinetic_anisotropy", "lorentz.doppler_two_laser_resonance",
      "lorentz.photon_time_of_flight"]
TOTAL = "collider.total_cross_section"
SQ = "status-quo"

# take: (lender, module, fragments whose constants and parameters are copied, filter on observables, extra files)
# A filter is {"only": [...]} or {"exclude": [...]} or {}.  'constants' and 'parameters' in a take override the
# fragment's lists (None = everything the fragment declares).

# Added in session 3 (the status quo gained some twenty modules in one night; each is given to the published theory
# that contains its calculation, and to no other).

# General relativity in its Newtonian limit, and the statements that it has one massless field and nothing else.
# Einstein's equations reduce to Newton's law with the one constant G; the conservation of momentum in a collision is
# the local conservation of energy-momentum.  NOT taken: eras2_mechanics.py (the flattening of Jupiter), which needs the
# equation of state of the planet's interior, a statement about matter that general relativity does not contain.
# eras.yaml's constants (c, m_e, e) belong to its other modules and are not taken.
GR_NEWTONIAN_LIMIT = [
    {"lender": SQ, "module": "modules/classic_mechanics.py", "fragments": ["classic_mechanics"]},
    {"lender": SQ, "module": "modules/eras_mechanics.py", "fragments": ["eras"], "constants": []},
    {"lender": SQ, "module": "modules/libs_mechanics.py", "fragments": ["libs_mechanics"]},
    {"lender": SQ, "module": "modules/modified_gravity_tests.py", "fragments": ["modified_gravity_tests"]},
]
# The two statements about any expanding Robertson-Walker metric that need no matter content: intervals stretch by
# 1 + z, and surface brightness falls as (1 + z)^-4.  (The third observable of that module, matter.spontaneous_radiation,
# is a statement of quantum theory.)
METRIC_ONLY = [
    {"lender": SQ, "module": "modules/outsider_tests.py", "fragments": ["outsider_tests"],
     "only": ["cosmo.time_dilation", "galaxy.surface_brightness_dimming"]},
]
# The Standard Model: leptons and electroweak (leptons.py, with the muon anomaly's pieces in leptons_g2.py, which
# particle.py's muon branch also needs), perturbative QCD (qcd.py; glueballs and exotics are declined there), photons
# on free electrons and pair creation (radiation.py), inner-shell X-rays from the Dirac equation (atomic_xray.py),
# the particle side of the quantum laboratory (quantum_lab.py: photon-electron kinematics and single atoms),
# baryon-number conservation (unification_tests.py), and the charge assignments (classic_em.py's neutrality of
# matter; eras2_quantum.py's whole-number charges).  Taken by the part standard-model and by the fixture _patchwork.
SM_PARTICLE = {"lender": SQ, "module": "modules/particle.py", "fragments": ["particle"], "exclude": [TOTAL],
               "parameters": lambda name: not name.startswith("sigma_tot_"), "files": ["modules/leptons_g2.py"]}
SM_SESSION3 = [
    {"lender": SQ, "module": "modules/leptons.py", "fragments": ["leptons"]},
    {"lender": SQ, "module": "modules/qcd.py", "fragments": ["qcd"],
     "files": ["modules/qcd_tree.py", "modules/qcd_four_jet.py"]},
    {"lender": SQ, "module": "modules/radiation.py", "fragments": ["radiation"],
     "only": ["photon.spectrum_feature", "photon.incoherent_cross_section"]},
    {"lender": SQ, "module": "modules/atomic_xray.py", "fragments": ["atomic_xray"]},
    # sodium's valence levels from a central field, and the series recipe (third session, late)
    {"lender": SQ, "module": "modules/atomic_alkali_valence.py", "fragments": ["atomic_alkali_valence"]},
    {"lender": SQ, "module": "modules/atomic_alkali_series.py", "fragments": ["atomic_alkali_series"]},
    {"lender": SQ, "module": "modules/quantum_lab.py", "fragments": ["quantum_lab"],
     "only": ["photon.scattered_wavelength_shift", "photoelectric.stopping_potential_difference",
              "atom.beam_magnetic_deflection", "atom.lande_g_factor", "electron.inelastic_collision_spacing"],
     "constants": ["h", "c", "e", "m_e", "alpha"]},
    {"lender": SQ, "module": "modules/unification_tests.py", "fragments": ["unification_tests"],
     "only": ["decay.proton_partial_rate"]},
    {"lender": SQ, "module": "modules/classic_em.py", "fragments": ["classic_em"],
     "only": ["charge.net_charge_of_matter"], "constants": []},
    {"lender": SQ, "module": "modules/eras2_quantum.py", "fragments": ["eras2"]},
]
# Classical thermodynamics and the mechanics of continua: the first and second laws on the boiling curve and for an
# ideal gas, and the Navier-Stokes equations in a pipe.  The two other observables of eras2_thermal.py (Brownian
# motion, ions drifting against diffusion) count molecules and charges.
THERMO_SESSION3 = [
    {"lender": SQ, "module": "modules/eras2_thermal.py", "fragments": ["eras2"],
     "only": ["phase.vapour_specific_heat", "heat.mechanical_equivalent_from_gas"]},
    {"lender": SQ, "module": "modules/libs_fluids.py", "fragments": ["libs_fluids"]},
]
BODIES = ("out of scope here: this row is the thermodynamics and the mechanics of continuous matter; the mechanics of "
          "bodies under gravity is the rows newton and general-relativity")
# The rows classical-electrodynamics and quantum-theory are written by hand (one borrow line per module); the
# fixture staples the same modules with the same filters.
CLASSICAL_ELECTRODYNAMICS = [
    {"lender": SQ, "module": "modules/classic_em.py", "fragments": ["classic_em"],
     "exclude": ["magnet.gyromagnetic_g_factor"]},
    {"lender": SQ, "module": "modules/eras_electromagnetism.py", "fragments": ["eras"]},
]
QUANTUM_THEORY = [
    {"lender": SQ, "module": "modules/quantum_foundations.py", "fragments": ["quantum_foundations"]},
    {"lender": SQ, "module": "modules/zenodo_quantum.py", "fragments": ["zenodo_quantum"]},
]


def gr_reasons(who, **others):
    reasons = {pack: NO_QUANTUM.format(who=who) for pack in ("atomic", "nuclear", "particle", "quantum", "cross")}
    reasons.update({pack: NO_MATTER.format(who=who) for pack in ("electromagnetism", "thermal", "devices", "matter")})
    reasons["mechanics"] = NO_INTERIOR.format(who=who)
    reasons.update(others)
    return reasons


CUT = {
    "general-relativity": {
        "take": [
            {"lender": SQ, "module": "modules/gravity.py", "fragments": ["gravity"]},
            {"lender": SQ, "module": "modules/dynamics.py", "fragments": ["dynamics"],
             "exclude": ["orbit.anomalous_acceleration"], "constants": ["c", "day", "julian_year"]},
            {"lender": SQ, "module": "modules/lorentz.py", "fragments": ["lorentz"]},
        ] + GR_NEWTONIAN_LIMIT + METRIC_ONLY,
        "reasons": gr_reasons(
            "general relativity", cosmology=INPUTS, galaxies=INPUTS,
            dynamics="out of scope: the push on the planets is Lambda c^2 r / 3, and Lambda is an input to Einstein's equations, "
                     "not a prediction; see lambda-cdm"),
    },
    "lambda-cdm": {
        "take": [
            {"lender": SQ, "module": "modules/gravity.py", "fragments": ["gravity"]},
            {"lender": SQ, "module": "modules/dynamics.py", "fragments": ["dynamics"]},
            {"lender": SQ, "module": "modules/lorentz.py", "fragments": ["lorentz"]},
            {"lender": SQ, "module": "modules/cosmology.py", "fragments": ["_shared", "cosmology"]},
            {"lender": SQ, "module": "modules/galaxies.py", "fragments": ["galaxies"]},
        ] + GR_NEWTONIAN_LIMIT + METRIC_ONLY + [
            # the status quo's own abstention: the density of dark energy is this model's fitted parameter
            {"lender": SQ, "module": "modules/unification_tests.py", "fragments": ["unification_tests"],
             "only": ["cosmo.dark_energy_density"]},
        ],
        "reasons": gr_reasons("Lambda-CDM (general relativity with cold dark matter and a cosmological constant)"),
    },
    "standard-model": {
        "take": [
            {"lender": SQ, "module": "modules/atomic.py", "fragments": ["atomic"],
             "files": ["modules/atomic_bethe.py", "modules/atomic_twoelectron.py"]},
            SM_PARTICLE,
            {"lender": SQ, "module": "modules/lorentz.py", "fragments": ["lorentz"], "only": SR, "constants": ["c"]},
        ] + SM_SESSION3,
        "reasons": {
            "gravity": NO_GRAVITY,
            "dynamics": NO_GRAVITY,
            "lorentz": NO_GRAVITY,
            "mechanics": NO_GRAVITY + "; the mechanics of bodies in bulk is not computed from it",
            "cross": NO_GRAVITY,
            "cosmology": NO_GRAVITY + ", hence no expansion history, and no dark matter or dark energy",
            "galaxies": NO_GRAVITY + " and no dark matter",
            "nuclear": "out of scope: nuclei are bound states of QCD where it cannot be expanded in its coupling; nothing here is "
                       "computed from the Standard Model (the status quo's answers are fitted models: row strong-phenomenology)",
            "particle": "out of scope: total hadronic cross sections are not computed from the Standard Model (QCD at small momentum "
                        "transfer); the status quo's answer is a fitted Regge form: row strong-phenomenology",
            "quantum": NOT_PARTICLE_SIDE,
            "electromagnetism": NO_BULK,
            "thermal": NO_BULK,
            "devices": NO_BULK,
            "matter": NO_BULK,
        },
    },
    "strong-phenomenology": {
        "take": [
            {"lender": SQ, "module": "modules/nuclear.py", "fragments": ["nuclear"]},
            {"lender": SQ, "module": "modules/nuclear_nn.py", "fragments": ["nuclear_nn"]},
            # alpha decay by tunnelling (third session, late): the answer calls the charge-radius formula of nuclear.py
            {"lender": SQ, "module": "modules/nuclear_decay.py", "fragments": ["nuclear_decay"]},
            {"lender": SQ, "module": "modules/particle.py", "fragments": ["particle"], "only": [TOTAL],
             "parameters": lambda name: name.startswith("sigma_tot_"), "constants": ["m_p", "c", "eV", "hbar"]},
            # two stated abstentions of the status quo about its own nuclear module (a mass formula has no neutron
            # density and no gamma lines)
            {"lender": SQ, "module": "modules/neutron_skin.py", "fragments": ["neutron_skin"]},
            {"lender": SQ, "module": "modules/radiation_lines.py", "fragments": ["radiation"], "constants": []},
        ],
        "reasons": {pack: "out of scope: these are fitted models of nuclei and of hadron scattering and say nothing else"
                    for pack in ("gravity", "dynamics", "lorentz", "cosmology", "galaxies", "atomic", "particle", "quantum",
                                 "electromagnetism", "mechanics", "thermal", "devices", "matter", "cross")},
    },
    "thermodynamics": {
        "take": [
            {"lender": SQ, "module": "modules/matter.py", "fragments": ["matter"]},
        ] + THERMO_SESSION3,
        "reasons": dict({pack: NO_CONSTITUENTS if pack in ("atomic", "nuclear", "particle", "quantum") else NO_FIELDS
                         for pack in ("gravity", "dynamics", "lorentz", "cosmology", "galaxies", "atomic", "nuclear", "particle",
                                      "quantum", "electromagnetism", "devices", "cross")},
                        thermal=NO_COUNTING, mechanics=BODIES),
    },
    "_patchwork": {
        "take": [
            {"lender": SQ, "module": "modules/gravity.py", "fragments": ["gravity"]},
            {"lender": SQ, "module": "modules/dynamics.py", "fragments": ["dynamics"]},
            {"lender": SQ, "module": "modules/lorentz.py", "fragments": ["lorentz"]},
            {"lender": SQ, "module": "modules/cosmology.py", "fragments": ["_shared", "cosmology"],
             "exclude": ["cosmo.primordial_spectrum"], "parameters": lambda name: name != "n_s"},
            {"lender": SQ, "module": "modules/matter.py", "fragments": ["matter"]},
            {"lender": "mond", "module": "modules/galaxies.py", "fragments": ["theory"]},
            {"lender": "liquid-drop", "module": "modules/nuclear.py", "fragments": ["theory"]},
            {"lender": "starobinsky-inflation", "module": "modules/inflation.py", "fragments": ["theory"]},
            # session 3: the sectors the parts gained, stapled with the parts' own filters
        ] + GR_NEWTONIAN_LIMIT + METRIC_ONLY + [SM_PARTICLE]
        + [take for take in SM_SESSION3 if take["module"] != "modules/classic_em.py"]      # taken whole just below
        + THERMO_SESSION3 + QUANTUM_THEORY + CLASSICAL_ELECTRODYNAMICS,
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
    own_constants = list(own.get("constants") or [])
    seen_parameters, observables, fragments, calls = [], {}, {}, []
    for take in cut["take"]:
        lender = take["lender"]
        manifest = theory_module.load_manifest(lender)
        names = [observable for observable, entry in manifest["observables"].items()
                 if entry.get("module") == take["module"] and wanted(take, observable) and observable not in own_observables]
        taken = {}
        for observable in names:
            entry = manifest["observables"][observable]
            copied = {"status": entry["status"], "module": "modules/borrowed.py", "borrows": lender}
            for key in ("approximation", "restates", "from", "status_by_eval"):
                if key in entry:
                    copied[key] = entry[key]
            note = " ".join(str(entry.get("note", "")).split())
            copied["note"] = f"borrowed unchanged from theories/{lender} ({take['module']})" + (f": {note}" if note else "")
            taken[observable] = copied
        observables.update(taken)
        everything = set(manifest["observables"][o].get("module") == take["module"] and o for o in manifest["observables"]) - {False}
        if set(names) == everything:
            calls.append(f'borrow("{lender}", "{take["module"]}")')
        else:
            calls.append(f'borrow("{lender}", "{take["module"]}", only={sorted(names)!r})')
        keep = take.get("parameters") or (lambda parameter_name: True)
        constants, parameters = [], []
        for fragment_name in take["fragments"]:
            source = fragment(lender, fragment_name)
            for constant in (take["constants"] if "constants" in take else source.get("constants") or []):
                if constant not in constants and constant not in own_constants:
                    constants.append(constant)
            for parameter in source.get("parameters") or []:
                if keep(parameter["name"]) and parameter["name"] not in seen_parameters:
                    seen_parameters.append(parameter["name"])
                    copied = dict(parameter)
                    note = " ".join(str(parameter.get("note", "")).split())
                    where = "its manifest" if fragment_name == "theory" else f"observables.d/{fragment_name}.yaml"
                    copied["note"] = f"copied from theories/{lender} ({where}). " + note
                    parameters.append(copied)
        # One fragment per take.  The harness ties a constant to the observables of the fragment that declares it
        # (an eval that forbids a constant is out of scope only for observables whose own fragment consumes it), so
        # each borrowed module keeps exactly the constants its source fragment declares, as in the lender.
        stem = Path(take["module"]).stem
        label = f"borrowed_{stem}" if lender == "status-quo" else f"borrowed_{lender.replace('-', '_')}_{stem}"
        if label in fragments:
            raise SystemExit(f"two takes of {lender}/{take['module']} in one part")
        fragments[label] = {"constants": constants, "borrows": {lender: sorted(set([take["module"]] + take.get("files", [])))},
                            "parameters": parameters, "observables": taken}

    # Everything else an eval asks for: declared, and declined with the reason of its pack.
    reasons = {}
    for eval_id in evalspec.discover():
        pack = eval_id.split("/")[0]
        _, spec = evalspec.load_spec(eval_id)
        observable = spec["observable"]
        if observable in observables or observable in own_observables or pack not in cut["reasons"]:
            continue
        if set(spec.get("forbidden_constants", [])) & set(own_constants):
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
    outputs = {HERE / "observables.d" / f"{label}.yaml": HEADER + dump(data) for label, data in fragments.items()}
    outputs.update({HERE / "observables.d" / "out_of_scope.yaml": HEADER + dump(out_of_scope),
                    HERE / "modules" / "borrowed.py": borrowed_module,
                    HERE / "modules" / "out_of_scope.py": out_module})
    return outputs


def main():
    outputs = build(HERE.name)
    # Generated fragments of an earlier cut (until session 3 there was one file, borrowed.yaml) must not linger:
    # the harness would read them next to the new ones.
    leftover = [path for path in sorted((HERE / "observables.d").glob("borrowed*.yaml")) if path not in outputs]
    stale = [str(path.relative_to(ROOT)) + " (left over)" for path in leftover]
    for path, text in outputs.items():
        if "--check" in sys.argv:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(str(path.relative_to(ROOT)))
            continue
        path.parent.mkdir(exist_ok=True)
        path.write_text(text, encoding="utf-8")
        print("wrote", path.relative_to(ROOT))
    if "--check" not in sys.argv:
        for path in leftover:
            path.unlink()
            print("removed", path.relative_to(ROOT))
    elif stale:
        sys.exit("stale (status-quo changed since the last sync): " + ", ".join(stale))


if __name__ == "__main__":
    main()
