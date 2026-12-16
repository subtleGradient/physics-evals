#!/usr/bin/env python3
"""What the author's own field equation says, at linear order, about his own tensor.

Source (P = Asymmetric Tensor Preprint.tex at commit 1e07bee of github.com/lilalittle/asymmetric-tensor):

  P#L377  eq. (29)   G^{mu nu}_(lin) = Inc(U)^{mu nu}
                       = (1/4) eps^{mu alpha gamma rho} eps^{nu beta delta sigma} eta_{rho sigma} d_alpha d_beta (U_{gamma delta} - eta_{gamma delta})
  P#L411  eq. (32)   G_{mu nu} = (8 pi G / c^4) T_{mu nu}
  P#L167  the tensor U = S + A,  S = -alpha_s^2 u u + h / alpha_s^2,  A = alpha (u ^ v_perp)/c + alpha t_p omega
  P#L1855-L1863      for the antisymmetric part: d_mu A^{mu i} = 0 and the "Bianchi identity" d_[mu A_{nu lambda]} = 0
  P#L773-L813        the action L_sym ~ S box S - r_c^2 (box S)^2 - kappa rho S, hence box Phi = 4 pi G rho for r >> r_c
  P#L825-L830        "The Symmetric Wave (Longitudinal Propagation)"

Nothing here is fitted and nothing is measured.  Everything is exact algebra in momentum space
(d_alpha -> i k_alpha) except part C, which averages a Kepler orbit numerically.

Run:  python3 linearised_field_equation.py > linearised_field_equation.out
"""
import itertools

import numpy as np
import sympy as sp

ETA = sp.diag(-1, 1, 1, 1)
K = sp.symbols("k0 k1 k2 k3", real=True)            # k_alpha, lower index
IDX = range(4)
EPS = {p: sp.LeviCivita(*p) for p in itertools.permutations(IDX)}


def inc(h):
    """Eq. (29) with d_alpha d_beta -> -k_alpha k_beta.  h is the 4x4 matrix h_{gamma delta} = U - eta (lower indices).
    The epsilon symbols carry upper indices as printed; their overall sign convention only fixes the sign of c_1 below."""
    out = sp.zeros(4, 4)
    for (m, a, g, r), e1 in EPS.items():
        for (n, b, d, s), e2 in EPS.items():
            if ETA[r, s] != 0:
                out[m, n] += sp.Rational(1, 4) * e1 * e2 * ETA[r, s] * (-K[a] * K[b]) * h[g, d]
    return out.applyfunc(sp.expand)


def einstein_linear(h):
    """Linearised Einstein tensor with UPPER indices, G^{mu nu}[h], for symmetric h_{mu nu} (lower), d -> i k."""
    up = lambda v: [ETA[i, i] * v[i] for i in IDX]
    ku = up(K)
    k2 = sum(K[i] * ku[i] for i in IDX)
    hu = ETA * h * ETA                                   # h^{mu nu}
    tr = sum(ETA[i, i] * h[i, i] for i in IDX)
    kh = [sum(K[a] * hu[a, n] for a in IDX) for n in IDX]   # k_a h^{a nu}
    khk = sum(K[n] * kh[n] for n in IDX)
    out = sp.zeros(4, 4)
    for m in IDX:
        for n in IDX:
            # G = 1/2 [ -box h^{mn} + d^m d_a h^{an} + d^n d_a h^{am} - d^m d^n h - eta^{mn} (d d h - box h) ],  box -> -k^2, d d -> -k k
            out[m, n] = sp.Rational(1, 2) * (k2 * hu[m, n] - ku[m] * kh[n] - ku[n] * kh[m] + ku[m] * ku[n] * tr
                                             - ETA[m, n] * (-khk + k2 * tr))
    return out.applyfunc(sp.expand)


