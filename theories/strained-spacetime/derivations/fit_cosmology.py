#!/usr/bin/env python3
"""Fit of the three numbers of the strained-spacetime background: a0, Omega_m, H0.

    python3 theories/strained-spacetime/derivations/fit_cosmology.py > theories/strained-spacetime/derivations/fit_cosmology.out

Rule (evals/cosmology/fit_tools.py, the same for every theory of the pack): the free parameters
are fitted jointly to every counted cosmology eval this theory answers, with the harness's own
chi2 of the answers of modules/cosmology.py.

Reported: the best fit; the profile of chi2 along x = 1/a0 (x -> 0 is flat Lambda-CDM); the same
with the authors' own printed values (a0 = 1.97, psi = 10.1: arXiv:0903.4096v2 Eq. 35, fitted by
them to 307 supernovae), H0 re-fitted; the fit to the supernova evals alone.
"""
import sys
from pathlib import Path

import numpy as np
from scipy import optimize

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evals" / "cosmology"))
import fit_tools  # noqa: E402

NAMES = ("a0_scale_factor_today", "Omega_m", "H0_km_s_mpc")
AUTHORS_A0, AUTHORS_PSI = 1.97, 10.1          # Eq. (35), p.16


def authors_omega_m():
    """psi = 8 kappa rho_0 a0^3 / (3 B) (Eq. 34): E^2 is proportional to 3 (zeta^2 - 1)^2 + psi zeta^3, zeta = (1+z)/a0."""
    zeta = 1 / AUTHORS_A0
    matter, elastic = AUTHORS_PSI * zeta ** 3, 3 * (zeta ** 2 - 1) ** 2
    return matter / (matter + elastic)


