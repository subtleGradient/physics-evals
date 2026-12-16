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
