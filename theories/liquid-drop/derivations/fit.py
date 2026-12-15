#!/usr/bin/env python3
"""Fit the liquid-drop parameters on the dev splits only, and report the holdout.

    python3 theories/liquid-drop/derivations/fit.py          (from the repository root)

Steps
  1. r0 from the dev split of nuclear/charge-radii: least squares of  r_rms = sqrt(3/5) r0 A^(1/3).
  2. a_volume, a_surface, a_asymmetry, a_pairing from the dev split of
     nuclear/ame2020-binding-energies by linear least squares, with the Coulomb
     coefficient fixed by r0:  a_c = (3/5) e^2 / (4 pi eps0 r0).
  3. the stated model errors: rms residual on the dev split of each eval.
All fits are unweighted: the experimental errors (keV) are negligible next to the
model error (MeV), so every nuclide is one equally uncertain test of the formula.
For comparison the script also fits the textbook five-coefficient form with a free
Coulomb coefficient; the theory does not use it.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from harness import constants, evalspec  # noqa: E402

E2_MEV_FM = constants.CONSTANTS["e"][0] ** 2 / (4 * math.pi * constants.CONSTANTS["epsilon_0"][0]) / (1e6 * constants.CONSTANTS["eV"][0]) / 1e-15


def dev(eval_id):
    text = subprocess.run([str(ROOT / "pe"), "dev-data", eval_id], capture_output=True, text=True, check=True).stdout
    return json.loads(text)["cases"]


def split(eval_id, which):
    return [case for case in evalspec.load(eval_id).cases if case["split"] == which]


def significant(value, digits):
    return float(f"{value:.{digits}g}")


def terms(z, n):
    a = z + n
    parity = lambda k: np.cos(np.pi * k)
    return np.column_stack([a, -a ** (2 / 3), -(n - z) ** 2 / a, (parity(z) + parity(n)) / 2 / np.sqrt(a)]), -z * z / a ** (1 / 3)


def main():
    radii = dev("nuclear/charge-radii")
    a = np.array([case["inputs"]["Z"] + case["inputs"]["N"] for case in radii], float)
    r = np.array([case["targets"]["charge_radius_fm"] for case in radii])
    shape = math.sqrt(3 / 5) * a ** (1 / 3)
    r0 = significant(float(shape @ r / (shape @ shape)), 4)
    sigma_radius = significant(float(np.sqrt(np.mean((r0 * shape - r) ** 2))), 2)
    print(f"r0_fm = {r0}   (dev radii: {len(radii)}, rms {sigma_radius} fm)")
    a_c = 3 / 5 * E2_MEV_FM / r0
    print(f"derived Coulomb coefficient a_c = {a_c:.4f} MeV")

    masses = dev("nuclear/ame2020-binding-energies")
    z = np.array([case["inputs"]["Z"] for case in masses], float)
    n = np.array([case["inputs"]["N"] for case in masses], float)
    b = np.array([case["targets"]["binding_energy_mev"] for case in masses])
    design, coulomb = terms(z, n)
    solution = np.linalg.lstsq(design, b - a_c * coulomb, rcond=None)[0]
    rounded = [significant(value, 5) for value in solution]
    residual = design @ np.array(rounded) + a_c * coulomb - b
    names = ["a_volume_mev", "a_surface_mev", "a_asymmetry_mev", "a_pairing_mev"]
    for name, value in zip(names, rounded):
        print(f"{name} = {value}")
    print(f"dev masses: {len(masses)}, rms {np.sqrt(np.mean(residual ** 2)):.3f} MeV "
          f"(unrounded {np.sqrt(np.mean((design @ solution + a_c * coulomb - b) ** 2)):.3f})")

    free = np.linalg.lstsq(np.column_stack([design, coulomb]), b, rcond=None)[0]
    print(f"for comparison, free Coulomb coefficient: a_c = {free[4]:.4f} (r0 equivalent {3 / 5 * E2_MEV_FM / free[4]:.4f} fm), "
          f"dev rms {np.sqrt(np.mean((np.column_stack([design, coulomb]) @ free - b) ** 2)):.3f} MeV; coefficients {np.round(free, 4)}")

    parameters = dict(zip(names, rounded), r0_fm=r0)

    def binding(zz, nn):
        aa = zz + nn
        if aa == 1:
            return 0.0
        row, coul = terms(np.array([float(zz)]), np.array([float(nn)]))
        return float(row[0] @ np.array(rounded) + a_c * coul[0])

    def predict(eval_id, case):
        zz, nn = case["inputs"]["Z"], case["inputs"]["N"]
        out = {}
        for name in case["targets"]:
            if name == "binding_energy_mev":
                out[name] = binding(zz, nn)
            elif name == "charge_radius_fm":
                out[name] = math.sqrt(3 / 5) * r0 * (zz + nn) ** (1 / 3)
            elif name == "mirror_difference_mev":
                out[name] = binding(zz, nn) - binding(nn, zz)
            elif name == "s_n_mev":
                out[name] = binding(zz, nn) - binding(zz, nn - 1)
            elif name == "s_p_mev":
                out[name] = binding(zz, nn) - binding(zz - 1, nn)
            elif name == "gap_2n_mev":
                out[name] = 2 * binding(zz, nn) - binding(zz, nn - 2) - binding(zz, nn + 2)
            elif name == "gap_2p_mev":
                out[name] = 2 * binding(zz, nn) - binding(zz - 2, nn) - binding(zz + 2, nn)
        return out

    print("\nstated model errors = rms residual on the dev split; holdout shown for the record")
    for eval_id, key in (("nuclear/ame2020-binding-energies", "sigma_binding_mev"), ("nuclear/charge-radii", "sigma_radius_fm"),
                         ("nuclear/mirror-energy-differences", "sigma_mirror_mev"), ("nuclear/separation-energies", "sigma_separation_mev"),
                         ("nuclear/shell-gaps", "sigma_gap_mev"), ("nuclear/light-nuclei-binding", None)):
        rms = {}
        for which in ("dev", "holdout"):
            residuals = []
            for case in split(eval_id, which):
                prediction = predict(eval_id, case)
                residuals += [prediction[name] - case["targets"][name] for name in case["targets"]]
            rms[which] = float(np.sqrt(np.mean(np.square(residuals))))
        if key:
            parameters[key] = significant(rms["dev"], 2)
        print(f"{eval_id:40s} dev rms {rms['dev']:.4f}  holdout rms {rms['holdout']:.4f}" + (f"   -> {key} = {parameters[key]}" if key else "   (not fitted; sigma_binding_mev is used)"))
    # excitation energies: nothing is fitted except the stated error, the rms of ln(model / measured) on the dev split
    sys.path.insert(0, str(ROOT / "sdk" / "python"))
    sys.path.insert(0, str(ROOT / "theories" / "liquid-drop" / "modules"))
    import nuclear

    measured = {name: constants.CONSTANTS[name][0] for name in ("e", "epsilon_0", "eV", "hbar", "c", "m_p", "m_n")}
    fitted = dict(parameters, sigma_excitation_fraction=0.0)

    class Context:
        constants, parameters = measured, fitted

    logs = {}
    for which in ("dev", "holdout"):
        logs[which] = np.array([math.log(nuclear.excitation_energy(case["inputs"], Context())[0]["excitation_energy_mev"]
                                         / case["targets"]["excitation_energy_mev"]) for case in split("nuclear/excitation-energies", which)])
    parameters["sigma_excitation_fraction"] = significant(float(np.sqrt(np.mean(logs["dev"] ** 2))), 2)
    print(f"nuclear/excitation-energies: rms ln(model/measured) dev {np.sqrt(np.mean(logs['dev'] ** 2)):.3f} (median ratio {math.exp(np.median(logs['dev'])):.2f}), "
          f"holdout {np.sqrt(np.mean(logs['holdout'] ** 2)):.3f}   -> sigma_excitation_fraction = {parameters['sigma_excitation_fraction']}")
    print("\n" + json.dumps(parameters, indent=1))


if __name__ == "__main__":
    main()