def nullity(h, unknowns, on_shell):
    """Dimension of the space of plane waves h (linear in 'unknowns') with Inc(h) = 0, for k = (w, 0, 0, q)."""
    w, q = sp.symbols("w q", positive=True)
    subs = {K[0]: (q if on_shell else w), K[1]: 0, K[2]: 0, K[3]: q}
    eqs = [sp.expand(e.subs(subs)) for e in inc(h)]
    system = sp.Matrix([[sp.diff(e, u) for u in unknowns] for e in eqs])
    if not on_shell:
        system = system.subs({w: 2, q: 1})               # a generic off-shell point
    else:
        system = system.subs({q: 1})
    return len(unknowns) - system.rank()


print("A. The operator of eq. (29) on a general non-symmetric tensor")
print("-" * 78)
sym = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"s{min(i, j)}{max(i, j)}"))
asy = sp.Matrix(4, 4, lambda i, j: 0 if i == j else (1 if i < j else -1) * sp.Symbol(f"a{min(i, j)}{max(i, j)}"))
inc_sym, inc_asy = inc(sym), inc(asy)
ratio = {sp.simplify(inc_sym[m, n] / einstein_linear(sym)[m, n]) for m in IDX for n in IDX if einstein_linear(sym)[m, n] != 0}
print("A1. symmetric part: Inc(S)^{mu nu} = c_1 G_lin^{mu nu}[S] with c_1 in", ratio,
      "(the printed 'identical to' holds up to this constant)")
print("    Inc(S) is symmetric:", (inc_sym - inc_sym.T).applyfunc(sp.expand) == sp.zeros(4, 4),
      "   Inc(A) is antisymmetric:", (inc_asy + inc_asy.T).applyfunc(sp.expand) == sp.zeros(4, 4))

# the curl H = dA (a 3-form) and its divergence
ku = [ETA[i, i] * K[i] for i in IDX]
asy_up = ETA * asy * ETA
curl = lambda g, m, n: K[g] * asy[m, n] + K[m] * asy[n, g] + K[n] * asy[g, m]                    # (k ^ A)_{g m n}
# d_gamma H^{gamma mu nu} with H = dA: two derivatives, so (i k)(i k) = -k k
div_curl = sp.Matrix(4, 4, lambda m, n: sp.expand(-ETA[m, m] * ETA[n, n] * sum(ku[g] * curl(g, m, n) for g in IDX)))
ratio = {sp.simplify(inc_asy[m, n] / div_curl[m, n]) for m in IDX for n in IDX if div_curl[m, n] != 0}
print("A2. antisymmetric part: Inc(A)^{mu nu} = c_2 d_gamma H^{gamma mu nu} with c_2 in", ratio,
      " (H = dA, the cyclic curl: the 'Bianchi' combination of P#L1860)")
pot = sp.symbols("p0 p1 p2 p3")
exact = sp.Matrix(4, 4, lambda i, j: K[i] * pot[j] - K[j] * pot[i])                              # A = d(potential): every A with dA = 0
print("A3. Inc(A) for an A that satisfies dA = 0 (A_{mu nu} = k_mu p_nu - k_nu p_mu, any p):",
      "identically zero" if inc(exact) == sp.zeros(4, 4) else "NOT zero")
print("    => a field strength that obeys the manuscript's own Bianchi identity drops out of eq. (29) exactly;")
print("       eq. (29) constrains neither d_mu A^{mu nu} (the sourced Maxwell equations) nor anything else about it.")

print()
print("B. Plane waves allowed by Inc(h) = 0 in vacuum, k = (w, 0, 0, q): free solutions off the light cone are")
print("   gauge; the extra ones that appear on the light cone (w = q) are the waves.")
print("-" * 78)
s_unknowns = sorted(sym.free_symbols, key=str)
a_unknowns = sorted(asy.free_symbols, key=str)
for label, h, unknowns in [
    ("general symmetric strain, 10 components", sym, s_unknowns),
    ("general antisymmetric strain, 6 components", asy, a_unknowns),
]:
    off, on = nullity(h, unknowns, False), nullity(h, unknowns, True)
    print(f"B. {label:46s} gauge (off shell) {off}, on shell {on}  => propagating modes: {on - off}")
