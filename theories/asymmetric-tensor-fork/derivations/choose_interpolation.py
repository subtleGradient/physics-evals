"""Which smooth interpolation between the model's two zones?  Dev split of galaxies/sparc-rotation-curves only.

Run from the repository root:  ./pe dev-data galaxies/sparc-rotation-curves | python3 theories/asymmetric-tensor-fork/derivations/choose_interpolation.py

a0 is the model's own, c^2 / (2 pi R_h0) with the author's R_h0 = 4200.4 Mpc; no number is fitted here.
Only the functional form is chosen, among forms with no parameter, by the median chi^2/n on the dev split.
The output is recorded in choose_interpolation.out and the choice is declared as a charge in theory.yaml.
"""
import json
import math
import sys

import numpy as np

C, PC, R_H0_MPC = 299792458.0, 3.0856775814913673e16, 4200.4
A0 = C ** 2 / (2 * math.pi * R_H0_MPC * 1e6 * PC)
KPC = 1e3 * PC

FORMS = {
    "abrupt, pointwise (original, local reading)": lambda y: np.maximum(1.0, 1.0 / np.sqrt(y)),
    "quadrature, nu = sqrt(1 + 1/y)": lambda y: np.sqrt(1.0 + 1.0 / y),
    "simple, nu = 1/2 + sqrt(1/4 + 1/y)": lambda y: 0.5 + np.sqrt(0.25 + 1.0 / y),
    "standard, nu = sqrt((1 + sqrt(1 + 4/y^2)) / 2)": lambda y: np.sqrt((1.0 + np.sqrt(1.0 + 4.0 / y ** 2)) / 2.0),
    "exponential, nu = 1/(1 - exp(-sqrt(y)))  (McGaugh et al. 2016)": lambda y: 1.0 / (-np.expm1(-np.sqrt(y))),
}


def speed(inputs, nu):
    gas, disk, bulge = (np.asarray(inputs[k], dtype=float) for k in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    v2 = gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    v2 = np.maximum(v2, 1.0) * 1e6
    r = np.asarray(inputs["radius_kpc"], dtype=float) * KPC
    return np.sqrt(nu(v2 / r / A0) * v2) / 1e3


def main():
    data = json.load(sys.stdin)
    cases = data["cases"] if isinstance(data, dict) else data
    print(f"a0 = {A0:.4e} m/s^2 (c^2 / 2 pi R_h0, R_h0 = {R_H0_MPC} Mpc); {len(cases)} dev galaxies")
    for name, nu in FORMS.items():
        per_case = []
        pooled = 0.0
        n_all = 0
        for case in cases:
            model = speed(case["inputs"], nu)
            target = np.asarray(case["targets"]["v_circ_kms"], dtype=float)
            cov = np.asarray(case["cov"]["v_circ_kms"], dtype=float)
            residual = np.log10(model) - np.log10(target) if False else model - target
            chi2 = float(residual @ np.linalg.solve(cov, residual))
            per_case.append(chi2 / len(target))
            pooled += chi2
            n_all += len(target)
        print(f"{name:70s} median chi2/n = {np.median(per_case):6.3f}   pooled chi2/dof = {pooled / n_all:7.3f}")


if __name__ == "__main__":
    main()
