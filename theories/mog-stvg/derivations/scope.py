#!/usr/bin/env python3
"""Writes modules/scope.py and observables.d/scope.yaml of theories/mog-stvg.

    python3 theories/mog-stvg/derivations/scope.py

Two things, generated so that they can be regenerated when evals are added:
  * every observable an eval asks for that this row does not answer is declared and declined with a one-line
    reason (drawn as OUT OF SCOPE, scored zero);
  * nothing is borrowed (turn 5: no bolt-ons); where the source asserts agreement with Newton or with general
    relativity without computing it, the cell is declined with that reason.
An observable whose eval forbids a constant this row consumes is left undeclared (it shows as a plain abstention).
"""
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from harness import evalspec  # noqa: E402

WHO = "STVG"
PACK_REASONS = {
    "atomic": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "nuclear": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "particle": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "radiation": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "quantum": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "matter": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "cross": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "electromagnetism": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "cosmology": "the cosmology of Moffat 2005, Sect. 8 (pp.15-18) is a Friedmann equation with functions G(t), omega(t), mu(t) left to be determined; no distance law or expansion history is printed",
    "gravity": "not stated in the sources on this machine (Moffat 2005; Brownstein & Moffat 2007), which give bounds on a free coupling for Mercury and for light deflection only",
    "dynamics": "not stated in the sources on this machine (Moffat 2005; Brownstein & Moffat 2007)",
    "lorentz": "not stated in the sources on this machine (Moffat 2005; Brownstein & Moffat 2007)",
    "mechanics": "{who} has nothing of its own to say here: below 100 AU its law becomes Newton's (Moffat 2005, Eq. (84), p.14), with no values of M0 and r0 for the Sun in the sources here; Newton's answers are the row newton's"
}
OBSERVABLE_REASONS = {
    # turn 5: until then general relativity's answers, borrowed (from the old reference row, now retired) on the source's assertions of agreement
    "orbit.perihelion_advance": "Moffat 2005 (arXiv:gr-qc/0506021), Eqs. (70)-(71), p.11: with G = G0 and the vector coupling below the bound (71) the advance of Mercury is 'in agreement with GR', a statement of consistency under a bound on a free coupling, not a calculation; general relativity's answer is the row general-relativity's",
    "light.deflection": "Moffat 2005, Eq. (74), p.12: with G = G0 the solar deflection is general relativity's 'within the experimental errors', a statement of consistency, not a calculation with solar values of M0 and r0, which the sources here do not give",
    "binary.orbital_decay": "Moffat 2005, p.12, asserts that 'the STVG gravitational wave radiation formula ... will approximate closely the GR formula' without deriving it",
    "freefall.eotvos_parameter": "Moffat 2005, p.12: agreement with the Eotvos experiments holds 'for a sufficiently small' vector coupling, a bound on a free parameter, not a computed number",
    "gravity.body_mean_density": "the constant of gravitation G_0 is an input of the theory, not a prediction",
    "gas.sound_speed": "no theory of gases",
    "gravity.constant_drift": "the theory lets G vary in time (abstract, p.1) but the sources on this machine print no rate for today",
    # added by fixer-2 (session 3, at the lead's word): an explicit reason where the sources give no number
    "binary.internal_acceleration_ratio": "the sources on this machine give no prediction for a wide binary in the Galactic field: the law (54) of Moffat 2005 is Newton's below 100 AU (Eq. 84, p.14), and beyond that it needs M0 and r0, which are printed for galaxies and clusters and are, by the authors' own statement, not universal; none is given for a pair of stars thousands of AU apart",
    # added by fixer-1 (session 3): the pack reason (no expansion history printed) is beside the point for this question
    "cosmo.time_dilation": "not answered in this row: {who} is a metric theory with light on null geodesics, so an interval should stretch with the observed redshift as in general relativity (our reading; Moffat 2005 does not treat supernova light curves), and no module for it has been written"
}
NEWTON = None
NEWTON_OBSERVABLES = ["orbit.distance_from_period", "gravity.surface_fall_from_orbit"]


def own_manifest():
    observables, constants = {}, []
    for path in [HERE / "theory.yaml"] + sorted((HERE / "observables.d").glob("*.yaml")):
        if path.name == "scope.yaml":
            continue
        data = yaml.safe_load(path.read_text()) or {}
        observables.update(data.get("observables") or {})
        constants += data.get("constants") or []
    return observables, set(constants)


def main():
    answered, constants = own_manifest()
    fragment = {"observables": {}}
    lines = ['"""Generated by derivations/scope.py; do not edit."""', "from pe_theory import Abstain, borrow, observable", ""]
    if NEWTON:
        newton = yaml.safe_load((ROOT / "theories" / "newton" / "observables.d" / "mechanics.yaml").read_text())
        fragment["borrows"] = {"newton": ["modules/mechanics.py"]}
        for name in NEWTON_OBSERVABLES:
            entry = dict(newton["observables"][name])
            entry.update(module="modules/scope.py", borrows="newton", status="postulated")
            entry["from"] = [NEWTON] + list(entry.get("from", []))
            fragment["observables"][name] = entry
        lines.append(f'borrow("newton", "modules/mechanics.py", only={NEWTON_OBSERVABLES!r})')
        lines.append("")
    reasons = {}
    for eval_id in evalspec.discover():
        pack = eval_id.split("/")[0]
        _, spec = evalspec.load_spec(eval_id)
        name = spec["observable"]
        if name in answered or name in fragment["observables"] or name in reasons:
            continue
        if set(spec.get("forbidden_constants", [])) & constants:
            continue
        reason = OBSERVABLE_REASONS.get(name) or PACK_REASONS.get(pack)
        if reason:
            reasons[name] = "out of scope: " + reason.format(who=WHO)
    for name, reason in sorted(reasons.items()):
        fragment["observables"][name] = {"status": "derived", "module": "modules/scope.py", "note": reason}
    lines.append("REASONS = {")
    lines += [f"    {name!r}:\n        {reason!r}," for name, reason in sorted(reasons.items())]
    lines += ["}", "", "", "def decline(reason):", "    def answer(inputs, ctx):", "        raise Abstain(reason)", "    return answer", "", "",
              "for name, reason in REASONS.items():", "    observable(name)(decline(reason))"]
    (HERE / "observables.d").mkdir(exist_ok=True)
    (HERE / "observables.d" / "scope.yaml").write_text(
        "# Generated by derivations/scope.py; do not edit.\n" + yaml.safe_dump(fragment, sort_keys=False, width=120, allow_unicode=True))
    (HERE / "modules" / "scope.py").write_text("\n".join(lines) + "\n")
    print(f"declined {len(reasons)} observables; borrowed from newton: {NEWTON_OBSERVABLES if NEWTON else []}")


if __name__ == "__main__":
    main()
