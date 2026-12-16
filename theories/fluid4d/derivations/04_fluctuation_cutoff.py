"""Check of modules/fluctuations.py (P9): the lower cutoff of the fluctuation spectrum.

1. Convergence of the grid sum with the number of points, and the extrapolation used at run time.
2. An independent calculation for the 1s level from the closed-form oscillator strengths of hydrogen
   (Sugiura 1927; Bethe and Salpeter, section 71): discrete lines 1s -> np and the continuum, integrated
   by quadrature.  Nothing is shared with the grid method.
3. The values in the literature (Drake and Swainson, Phys. Rev. A 41, 1243 (1990)), for comparison only.
   They are typed here, in derivations/, which the theory cannot read at run time.

    python3 theories/fluid4d/derivations/04_fluctuation_cutoff.py
"""
import math
import pathlib
import sys

from scipy.integrate import quad

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "modules"))
import fluctuations  # noqa: E402

LITERATURE = {1: 2.984128556, 2: 2.811769893, 3: 2.767663612, 4: 2.749811840}

print("grid sum, ln(K / Z^2 Ry) for n s:")
for points in (750, 1500, 3000):
    print(f"  {points:5d} points  " + "  ".join(f"{fluctuations.on_grid(n, points):.5f}" for n in LITERATURE))
print("  extrapolated  " + "  ".join(f"{fluctuations.log_mean_excitation(n):.5f}" for n in LITERATURE))
print("  literature    " + "  ".join(f"{value:.5f}" for value in LITERATURE.values()))


def line(n):
    """Oscillator strength of 1s -> np and its energy in Rydberg."""
    return 2 ** 8 * n ** 5 * (n - 1) ** (2 * n - 4) / (3 * (n + 1) ** (2 * n + 4)), 1 - 1 / n ** 2


def continuum(k):
    """df/dE per Rydberg at E = k^2 above threshold."""
    return 2 ** 7 / 3 * math.exp(-4 / k * math.atan(k)) / ((1 + k * k) ** 4 * -math.expm1(-2 * math.pi / k))


def sums(weight):
    discrete = sum(f * e * e * weight(e) for f, e in map(line, range(2, 4000)))
    # tail of the discrete series, n -> infinity: f ~ n^-3, integrated
    f_last, e_last = line(4000)
    discrete += f_last * 4000 / 2 * weight(1.0)
    integral = quad(lambda k: continuum(k) * (1 + k * k) ** 2 * weight(1 + k * k) * 2 * k, 0, 1, limit=400)[0]
    integral += quad(lambda t: continuum(1 / t) * (1 + 1 / t ** 2) ** 2 * weight(1 + 1 / t ** 2) * 2 / t ** 3, 0, 1, limit=400)[0]
    return discrete + integral


closed = sums(math.log) / sums(lambda e: 1.0)
print(f"1s from the closed-form oscillator strengths: {closed:.5f}   (sum of f E^2 = {sums(lambda e: 1.0):.5f}, exact 16/3)")
print(f"1s from the grid, extrapolated:               {fluctuations.log_mean_excitation(1):.5f}")

alpha = 7.2973525643e-3            # CODATA 2022, for this printout only
unit_mhz = alpha ** 5 / math.pi * 1.2355899638e20 / 1e6     # (alpha/pi) alpha^4 m c^2 / h in MHz
for n in (1, 2):
    shift = 4 / 3 * unit_mhz / n ** 3 * fluctuations.log_frequency_ratio(alpha, n, 1.0)
    print(f"fluctuation shift of {n}s in hydrogen (infinite nuclear mass): {shift:8.1f} MHz, stated uncertainty {unit_mhz / n ** 3 / 2:.1f} MHz")
print("measured 2s1/2 - 2p1/2: 1057.8 MHz (the 2p1/2 level itself is shifted by -12.8 MHz, which P9 does not give)")