phi, w1, w2, w3 = sp.symbols("phi w1 w2 w3")
locked = sp.Matrix([[-2 * phi, w1, w2, w3], [w1, -2 * phi, 0, 0], [w2, 0, -2 * phi, 0], [w3, 0, 0, -2 * phi]])
off, on = nullity(locked, [phi, w1, w2, w3], False), nullity(locked, [phi, w1, w2, w3], True)
print(f"B. {'the printed symmetric part (alpha_s and u: Phi and S_0i)':46s} gauge (off shell) {off}, on shell {on}  => propagating modes: {on - off}")
print("   (printed S to first order in G: S_00 + 1 = -2 Phi, S_ij - delta_ij = -2 Phi delta_ij, S_0i = 4 Phi u_i =: w_i)")
only_phi = locked.subs({w1: 0, w2: 0, w3: 0})
print("   Inc of the scalar alone, h = -2 Phi delta:  00:", sp.factor(inc(only_phi)[0, 0]), "  03:", sp.factor(inc(only_phi)[0, 3]),
      "  11:", sp.factor(inc(only_phi)[1, 1]), "  33:", sp.factor(inc(only_phi)[3, 3]))
print("   => in vacuum both q^2 Phi = 0 and w^2 Phi = 0: the compression is a constraint (Poisson), not a wave.")

print()
print("C. The other printed dynamics: the scalar ('longitudinal') wave of P#L773-L830, box Phi = 4 pi G rho")
print("-" * 78)
print("""   L = -(1/8 pi G) [ (grad Phi)^2 - (dPhi/dt)^2 / c^2 ] - rho Phi      (normalised by the Newtonian limit)
   far field   Phi = -(G/r) [ M + n.(dp/dt)/c + n_i n_j (d^2 I_ij/dt^2) / (2 c^2) + ... ],  I_ij = Int rho x_i x_j
   flux        (1/4 pi G c) (dPhi/dt)^2
   power       P_scalar = (G / 60 c^5) < 2 I'''_ij I'''_ij + (tr I''')^2 >       (M and dp/dt are constant)
   Einstein    P_GR     = (G /  5 c^5) <   I'''_ij I'''_ij - (tr I''')^2 / 3 >""")


def orbit_average(e, n=20001):
    """<I'''_ij I'''_ij> and <(tr I''')^2> over one Kepler orbit, in units of mu^2 a^4 (2 pi / P)^6.
    Derivatives are taken symbolically in the eccentric anomaly E, with d/dt = (1 - e cos E)^-1 d/dE."""
    E_ = sp.Symbol("E")
    x, y = sp.cos(E_) - e, sp.sqrt(1 - e * e) * sp.sin(E_)
    third = {}
    for key, value in {"xx": x * x, "xy": x * y, "yy": y * y}.items():
        d = value
        for _ in range(3):
            d = sp.diff(d, E_) / (1 - e * sp.cos(E_))
        third[key] = sp.lambdify(E_, d, "numpy")
    E = np.linspace(0.0, 2.0 * np.pi, n)
    weight = (1.0 - e * np.cos(E)) / (2.0 * np.pi)       # dt per dE, normalised to one period
    mean = lambda f: float(np.trapezoid(f * weight, E))
    xx, xy, yy = (third[key](E) * np.ones_like(E) for key in ("xx", "xy", "yy"))
    return mean(xx ** 2 + 2.0 * xy ** 2 + yy ** 2), mean((xx + yy) ** 2)


peters = lambda e: (1.0 + 73.0 / 24.0 * e ** 2 + 37.0 / 96.0 * e ** 4) / (1.0 - e * e) ** 3.5
print("   e       P_GR / P_GR(circular)   Peters f(e)    P_scalar / P_GR")
for e in (0.0, 0.1, 0.3, 0.5, 0.7):
    ii, tr2 = orbit_average(e)
    gr = (ii - tr2 / 3.0) / 5.0
    scalar = (2.0 * ii + tr2) / 60.0
    print(f"   {e:3.1f}     {gr / (32.0 / 5.0):10.5f}            {peters(e):10.5f}     {scalar / gr:8.5f}")
