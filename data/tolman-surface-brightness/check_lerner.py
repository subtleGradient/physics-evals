"""Consistency of the numbers typed from Lerner, Falomo & Scarpa 2014 (arXiv:1405.0275), Tables 1 and 5.

1. difference = <mu> HUDF - <mu> GALEX to the rounding of the table.
2. The chi-squared values sum to the printed total.
3. The eval takes the error of each difference as |difference| / sqrt(chi2).  If that is right, the implied
   scatter per galaxy, error / sqrt(1/N_HUDF + 1/N_GALEX), should be about the same in all eight pairs.
4. The mean of the differences weighted by the number of galaxies, against the printed 0.027; and its error
   propagated from the eight errors, against the printed 0.033.
Run: python3 data/tolman-surface-brightness/check_lerner.py
"""
import math
from pathlib import Path

import yaml

data = yaml.safe_load((Path(__file__).parent / "lerner2014.yaml").read_text())
ok = True
total, weights, weighted, variance, scatters = 0.0, 0.0, 0.0, 0.0, []
for name, z_high, n_high, z_low, n_low, mu_high, mu_low, difference, chi2 in data["pairs"]:
    ok = ok and abs((mu_high - mu_low) - difference) < 0.011
    sigma = abs(difference) / math.sqrt(chi2)
    scatter = sigma / math.sqrt(1.0 / n_high + 1.0 / n_low)
    scatters.append(scatter)
    total += chi2
    weight = n_high + n_low
    weights += weight
    weighted += weight * difference
    variance += (weight * sigma) ** 2
    print(f"{name}: difference {difference:+.2f}, error {sigma:.2f} mag, implied scatter per galaxy {scatter:.2f} mag")
mean, error = weighted / weights, math.sqrt(variance) / weights
print(f"sum of chi2 = {total:.2f} (printed {data['chi2_total_printed']})")
print(f"weighted mean difference = {mean:+.3f} (printed {data['mean_difference_printed'][0]}); "
      f"its error from the eight errors = {error:.3f} (printed {data['mean_difference_printed'][1]})")
print(f"implied scatter per galaxy: {min(scatters):.2f} to {max(scatters):.2f} mag")
ok = ok and abs(total - data["chi2_total_printed"]) < 0.02 and abs(mean - data["mean_difference_printed"][0]) < 0.01
ok = ok and 0.5 < min(scatters) and max(scatters) < 1.3
raise SystemExit(0 if ok else 1)
