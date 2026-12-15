#!/usr/bin/env python3
"""Write data/system.yaml for PSR J0737-3039A/B from the numbers published by Kramer et al. (2021).

Every published number below was read from the 'pdftotext -layout' rendering of the PDF; the
patterns in CHECKS must match that rendering, so a transcription error fails here.  The three
derived entries (periastron advance without the spin-orbit term, spin precession of B, orbital
decay due to radiation) are computed here from published numbers, as described in SOURCES.md.
Run: python3 build_data.py
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_tools"))
import pdfcheck  # noqa: E402

PDF = "38_reference-pdfs-4-invalidation-suite/2112.06795_Kramer-double-pulsar-strong-field.pdf"

CHECKS = {
    "Table IV: Pb": r"Orbital period, Pb \(day\)\s+0\.1022515592973\(10\)",
    "Table IV: x": r"Projected semimajor axis, x \(s\)\s+1\.415028603\(92\)",
    "Table IV: eT": r"Eccentricity \(Kepler equation\), eT\s+0\.087777023\(61\)",
    "Table IV: omega-dot": r"Periastron advance, ω̇ \(deg yr−1 \) #\s+16\.899323\(13\)",
    "Table IV: Pb-dot": r"Change of orbital period, \S+\s+−1\.247920\(78\)×10−12",
    "Table IV: gamma": r"Einstein delay amplitude, γE \(ms\)\s+0\.384045\(94\)",
    "Table IV: r": r"Range of Shapiro delay, r \(µs\)\s+6\.162\(21\)",
    "Table IV: sin i": r"sin i = 1 − exp\(−zs \)\s+0\.999936\(\+9/−10\)",
    "Table IV: delta_theta": r"Relativistic deformation of orbit, δθ\s+13\(13\)×10−6",
    "Table IV: mA": r"Mass of pulsar A, mA \(M\S*\s*\)∗\s+1\.338185\(\+12/−14\)",
    "Table IV: mB": r"Mass of pulsar B, mB \(M\S*\s*\)∗\s+1\.248868\(\+13/−11\)",
    "Eq. (35): Lense-Thirring term": r"ω̇ LT,A = −4\.83\(\+29/−35\) × 10−4 deg yr−1",
    "Eq. (44): Pb-dot from gravitational waves": r"= −1\.247782\(79\) × 10−12",
    "Eq. (41): external Pb-dot": r"= −1\.68\(\+11/−10\) × 10−16",
    "Eq. (43): mass-loss Pb-dot": r"= 2\.9\(2\) × 10−17",
    "Sec. VI A: mass ratio": r"R ≡ mA /mB = 1\.0714\(11\)",
    "Table V: spin precession obs/GR": r"0\.94\(13\)∗",
    "footnote: nominal solar mass parameter": r"\(GM\S*\)N ≡ 1\.3271244 × 1026 cm3 s−2",
}

C = 299792458.0                     # m/s, exact
GM_SUN = 1.3271244e20               # m^3 s^-2, IAU 2015 nominal (1.3271244e26 cm^3 s^-2 in the paper)
DAY, YEAR, DEG = 86400.0, 365.25 * 86400.0, math.pi / 180.0

PB_DAY, E, X = 0.1022515592973, 0.087777023, 1.415028603
OMDOT, OMDOT_ERR = 16.899323, 0.000013                 # deg/yr, observed
OMDOT_LT, LT_UP, LT_DOWN = -4.83e-4, 0.29e-4, 0.35e-4  # deg/yr: -4.83(+29/-35)e-4
M_A, M_B = 1.338185, 1.248868                          # solar masses, published (used ONLY to undo the
SPIN_RATIO, SPIN_RATIO_ERR = 0.94, 0.13                # normalisation of the spin-precession ratio)


def main():
    n = pdfcheck.require(PDF, CHECKS)

    # 1. periastron advance of two non-rotating bodies = observed - spin-orbit (Lense-Thirring) term of A.
    #    A larger (less negative) LT term means a smaller corrected value, so the error bars swap sides.
    omdot = OMDOT - OMDOT_LT
    omdot_up = math.hypot(OMDOT_ERR, LT_DOWN)
    omdot_down = math.hypot(OMDOT_ERR, LT_UP)

    # 2. spin precession of B: the paper quotes only observed / GR = 0.94(13) (measured by Breton et
    #    al. 2008).  The GR value for the published masses (Barker & O'Connell 1975) undoes the ratio.
    nb = 2.0 * math.pi / (PB_DAY * DAY)
    beta2 = (GM_SUN * (M_A + M_B) * nb) ** (2.0 / 3.0) / C ** 2
    xa, xb = M_A / (M_A + M_B), M_B / (M_A + M_B)
    omega_b_gr = nb * beta2 / (1.0 - E * E) * xa * (4.0 * xb + 3.0 * xa) / 2.0 / (DEG / YEAR)   # deg/yr
    omega_b, omega_b_err = SPIN_RATIO * omega_b_gr, SPIN_RATIO_ERR * omega_b_gr

    # 3. orbital decay due to gravitational radiation: published chain, checked here
    pbdot_obs, pbdot_ext, pbdot_mdot = -1.247920e-12, -1.68e-16, 2.9e-17
    pbdot_gw = pbdot_obs - pbdot_ext - pbdot_mdot
    assert abs(pbdot_gw - (-1.247782e-12)) < 1.5e-18, pbdot_gw

    text = f"""# PSR J0737-3039A/B (the double pulsar).  Written by ../build_data.py; provenance in ../SOURCES.md.