def main():
    theory = fit_tools.TheoryUnderFit("strained-spacetime")
    loaded, counted = fit_tools.cosmology_evals()
    fitted_on = [eval_id for eval_id in counted if theory.chi2(loaded[eval_id]) is not None]
    supernovae = [eval_id for eval_id in fitted_on if "nodes" in eval_id]

    def objective(x, omega_m, h0, evals=fitted_on):
        if not (0.0 < x < 0.999 and 0.01 < omega_m < 0.99 and 40.0 < h0 < 100.0):
            return 1e12
        try:
            return sum(theory.chi2(loaded[eval_id], a0_scale_factor_today=1 / x, Omega_m=omega_m, H0_km_s_mpc=h0)[0] for eval_id in evals)
        except Exception:
            return 1e12

    def profile(x, evals=fitted_on, start=(0.3, 68.0)):
        found = optimize.minimize(lambda p: objective(x, p[0], p[1], evals), start, method="Nelder-Mead",
                                  options={"xatol": 1e-6, "fatol": 1e-6, "maxiter": 3000})
        return found.x, found.fun

    print(f"joint fit on {', '.join(fitted_on)}")
    print("\nprofile of chi2 along x = 1/a0 (Omega_m and H0 re-fitted at each value; x -> 0 is flat Lambda-CDM):")
    grid = [1e-4, 1e-3, 0.003, 0.005, 0.007, 0.01, 0.013, 0.017, 0.02, 0.03, 0.05, 0.1, 0.2, 0.3, 0.4, 1 / AUTHORS_A0]
    rows, start = [], (0.3, 68.0)
    for x in grid:
        point, value = profile(x, start=start)
        start = tuple(point)
        rows.append((x, point, value))
        print(f"  x = {x:7.4f}  a0 = {1 / x:9.2f}   Omega_m = {point[0]:.4f}  H0 = {point[1]:.3f}   chi2 = {value:10.2f}")
    best_row = min(rows, key=lambda row: row[2])
    free = optimize.minimize(lambda p: objective(*p), [best_row[0], *best_row[1]], method="Nelder-Mead",
                             options={"xatol": 1e-8, "fatol": 1e-8, "maxiter": 8000})
    best, minimum = free.x, free.fun
    lcdm = rows[0]
    print(f"\n  all three free:  x = {best[0]:.5f} (a0 = {1 / best[0]:.2f})   Omega_m = {best[1]:.4f}   H0 = {best[2]:.3f}   chi2 = {minimum:.2f}")
    print(f"  Lambda-CDM limit (x = {lcdm[0]}): chi2 = {lcdm[2]:.2f};  Delta chi2 for the one extra number = {lcdm[2] - minimum:.2f}")

    share = fit_tools.ROUNDING_TOLERANCE / 3
    a0_declared = fit_tools.fewest_decimals(1 / best[0], lambda value: profile(1 / value, start=(best[1], best[2]))[1] - minimum, share)

    def best_h0(omega_m):
        found = optimize.minimize_scalar(lambda h0: objective(1 / a0_declared, omega_m, h0), bounds=(best[2] - 5.0, best[2] + 5.0),
                                         method="bounded", options={"xatol": 1e-7})
        return found.x, found.fun

    omega_there = profile(1 / a0_declared, start=(best[1], best[2]))[0][0]
    omega_declared = fit_tools.fewest_decimals(omega_there, lambda value: best_h0(value)[1] - minimum, 2 * share)
    h0_declared = fit_tools.fewest_decimals(best_h0(omega_declared)[0], lambda value: objective(1 / a0_declared, omega_declared, value) - minimum, 3 * share)
    declared = [a0_declared, omega_declared, h0_declared]
    print("  declared (rounded): " + ", ".join(f"{name} = {value}" for name, value in zip(NAMES, declared))
          + f"   (chi2 rises by {objective(1 / declared[0], declared[1], declared[2]) - minimum:.3f})")
    omega_r = float(radiation_density(theory, declared[2]))
    print(f"  elastic share of the energy today: {1 - declared[1] - omega_r:.4f};  its radiation-like early part, as a multiple of the"
          f" photon+neutrino density: {(1 - declared[1] - omega_r) / (declared[0] ** 2 - 1) ** 2 / omega_r:.3f}")
    c_km_s = theory.constants["c"] / 1000
    bulk = 16 * (1 - declared[1] - omega_r) * (declared[2] / c_km_s) ** 2 / (3 * (1 - 1 / declared[0] ** 2) ** 2)
    print(f"  bulk modulus B = {bulk:.3e} Mpc^-2   (the paper's Eq. 39, from its supernova fit: (3 +- 2)e-7 Mpc^-2)")

    omega_authors = authors_omega_m()
    found = optimize.minimize_scalar(lambda h0: objective(1 / AUTHORS_A0, omega_authors, h0), bounds=(40.0, 100.0), method="bounded")
    print(f"\nthe authors' printed values, a0 = {AUTHORS_A0}, psi = {AUTHORS_PSI} (Omega_m = {omega_authors:.4f}), H0 re-fitted to {found.x:.2f}:"
          f"  chi2 = {found.fun:.2f} on the same evals")
    for eval_id in fitted_on:
        value, freedom = theory.chi2(loaded[eval_id], a0_scale_factor_today=AUTHORS_A0, Omega_m=omega_authors, H0_km_s_mpc=found.x)
        print(f"    {eval_id:38s} chi2 = {value:12.2f}  dof = {freedom}")

    late = optimize.minimize(lambda p: objective(p[0], p[1], 70.0, supernovae), [0.4, 0.4], method="Nelder-Mead",
                             options={"xatol": 1e-6, "fatol": 1e-6, "maxiter": 4000})
    at_authors = objective(1 / AUTHORS_A0, omega_authors, 70.0, supernovae)
    lcdm_sn = optimize.minimize(lambda p: objective(1e-4, p[0], 70.0, supernovae), [0.3], method="Nelder-Mead")
    print(f"\nsupernova evals alone ({', '.join(supernovae)}; H0 is profiled by those evals):")
    print(f"  best: a0 = {1 / late.x[0]:.3f}  Omega_m = {late.x[1]:.4f}  chi2 = {late.fun:.2f};   at the authors' values: chi2 = {at_authors:.2f};"
          f"   Lambda-CDM limit: Omega_m = {lcdm_sn.x[0]:.4f}  chi2 = {lcdm_sn.fun:.2f}")

    values = dict(zip(NAMES, declared))
    shifted = {"a0_scale_factor_today": declared[0] * 0.7, "Omega_m": declared[1] + 0.02, "H0_km_s_mpc": declared[2] + 1.0}
    fit_tools.report(theory, loaded, fitted_on, shifted, **values)


def radiation_density(theory, h0):
    """Omega_r at the given H0, as the theory's own module computes it (black body at T_cmb, N_eff)."""
    import pe_cosmology
    return pe_cosmology.blackbody_density_parameter(theory.constants["T_cmb"], theory.constants) \
        * (1 + pe_cosmology.neutrino_to_photon_density(theory.parameters["N_eff"])) / (h0 / 100) ** 2


if __name__ == "__main__":
    main()
