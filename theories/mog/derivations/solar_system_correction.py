"""Size of MOG's Yukawa term, alpha [1 - (1 + mu r) exp(-mu r)] ~ alpha (mu r)^2 / 2, relative to Newton's pull,
at the distances of the gravity and dynamics evals.  Output in solar_system_correction.out."""
import math

ALPHA, MU_KPC, KPC_M = 8.89, 0.042, 3.0856775814913673e19
MU = MU_KPC / KPC_M
PLACES = {"solar limb (light deflection), R_sun": 6.957e8, "Gravity Probe B orbit, 7020 km": 7.02e6,
          "Mercury's orbit, 0.387 AU": 5.79e10, "Earth's orbit, 1 AU": 1.496e11, "Saturn (Cassini), 9.5 AU": 1.43e12,
          "Neptune, 30 AU": 4.5e12, "Milky Way, 8 kpc": 8 * KPC_M, "24 kpc (= 1/mu)": KPC_M / MU_KPC}
print(f"alpha = {ALPHA}, mu = {MU_KPC} kpc^-1 = {MU:.3e} m^-1")
for name, r in PLACES.items():
    x = MU * r
    exact = ALPHA * (1 - (1 + x) * math.exp(-x)) if x > 1e-2 else ALPHA * (x * x / 2 - x ** 3 / 3)
    print(f"{name:42s} mu r = {x:9.3e}   Yukawa / Newton = {exact:9.3e}")
