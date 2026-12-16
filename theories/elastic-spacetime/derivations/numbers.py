"""Numbers quoted in the README, computed from the two printed fit parameters (arXiv:0903.4096 Eq. 35)."""
a0, psi = 1.97, 10.1
z0 = 1 / a0
elastic = {"constant (w = -1)": 3.0, "curvature-like (zeta^2)": -6 * z0 ** 2, "radiation-like (zeta^4)": 3 * z0 ** 4}
matter = psi * z0 ** 3
total = sum(elastic.values()) + matter
print(f"matter share today        {matter / total:.3f}")
for name, value in elastic.items():
    print(f"elastic, {name:26s} {value / total:+.3f}")
print(f"elastic total             {sum(elastic.values()) / total:.3f}")
print(f"acceleration sets in at z = a0 - 1 = {a0 - 1:.2f} for the empty model (Eq. 29)")
# deceleration parameter today: q = -1 + (1/2) d ln E^2 / d ln(1+z)
def square(zeta):
    return 3 * (1 - zeta ** 2) ** 2 + psi * zeta ** 3
h = 1e-6
q0 = -1 + 0.5 * (square(z0 * (1 + h)) - square(z0 * (1 - h))) / (2 * h) / square(z0)
print(f"deceleration parameter today q0 = {q0:+.3f}")
