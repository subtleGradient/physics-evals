"""Bethe-Weizsaecker: B = a_v A - a_s A^(2/3) - a_c Z^2 / A^(1/3) - a_sym (N - Z)^2 / A + a_p delta / A^(1/2).

All five coefficients are fitted.  No shell structure, no deformation; the Coulomb coefficient is
a free number, not tied to the nuclear radius.  Expected accuracy about 3 MeV inside the fitted
region and much worse outside it.  Radius: a uniform sphere of radius r0 A^(1/3), so
r_rms = sqrt(3/5) r0 A^(1/3); expected accuracy 0.1 fm.
"""
import math

import numpy as np


def register(T):

    @T.capability("nucleus.charge_radius")
    def charge_radius(ctx, Z, N):
        Z, N = np.atleast_1d(Z), np.atleast_1d(N)
        return {"r_rms": math.sqrt(3.0 / 5.0) * ctx.params["r0"] * np.cbrt(Z + N)}

    @T.capability("nucleus.binding_energy")
    def binding_energy(ctx, Z, N):
        Z, N = np.atleast_1d(Z), np.atleast_1d(N)
        p = ctx.params
        A = Z + N
        delta = (1.0 - Z % 2 - N % 2) * (1.0 - A % 2)          # +1 even-even, -1 odd-odd, 0 odd A
        B = (p["a_volume"] * A - p["a_surface"] * A ** (2.0 / 3.0) - p["a_coulomb"] * Z * Z / np.cbrt(A)
             - p["a_symmetry"] * (N - Z) ** 2 / A + p["a_pairing"] * delta / np.sqrt(A))
        return {"B": B}
