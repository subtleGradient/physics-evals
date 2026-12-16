#!/usr/bin/env python3
"""Independent check (reviewer) of Result 7 of theories/asymmetric-tensor-fork/derivations/FIELD_EQUATION.md.

Claim: the author's printed covariant tensor  S = -a^2 u u + (eta + u u)/a^2  on the flat background in
(t, r, theta, phi), with a = r/(r + m) and a radial unit u of Lorentz factor g, g^2 = 1 + r^2 m/(4r^3 + 6r^2 m + 4 r m^2 + m^3),
is Ricci-flat, and is Schwarzschild's geometry with areal radius R = r + m.
Written without reading the helper's script: the metric is built from the formula, the Ricci tensor from Christoffel symbols.
"""
import sympy as sp

t, r, th, ph, m = sp.symbols("t r theta phi m", positive=True)
x = [t, r, th, ph]
eta = sp.diag(-1, 1, r**2, r**2 * sp.sin(th)**2)
a = r / (r + m)
g2 = 1 + r**2 * m / (4*r**3 + 6*r**2*m + 4*r*m**2 + m**3)
gam = sp.sqrt(g2)
v = sp.sqrt(1 - 1/g2)
for sign in (+1, -1):                      # outflow or inflow: the geometry should not care
    u = sp.Matrix([-gam, sign * gam * v, 0, 0])          # u_mu, eta^{mu nu} u_mu u_nu = -1
    assert sp.simplify((u.T * eta.inv() * u)[0] + 1) == 0
    S = (-a**2 * u * u.T + (eta + u * u.T) / a**2).applyfunc(sp.simplify)
    Sinv = S.inv().applyfunc(sp.simplify)
    Gam = [[[sp.simplify(sum(Sinv[i, l] * (sp.diff(S[l, j], x[k]) + sp.diff(S[l, k], x[j]) - sp.diff(S[j, k], x[l])) for l in range(4)) / 2)
             for k in range(4)] for j in range(4)] for i in range(4)]
    def ricci(j, k):
        return sp.simplify(sum(sp.diff(Gam[i][j][k], x[i]) - sp.diff(Gam[i][j][i], x[k])
                               + sum(Gam[i][i][l] * Gam[l][j][k] - Gam[i][k][l] * Gam[l][j][i] for l in range(4)) for i in range(4)))
    R = sp.Matrix(4, 4, lambda j, k: ricci(j, k))
    print("sign of the radial flow %+d:  Ricci tensor identically zero: %s" % (sign, R == sp.zeros(4, 4)))
    print("   -S_tt =", sp.factor(sp.simplify(-S[0, 0])), "   S_thth =", sp.factor(S[2, 2]), "   det of the t-r block =", sp.simplify(S[0, 0]*S[1, 1] - S[0, 1]**2))
# the printed static matrix: u at rest, a^2 = 1 - 2m/rho
rho = sp.symbols("rho", positive=True)
x = [t, rho, th, ph]
a2 = 1 - 2*m/rho
S = sp.diag(-a2, 1/a2, rho**2 / a2, rho**2 * sp.sin(th)**2 / a2)
Sinv = S.inv()
Gam = [[[sp.simplify(sum(Sinv[i, l] * (sp.diff(S[l, j], x[k]) + sp.diff(S[l, k], x[j]) - sp.diff(S[j, k], x[l])) for l in range(4)) / 2)
         for k in range(4)] for j in range(4)] for i in range(4)]
Rtt = sp.simplify(sum(sp.diff(Gam[i][0][0], x[i]) - sp.diff(Gam[i][0][i], x[0])
                      + sum(Gam[i][i][l] * Gam[l][0][0] - Gam[i][0][l] * Gam[l][0][i] for l in range(4)) for i in range(4)))
print("printed static matrix (u = 0, isotropic 1/a^2 on all of space):  R_tt =", sp.factor(Rtt))
vv = sp.series(1 - 1/g2, r, sp.oo, 3)
print("flow speed squared at large r:", sp.series((1 - 1/g2).subs(r, 1/sp.Symbol('e')), sp.Symbol('e'), 0, 3))
