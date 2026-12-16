#!/usr/bin/env python3
"""Writes modules/scope.py and observables.d/scope.yaml of theories/aest.

    python3 theories/aest/derivations/scope.py

Two things, generated so that they can be regenerated when evals are added:
  * every observable an eval asks for that this row does not answer is declared and declined with a one-line
    reason (drawn as OUT OF SCOPE, scored zero);
  * where the theory's authors say it reduces to Newtonian gravity, the two Newtonian answers of the mechanics
    pack are borrowed from theories/newton and declared as borrowed.
An observable whose eval forbids a constant this row consumes is left undeclared (it shows as a plain abstention).
"""
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from harness import evalspec  # noqa: E402

WHO = "AeST"
PACK_REASONS = {
    "atomic": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "nuclear": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "particle": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "radiation": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "quantum": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "matter": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "cross": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "electromagnetism": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "mechanics": "{who} has nothing of its own to say here",
    "gravity": "not computed in Skordis & Zlosnik (arXiv:2007.00082)",
    "dynamics": "not computed in Skordis & Zlosnik (arXiv:2007.00082)",
    "lorentz": "not computed in Skordis & Zlosnik (arXiv:2007.00082)"
}
OBSERVABLE_REASONS = {
    "cosmo.dark_energy_density": "the cosmological constant 'remains a freely specifiable parameter, just as in the Lambda-CDM model' (Skordis & Zlosnik, p.2)",
    "gravity.body_mean_density": "the constant of gravitation is an input of the theory, not a prediction",
    "gas.sound_speed": "no theory of gases",
    # added by fixer-2 (session 3, at the lead's word): explicit reasons where the source gives no number
    "binary.internal_acceleration_ratio": "Skordis & Zlosnik (arXiv:2007.00082) give no prediction for a wide binary in the Galactic field: the quasistatic limit is the MOND template (p.3, Eq. 6) with the interpolating function left free, and what the Galaxy's field does to a pair of stars in the theory's own field equations is not worked out in the source; neither general relativity's answer nor MOND's is borrowed",
    "cosmo.surface_brightness_dimming": "not answered in this row: the (1 + z)^4 dimming of surface brightness holds in any metric theory and the background 'resembling Lambda-CDM' (p.3) gives the angular-size distance the question needs, so {who} has an answer, Lambda-CDM's (our reading); the source does not treat surface brightness and the answer is not borrowed here",
    "cosmo.surface_brightness_matched_pairs": "the question needs how the sizes of galaxies evolve, which the source does not treat (Lambda-CDM's own row declines it for the same reason)"
}
NEWTON = "Skordis & Zlosnik (arXiv:2007.00082), requirement (i), p.1: the theory 'must return to GR (hence, Newtonian gravity)' where gradients of the potential are far above a0, as they are for planets and moons; a requirement the action is built to meet"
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
