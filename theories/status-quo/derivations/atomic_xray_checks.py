"""Checks of modules/atomic_xray.py that need no data.  Run: python3 atomic_xray_checks.py

1. The Thomas-Fermi function: chi(0) = 1, decreasing, and the initial slope and chi(1) printed for the record
   (the textbook values are -1.588 and 0.424; they are not used by the module).
2. The numerical Dirac solver, with the screening switched off, reproduces the exact Coulomb levels of
   Gordon and Darwin for 1s1/2, 2p1/2 and 2p3/2 at Z = 12, 50, 82 to better than one part in 10^8.
"""
import importlib.util
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk" / "python"))
spec = importlib.util.spec_from_file_location("atomic_xray", Path(__file__).resolve().parents[1] / "modules" / "atomic_xray.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

step, values, x_last = module.thomas_fermi_screening()
assert values[0] == 1.0 and all(b < a for a, b in zip(values, values[1:]))
slope = (values[1] - 1.0) / step ** 2 - 4.0 / 3.0 * step          # chi = 1 + s x + (4/3) x^(3/2) + ...
print(f"Thomas-Fermi: initial slope {slope:.4f}, chi(1) = {module.screening(1.0):.4f}, chi(10) = {module.screening(10.0):.5f}, grid to x = {x_last:.0f}")

alpha = 7.2973525643e-3          # only to exercise the solver; the module takes alpha from the harness
screened = module.screening
module.screening = lambda x: 1.0
worst = 0.0
for z in (12, 50, 82):
    for kappa, n, j in ((-1, 1, 0.5), (1, 2, 0.5), (-2, 2, 1.5)):
        module._CACHE.clear()
        numeric = module.orbital_energy(z, alpha, kappa, False)
        k, z_alpha = j + 0.5, z * alpha
        exact = 1.0 - 1.0 / math.sqrt(1.0 + z_alpha ** 2 / (n - k + math.sqrt(k * k - z_alpha ** 2)) ** 2)
        worst = max(worst, abs(numeric / exact - 1.0))
        print(f"Z = {z:2d}, kappa = {kappa:+d}: numerical / exact - 1 = {numeric / exact - 1.0:+.1e}")
module.screening = screened
assert worst < 1e-8, worst
print("ok")
