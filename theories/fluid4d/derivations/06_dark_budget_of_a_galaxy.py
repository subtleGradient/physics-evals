"""The P5/P6 contradiction, made quantitative (README, Known failures 1).  Not used by any module, not scored.

If the extra attraction of P6 is read as the gravity of the P5 excitation bound to a galaxy, its mass inside
radius r in the low-acceleration regime is

    M_dark(r) = [nu(y) - 1] M_b  ->  M_b r / r_M,      r_M = sqrt(G M_b / a0),   y = G M_b / (r^2 a0) << 1,

and it equals the cosmic ratio Omega_dark / Omega_b times M_b at r = (Omega_dark / Omega_b) r_M.

Inputs: Omega_m and H0 from observables.d/cosmology.yaml (fitted), and the baryon density
omega_b h^2 = 0.0224 (Planck 2018; the cosmology evals supply it as an input; typed here for this
estimate only, in derivations/, which the theory cannot read at run time).

    python3 theories/fluid4d/derivations/06_dark_budget_of_a_galaxy.py
"""
import math
import pathlib

import yaml

parameters = {p["name"]: p["value"] for p in yaml.safe_load(
    (pathlib.Path(__file__).resolve().parents[1] / "observables.d" / "cosmology.yaml").read_text())["parameters"]}
C, G, PARSEC, SOLAR_MASS = 299792458.0, 6.6743e-11, 3.0856775814913673e16, 1.98841e30
OMEGA_B_H2 = 0.0224

hubble = parameters["H0_km_s_mpc"] * 1e3 / (1e6 * PARSEC)
a0 = C * hubble * math.sqrt(1 - parameters["Omega_m"]) / (2 * math.pi)
omega_b = OMEGA_B_H2 / (parameters["H0_km_s_mpc"] / 100) ** 2
cosmic_ratio = (parameters["Omega_m"] - omega_b) / omega_b
print(f"a0 = {a0:.3e} m/s^2;  Omega_b = {omega_b:.4f};  Omega_dark / Omega_b = {cosmic_ratio:.2f}")
for visible in (1e10, 1e11):
    r_m = math.sqrt(G * visible * SOLAR_MASS / a0) / (1e3 * PARSEC)
    print(f"M_b = {visible:.0e} Msun: r_M = {r_m:5.1f} kpc; bound dark mass reaches the cosmic ratio at {cosmic_ratio * r_m:5.0f} kpc; "
          f"at 300 kpc (outer radius of the lensing eval) it is {300 / r_m:4.1f} M_b, {300 / r_m / cosmic_ratio:.1f} times the cosmic ratio")