print("""   (Peters' f(e) is typed from memory and is reproduced by the orbit average: a check of the averaging.)
   The source is taken to be the conserved rest-mass density.  If the source is the energy density instead,
   the monopole M(t) varies at order e v^2/c^2 and adds to the quadrupole term for eccentric orbits; the
   manuscripts do not fix this, so only the circular limit, P_scalar = P_GR / 6, is unambiguous.""")

print()
print("D. What source the printed cosmological metric needs under the author's eq. (32)")
print("-" * 78)
# ds^2 = -f c^2 dt^2 + dr^2 / f + r^2 dOmega^2 with f = alpha_s^2 = 1 - v0^2/c^2, v0 = c (1 - exp(-r/K))   (Cheat Sheet L971, L1001, L1016)
r, Kc = sp.symbols("r K", positive=True)
tt, th, ph = sp.symbols("t theta phi")
f = 1 - (1 - sp.exp(-r / Kc)) ** 2
coords = (tt, r, th, ph)
metric = sp.diag(-f, 1 / f, r ** 2, r ** 2 * sp.sin(th) ** 2)           # c = 1
inverse = metric.inv()
christoffel = [[[sum(inverse[a, d] * (sp.diff(metric[d, b], coords[c_]) + sp.diff(metric[d, c_], coords[b]) - sp.diff(metric[b, c_], coords[d]))
                     for d in IDX) / 2 for c_ in IDX] for b in IDX] for a in IDX]
ricci = sp.zeros(4, 4)
for b in IDX:
    for c_ in IDX:
        ricci[b, c_] = sum(sp.diff(christoffel[a][b][c_], coords[a]) - sp.diff(christoffel[a][b][a], coords[c_])
                           + sum(christoffel[a][a][d] * christoffel[d][b][c_] - christoffel[a][c_][d] * christoffel[d][b][a] for d in IDX)
                           for a in IDX)
scalar = sum(inverse[a, a] * ricci[a, a] for a in IDX)
mixed = [sp.simplify(inverse[a, a] * (ricci[a, a] - metric[a, a] * scalar / 2)) for a in IDX]          # G^a_a, no sum
x = sp.Symbol("x", positive=True)
critical = 3 / Kc ** 2                                                    # 8 pi G rho_crit / c^2 with H0 = c/K
density = sp.simplify((-mixed[0] / critical).subs(r, x * Kc))
radial = sp.simplify((mixed[1] / critical).subs(r, x * Kc))
tangential = sp.simplify((mixed[2] / critical).subs(r, x * Kc))
print("   T^t_t = -rho c^2, T^r_r = p_r, T^theta_theta = p_t, in units of the critical density 3 c^2 / (8 pi G K^2), x = r/K:")
print("   p_r + rho c^2 =", sp.simplify(radial + density), " (exactly: the radial pressure is minus the energy density at every r)")
print("   rho / rho_crit at x -> 0:", sp.limit(density, x, 0), "   p_t / (rho_crit c^2) at x -> 0:", sp.limit(tangential, x, 0),
      "   (de Sitter with Lambda = 3/K^2; the manuscripts print Lambda = 2/R_h^2, P#L309)")
print("   series: rho/rho_crit =", sp.series(density, x, 0, 3))
for redshift in (0.1, 0.5, 1.0, 2.0):
    point = float(sp.log(1 + redshift))
    print(f"   z = {redshift:3.1f}  (x = ln(1+z) = {point:5.3f}):  rho/rho_crit = {float(density.subs(x, point)):6.3f}   p_t/(rho_crit c^2) = {float(tangential.subs(x, point)):7.3f}")
print("""   => taken literally as the model's symmetric part, the printed static metric needs a source of the full critical
      density around the observer, with pressure minus its energy density: a vacuum-energy-like medium centred
      on us and thinning with distance.  Visible matter does not appear in it at all.
      (If the static metric is only a map of the light cone of the linear expansion R_h = c t, CLE L117-L135,
      Friedmann's equations for a ~ t need rho + 3p/c^2 = 0 and, if space is flat, rho = rho_crit as well.)""")