# Source: M. Kramer et al., Phys. Rev. X 11 (2021) 041050, arXiv:2112.06795, Table IV, Table V, Sec. V-VI.
# Body 1 is pulsar A (the timed pulsar), body 2 is pulsar B.
gm_sun_nominal_m3_s2: 1.3271244e+20     # IAU 2015 nominal value (paper, footnote to Eqs. 36-37); only sets the unit of the reported masses
keplerian:
  Pb_day: {PB_DAY!r}      # (10) in the last digits
  e: {E!r}                # (61); the time eccentricity e_T
  x_s: {X!r}              # (92)
observables:
  # observed 16.899323(13) minus the spin-orbit (Lense-Thirring) contribution of pulsar A, -4.83(+29/-35)e-4 (Eq. 35)
  - {{name: omega_dot, value: {omdot:.6f}, sigma_plus: {omdot_up:.7f}, sigma_minus: {omdot_down:.7f}, unit: "deg/yr"}}
  - {{name: gamma, value: 0.384045, sigma_plus: 0.000094, sigma_minus: 0.000094, unit: "ms"}}
  # observed -1.247920(78)e-12 minus kinematic -1.68(+11/-10)e-16 minus mass loss +2.9(2)e-17: Eq. (44)
  - {{name: pb_dot, value: -1.247782e-12, sigma_plus: 0.000079e-12, sigma_minus: 0.000079e-12, unit: "s/s"}}
  - {{name: shapiro_r, value: 6.162, sigma_plus: 0.021, sigma_minus: 0.021, unit: "us"}}
  - {{name: shapiro_s, value: 0.999936, sigma_plus: 0.000009, sigma_minus: 0.000010, unit: "1"}}
  - {{name: delta_theta, value: 13.0e-6, sigma_plus: 13.0e-6, sigma_minus: 13.0e-6, unit: "1"}}
  # 0.94(13) times the general-relativistic rate for the published masses ({omega_b_gr:.4f} deg/yr); see build_data.py
  - {{name: spin_precession_2, value: {omega_b:.3f}, sigma_plus: {omega_b_err:.3f}, sigma_minus: {omega_b_err:.3f}, unit: "deg/yr"}}
  # ratio of the projected semi-major axes x_B / x_A (Kramer et al. 2006, quoted in Sec. VI A)
  - {{name: mass_ratio, value: 1.0714, sigma_plus: 0.0011, sigma_minus: 0.0011, unit: "1"}}
"""
    (HERE / "data").mkdir(exist_ok=True)
    (HERE / "data" / "system.yaml").write_text(text, encoding="utf-8")
    print(f"{n} published numbers found in the PDF; GR spin precession of B for the published masses: "
          f"{omega_b_gr:.4f} deg/yr; wrote data/system.yaml")


if __name__ == "__main__":
    main()
