"""Checks of modules/twoelectron.py (P10).

1. One basis function exp(-k s / 2): the energy must be -(Z - 5/16)^2 hartree (Kellner 1927).
2. Convergence of the three variational levels of helium with the polynomial order, against the
   non-relativistic values of the literature (Pekeris 1959, 1962), typed here for comparison only.
3. The first-order levels of 1s.nl for helium against the same.

    python3 theories/fluid4d/derivations/05_two_electron_checks.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "modules"))
import twoelectron  # noqa: E402

for z in (1, 2, 3):
    print(f"Z = {z}: one function {twoelectron.stationary(z, 0, 0, 0):.10f}, -(Z - 5/16)^2 = {-(z - 5 / 16) ** 2:.10f}")

PEKERIS = {"1s^2 1S": -2.903724377, "1s2s 3S": -2.175229378, "1s2s 1S": -2.145974046}
print("\nhelium, hartree, infinite nuclear mass:")
print("order   1s^2 1S        1s2s 3S        1s2s 1S")
for order in range(2, twoelectron.ORDER + 1):
    print(f"{order:5d}   {twoelectron.stationary(2, order, 0, 0):.8f}  {twoelectron.stationary(2, order, 1, 0):.8f}  "
          f"{twoelectron.stationary(2, order, 0, 1):.8f}")
print("exact   " + "  ".join(f"{value:.8f}" for value in PEKERIS.values()))

EXACT_BINDING = {(2, 1, 3): 0.133164, (2, 1, 1): 0.123843, (3, 2, 3): 0.055636, (3, 2, 1): 0.055621}
print("\nhelium 1s.nl, binding energy of the outer electron, hartree: first order (stated error) against exact")
for (n, l, multiplicity), exact in EXACT_BINDING.items():
    value, error = twoelectron.removal_energy(2, n, l, multiplicity)
    print(f"  n = {n}, l = {l}, 2S+1 = {multiplicity}:  {value:.6f} ({error:.6f})   {exact:.6f}")
