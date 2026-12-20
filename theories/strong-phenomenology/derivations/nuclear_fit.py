#!/usr/bin/env python3
"""Fit the nuclear mass and radius coefficients of the status-quo theory on dev splits only.

    python3 theories/strong-phenomenology/derivations/nuclear_fit.py          (from the repository root)

The formulae are linear in their coefficients, so each fit is one linear least
squares.  Unweighted: experimental errors (keV) are negligible next to the model
error (MeV).  The shell closures are not fitted; they are the textbook magic
numbers.  Coefficients are rounded to the fewest significant digits that leave
the dev rms within 0.2% of the unrounded fit.  The script imports the theory's own
module, so what is fitted is exactly what is run.
"""
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "strong-phenomenology" / "modules"))
from harness import evalspec  # noqa: E402
import nuclear  # noqa: E402
from pe_theory import Abstain  # noqa: E402

CLOSURES = [2, 8, 20, 28, 50, 82, 126, 184]
MASS = ["a_volume_mev", "a_surface_mev", "a_coulomb_mev", "a_coulomb_exchange_mev", "a_symmetry_mev",
        "a_surface_symmetry_mev", "a_pairing_mev", "shell_s2_mev", "shell_s2_squared_mev", "shell_s3_mev", "shell_snp_mev"]
RADIUS = ["r0_fm", "r_size_fm", "r_isospin_fm", "r_shell_fm"]


class Context:
    def __init__(self, values, outputs=()):
        self.parameters = {"nuc_" + key: value for key, value in values.items()}
        self.outputs = {name: {} for name in outputs}


def base():
    return {f"shell_closure_{index + 1}": value for index, value in enumerate(CLOSURES)}


def design(function, names, cases):
    """Column j = the formula with coefficient j set to one and the others to zero."""
    columns = []
    for name in names:
        values = dict(base(), **{other: 0.0 for other in MASS + RADIUS}, sigma_binding_mev=0.0, sigma_radius_fm=0.0)
        values[name] = 1.0
        ctx = Context(values)
        columns.append([function(case, ctx) for case in cases])
    return np.array(columns).T


def significant(value, digits):
    return float(f"{value:.{digits}g}")


def fit(function, names, cases, target):
    matrix = design(function, names, cases)
    y = np.array([case["targets"][target] for case in cases])
    solution = np.linalg.lstsq(matrix, y, rcond=None)[0]
    best = float(np.sqrt(np.mean((matrix @ solution - y) ** 2)))
    for digits in range(2, 9):
        rounded = np.array([significant(value, digits) for value in solution])
        rms = float(np.sqrt(np.mean((matrix @ rounded - y) ** 2)))
        if rms <= 1.002 * best:
            break
    return dict(zip(names, rounded.tolist())), rms, best, digits


def cases_of(eval_id, which, minimum_a=nuclear.MIN_A):
    return [case for case in evalspec.load(eval_id).cases
            if case["split"] == which and case["inputs"]["Z"] + case["inputs"]["N"] >= minimum_a]


def main():
    mass_cases = cases_of("nuclear/ame2020-binding-energies", "dev")
    masses, rms, best, digits = fit(lambda case, ctx: nuclear.binding(case["inputs"]["Z"], case["inputs"]["N"], ctx),
                                    MASS, mass_cases, "binding_energy_mev")
    print(f"masses: {len(mass_cases)} dev nuclides, rms {rms:.4f} MeV ({digits} significant digits; unrounded {best:.4f})")
    radius_cases = cases_of("nuclear/charge-radii", "dev")
    radii, rms, best, digits = fit(lambda case, ctx: nuclear.charge_radius(case["inputs"], ctx)[0]["charge_radius_fm"],
                                   RADIUS, radius_cases, "charge_radius_fm")
    print(f"radii:  {len(radius_cases)} dev nuclei (A >= {nuclear.MIN_A}), rms {rms:.4f} fm ({digits} significant digits; unrounded {best:.4f})")
    values = dict(base(), **masses, **radii)
    values.update(sigma_binding_mev=0.0, sigma_radius_fm=0.0, sigma_mirror_mev=0.0, sigma_separation_mev=0.0, sigma_gap_mev=0.0)

    functions = {"nuclear/ame2020-binding-energies": nuclear.binding_energy, "nuclear/charge-radii": nuclear.charge_radius,
                 "nuclear/mirror-energy-differences": nuclear.mirror_difference,
                 "nuclear/separation-energies": nuclear.separation_energies, "nuclear/shell-gaps": nuclear.shell_gaps}
    keys = {"nuclear/ame2020-binding-energies": "sigma_binding_mev", "nuclear/charge-radii": "sigma_radius_fm",
            "nuclear/mirror-energy-differences": "sigma_mirror_mev", "nuclear/separation-energies": "sigma_separation_mev",
            "nuclear/shell-gaps": "sigma_gap_mev"}
    print("\nstated model errors = rms residual on the dev split (answered cases); holdout for the record")
    for eval_id, function in functions.items():
        rms = {}
        for which in ("dev", "holdout"):
            residuals, abstained = [], 0
            for case in cases_of(eval_id, which, 0):
                try:
                    outputs = function(case["inputs"], Context(values, case["targets"]))[0]
                except Abstain:
                    abstained += 1
                    continue
                residuals += [outputs[name] - case["targets"][name] for name in case["targets"]]
            rms[which] = (float(np.sqrt(np.mean(np.square(residuals)))), len(residuals), abstained)
        values[keys[eval_id]] = significant(rms["dev"][0], 2)
        print(f"{eval_id:36s} dev rms {rms['dev'][0]:.4f} (n={rms['dev'][1]}, abstained {rms['dev'][2]})  "
              f"holdout rms {rms['holdout'][0]:.4f} (n={rms['holdout'][1]}, abstained {rms['holdout'][2]})  -> {keys[eval_id]} = {values[keys[eval_id]]}")
    print()
    for key, value in values.items():
        print(f"nuc_{key}: {value}")


if __name__ == "__main__":
    main()