print()
print("E. The printed fourth-order equation near a compact body: laplacian(Phi) - r_c^2 laplacian^2(Phi) = 4 pi G rho  (P#L812)")
print("-" * 78)
rc, GM = sp.symbols("r_c GM", positive=True)
potential = -GM / r * (1 - sp.exp(-r / rc))
laplacian = lambda g: sp.diff(r ** 2 * sp.diff(g, r), r) / r ** 2
print("   Phi = -(GM/r)(1 - exp(-r/r_c)) solves it outside the origin:",
      sp.simplify(laplacian(potential) - rc ** 2 * laplacian(laplacian(potential))) == 0,
      "  and has the Newtonian flux at large r:", sp.limit(r ** 2 * sp.diff(potential, r), r, sp.oo) == GM,
      "  Phi(0) =", sp.limit(potential, r, 0))
admittance = sp.simplify((1 + 2 * potential).subs(GM, rc / 2).subs(r, x * rc))     # c = 1 and r_c = 2 GM / c^2, as printed (P#L815)
print("   alpha_s^2 = 1 + 2 Phi/c^2 with r_c = 2GM/c^2, x = r/r_c:", admittance, "  at x -> 0:", sp.limit(admittance, x, 0),
      "  series:", sp.series(admittance, x, 0, 3))
shape = sp.simplify(admittance / x ** 2)                                            # a circular light orbit needs d/dr (alpha_s^2 / r^2) = 0
numerator = sp.simplify(sp.diff(shape, x) * x ** 4 * sp.exp(x))
print("   d/dx (alpha_s^2 / x^2) = N(x) exp(-x) / x^4 with N(x) =", sp.expand(numerator))
print("   N(0) =", numerator.subs(x, 0), "  N'(x) =", sp.factor(sp.diff(numerator, x)),
      " (negative for x > 0: exp(x) (1 - 2x) is 1 at x = 0 and decreases)  => alpha_s^2 / r^2 falls monotonically")
samples = [0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 5.0]
print("   x = r/r_c:                  ", "  ".join(f"{value:6.2f}" for value in samples))
print("   alpha_s^2, fourth-order:    ", "  ".join(f"{float(admittance.subs(x, value)):6.3f}" for value in samples))
print("   alpha_s^2, printed (1 - 1/x):", "  ".join(f"{1 - 1 / value:6.3f}" for value in samples))
print("   impact parameter r/alpha_s: ", "  ".join(f"{value / float(admittance.subs(x, value)) ** 0.5:6.3f}" for value in samples),
      "  (units of r_c; no minimum)")
print("""   => with the printed r_c = 2GM/c^2 the admittance of the fourth-order solution reaches zero only at r = 0: there is
      no horizon at r_c, and since alpha_s^2 / r^2 has no stationary point there is no circular light orbit and no
      critical impact parameter, where the printed alpha_s^2 = 1 - r_c/r has them at 1.5 r_c and sqrt(27)/2 r_c.
      At 1.5 r_c the two printed statements differ by 0.15 in alpha_s^2 (0.482 against 0.333).""")

