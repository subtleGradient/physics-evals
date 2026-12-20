#!/usr/bin/env python3
"""Writes modules/scope.py and observables.d/scope.yaml of theories/timescape.

    python3 theories/timescape/derivations/scope.py

Two things, generated so that they can be regenerated when evals are added:
  * every observable an eval asks for that this row does not answer is declared and declined with a one-line
    reason (drawn as OUT OF SCOPE, scored zero);
  * nothing is borrowed here (turn 5: no bolt-ons); the Newtonian answers of the mechanics pack are declined.
An observable whose eval forbids a constant this row consumes is left undeclared (it shows as a plain abstention).
"""
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from harness import evalspec  # noqa: E402

WHO = "timescape"
PACK_REASONS = {
    "atomic": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "nuclear": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "particle": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "radiation": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "quantum": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "matter": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "cross": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "electromagnetism": "{who} is a classical theory of gravity and cosmology; it has no theory of matter, of light quanta or of quantum measurement, and neither denies nor reinterprets entanglement",
    "galaxies": "{who} keeps non-baryonic dark matter in galaxies (Wiltshire 2007, abstract, p.1) and states no law for how it is distributed",
    "mechanics": "{who} has nothing of its own to say here",
    "gravity": "for an isolated system the theory is general relativity (Wiltshire 2007, abstract, p.1: 'purely in general relativity'): it changes how the universe is averaged, not the field equations; those answers are the row general-relativity's, which this row extends, and are not repeated here",
    "dynamics": "for an isolated system the theory is general relativity (Wiltshire 2007, abstract, p.1: 'purely in general relativity'): it changes how the universe is averaged, not the field equations; those answers are the row general-relativity's, which this row extends, and are not repeated here",
    "lorentz": "for an isolated system the theory is general relativity (Wiltshire 2007, abstract, p.1: 'purely in general relativity'): it changes how the universe is averaged, not the field equations; those answers are the row general-relativity's, which this row extends, and are not repeated here",
    "cosmology": "the printed tracker solution (Dam, Heinesen & Wiltshire 2017, App. A) has no radiation era; the early universe of the theory needs Duley, Nazer & Wiltshire 2013, not on this machine"
}
OBSERVABLE_REASONS = {
    "cosmo.dark_energy_density": "the theory has no dark energy: what Lambda-CDM fits as a vacuum density is for it 'a misidentification' of gravitational energy (Wiltshire 2007, abstract, p.1); it predicts no number for this question",
    "orbit.anomalous_acceleration": "general relativity's answer here is the push of the cosmological constant, which this theory does not have; the effect of the average expansion on a bound system is not computed in the sources",
    "gravity.body_mean_density": "the constant of gravitation is an input of general relativity, not a prediction",
    "gas.sound_speed": "no theory of gases",
    # added by fixer-1 (session 3): the pack reasons above are false for these two questions
    "cosmo.time_dilation": "not answered in this row: {who} is a metric theory with light on null geodesics, so an interval should stretch with the observed redshift as in general relativity (our reading; the sources on this machine do not treat supernova light curves), and no module for it has been written",
    "cosmo.surface_brightness_dimming": "not answered in this row: the (1 + z)^4 dimming of surface brightness holds in any metric theory and the tracker solution gives the angular-size distance the question needs, so {who} has an answer (our reading; the sources on this machine do not treat the Tolman test); no module for it has been written",
    "cosmo.surface_brightness_matched_pairs": "not answered in this row: the (1 + z)^4 dimming of surface brightness holds in any metric theory and the tracker solution gives the angular-size distance the question needs, so {who} has an answer (our reading; the sources on this machine do not treat the Tolman test); no module for it has been written",
    "binary.internal_acceleration_ratio": "not answered in this row: for a bound pair of stars the theory is general relativity (Wiltshire 2007, abstract, p.1: 'purely in general relativity'), whose answer is the row general-relativity's; it is not borrowed here"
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