print()
print("F. The printed covariant tensor, with the medium in radial motion, against the full field equation (vacuum: Ricci = 0)")
print("-" * 78)
# S = -alpha_s^2 u u + (eta + u u) / alpha_s^2 = eta / alpha_s^2 + (1/alpha_s^2 - alpha_s^2) u u      (P#L167, with h = eta + u u, P#L173)
# Static and spherically symmetric: alpha_s(r) and a radial four-velocity u_mu = (-gamma, gamma v, 0, 0), normalised with eta (P#L172).
mass = sp.Symbol("m", positive=True)                                    # G M / c^2
alpha_s = r / (r + mass)
cubic = 4 * r ** 3 + 6 * r ** 2 * mass + 4 * r * mass ** 2 + mass ** 3     # ((r + m)^4 - r^4) / m
gamma_squared = 1 + r ** 2 * mass / cubic
flat = sp.diag(-1, 1, r ** 2, r ** 2 * sp.sin(th) ** 2)
velocity = sp.Matrix([-sp.sqrt(gamma_squared), r * sp.sqrt(mass / cubic), 0, 0])
tensor = (flat / alpha_s ** 2 + (1 / alpha_s ** 2 - alpha_s ** 2) * velocity * velocity.T).applyfunc(sp.simplify)
inverse = tensor.inv().applyfunc(sp.simplify)
gammas = [[[sp.simplify(sum(inverse[a, d] * (sp.diff(tensor[d, b], coords[c_]) + sp.diff(tensor[d, c_], coords[b]) - sp.diff(tensor[b, c_], coords[d]))
                            for d in IDX) / 2) for c_ in IDX] for b in IDX] for a in IDX]
ricci_f = sp.zeros(4, 4)
for b in IDX:
    for c_ in IDX:
        ricci_f[b, c_] = sp.simplify(sum(sp.diff(gammas[a][b][c_], coords[a]) - sp.diff(gammas[a][b][a], coords[c_])
                                         + sum(gammas[a][a][d] * gammas[d][b][c_] - gammas[a][c_][d] * gammas[d][b][a] for d in IDX)
                                         for a in IDX))
print("   alpha_s = r / (r + m),  gamma^2 = 1 + r^2 m / (4 r^3 + 6 r^2 m + 4 r m^2 + m^3),  m = G M / c^2")
print("   u.u =", sp.simplify(-gamma_squared + r ** 2 * mass / cubic), "   Ricci tensor of S identically zero:", ricci_f == sp.zeros(4, 4))
print("   S_theta_theta = (areal radius)^2 =", sp.factor(tensor[2, 2]), "   -S_tt =", sp.factor(-tensor[0, 0]),
      " = 1 - 2m/(r + m):", sp.simplify(-tensor[0, 0] - (1 - 2 * mass / (r + mass))) == 0)
print("   far from the body: alpha_s^2 =", sp.series(alpha_s ** 2, mass, 0, 3), "   gamma^2 - 1 =", sp.series(gamma_squared - 1, mass, 0, 2))
print("""   => the printed form of the tensor, with the medium flowing radially at v^2 ~ G M / (4 r) and at rest at infinity,
      is an exact vacuum solution of the author's eq. (32): Schwarzschild's geometry, with areal radius r + G M/c^2.
      Its alpha_s^2 agrees with the printed 1 - 2 G M/(r c^2) to first order.  The printed static matrix (u = 0,
      alpha_s^2 = 1 - 2 G M/(r c^2), Cartesian) is not a solution beyond first order.""")
iso = sp.Symbol("rho", positive=True)
matrix_form = sp.diag(-(1 - 2 * mass / iso), 1 / (1 - 2 * mass / iso), iso ** 2 / (1 - 2 * mass / iso), iso ** 2 * sp.sin(th) ** 2 / (1 - 2 * mass / iso))
cm = (tt, iso, th, ph)
inv_m = matrix_form.inv()
gam_m = [[[sum(inv_m[a, d] * (sp.diff(matrix_form[d, b], cm[c_]) + sp.diff(matrix_form[d, c_], cm[b]) - sp.diff(matrix_form[b, c_], cm[d]))
               for d in IDX) / 2 for c_ in IDX] for b in IDX] for a in IDX]
ricci_tt = sp.simplify(sum(sp.diff(gam_m[a][0][0], cm[a]) - sp.diff(gam_m[a][0][a], cm[0])
                           + sum(gam_m[a][a][d] * gam_m[d][0][0] - gam_m[a][0][d] * gam_m[d][0][a] for d in IDX) for a in IDX))
print("   R_tt of the printed static matrix diag(-a, 1/a, 1/a, 1/a), a = 1 - 2m/rho:", sp.factor(ricci_tt), " (second order in m: not a vacuum solution)")

