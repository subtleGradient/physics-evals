"""Two bodies under the author's full equation with the author's tensor, to order 1/c^4 (Result 8).

Result 7 (linearised_field_equation.py, part F) showed that for ONE static body the printed covariant tensor,

    S = eta/alpha_s^2 + (1/alpha_s^2 - alpha_s^2) u u,        (P L167, L173)

read as the metric of the author's full equation G = (8 pi G/c^4) T (eq. 32, P L411; "the full non-linear
Section 12 curvature", P L375), has an exact solution with the medium flowing radially: Schwarzschild's geometry.
This script asks the next question: does that survive a second body?

Bookkeeping: e stands for 1/c.  alpha_s^2 = 1 - 2 e^2 U + e^4 a4, u_i = e w_i (the flow is of the order of the
orbital speeds, as in Result 7 where w^2 = G M/(4 r)), and a time derivative carries one more power of e.  Then

    S_00 = -1 + 2 e^2 U + e^4 g4,     g4 = -a4 + 4 U w^2
    S_0i = e^3 g_i,                   g_i = -4 U w_i
    S_ij = (1 + 2 e^2 U) delta_ij + e^4 h_ij,   h_ij = (4 U^2 - a4) delta_ij + 4 U w_i w_j

Part A  (any sources, Cartesian).  The Ricci tensor of a metric of this post-Newtonian form, with U, g4, g_i
        and h_ij arbitrary functions: R_00 through e^4 and R_0i through e^3 do not contain h_ij.
Part B  One static body: the flow of Result 7 makes every component vanish through e^4 (a check of the machinery).
Part C  One static body in the field of a distant one, to first order in that field, multipole by multipole
        (l = 1: a uniform field, in which a body at rest is not in equilibrium; l = 2: the tidal field).  Unknowns: the perturbations of the radial and the
        tangential flow and of a4, three functions of r.  Every component of the Ricci tensor must vanish outside
        the body.

Part D  Control: the same two configurations with all six spatial components free (general relativity).
Part E  The other one-body flows, w0^2 = m/(4r) + k, and the same obstruction for every k.

Nothing is fitted and no measurement is used.  Run:
    PYTHONHASHSEED=0 python3 theories/asymmetric-tensor-fork/derivations/two_bodies_post_newtonian.py
About two minutes on an idle machine with that seed.  Nearly all of it is sympy simplifying the l = 2 case of
part C; that step took six minutes with another hash seed and more than eight on a loaded machine (the results do
not depend on either).  With --quick the l = 2 case of part C is skipped and the run takes under a minute; part E
contains it (k = 0, without the body's own quadrupole q) and is fast because it reduces the expressions by hand.
"""
import sys

import sympy as sp

QUICK = "--quick" in sys.argv

e, t, m, q = sp.symbols("e t m q", positive=True)


def truncate(expr, order, linear_in_t=False):
    expr = sp.expand(expr)
    expr = sum(expr.coeff(e, k) * e ** k for k in range(order + 1))
    if linear_in_t:
        expr = sp.expand(expr)
        expr = expr.coeff(t, 0) + t * expr.coeff(t, 1)
    return expr


def ricci(metric, eta, coords, order=4, slow_time=False, linear_in_t=False):
    """Ricci tensor of metric = eta + H with H = O(e^2), through e^order.  eta is flat in the coordinates given.
    With slow_time, d/dx^0 carries a factor e (sources move slowly)."""
    cut = lambda expr: truncate(expr, order, linear_in_t)

    def d(expr, k):
        out = sp.diff(expr, coords[k])
        return e * out if (slow_time and k == 0) else out

    H = (metric - eta).applyfunc(cut)
    inv = eta.inv()
    first = inv * H * inv
    inverse = (inv - first + first * H * inv).applyfunc(cut)
    g = eta + H
    gamma = [[[0] * 4 for _ in range(4)] for _ in range(4)]
    for a in range(4):
        for b in range(4):
            for c in range(b, 4):
                total = 0
                for k in range(4):
                    if inverse[a, k] != 0:
                        total += inverse[a, k] * (d(g[k, c], b) + d(g[k, b], c) - d(g[b, c], k)) / 2
                gamma[a][b][c] = gamma[a][c][b] = cut(total)
    out = sp.zeros(4, 4)
    for b in range(4):
        for c in range(b, 4):
            total = 0
            for a in range(4):
                total += d(gamma[a][b][c], a) - d(gamma[a][a][c], b)
                for k in range(4):
                    total += gamma[a][a][k] * gamma[k][b][c] - gamma[a][b][k] * gamma[k][a][c]
            out[b, c] = out[c, b] = cut(total)
    return out


def printed_tensor(eta, alpha_squared, u_space, inverse_space_metric):
    """eta/alpha^2 + (1/alpha^2 - alpha^2) u u with u = (-gamma, u_1, u_2, u_3), a unit vector of eta."""
    norm = sum(inverse_space_metric[i] * u_space[i] ** 2 for i in range(3))
    u = sp.Matrix([-sp.sqrt(1 + norm)] + list(u_space))
    return eta / alpha_squared + (1 / alpha_squared - alpha_squared) * (u * u.T)


def series(expr, order=4):
    return sp.series(expr, e, 0, order + 1).removeO()


# ---------------------------------------------------------------- Part A
print("A. General post-Newtonian form, arbitrary functions (Cartesian; d/dT carries a factor e)")
T, x, y, z = sp.symbols("T x y z", real=True)
cart = [T, x, y, z]
flat = sp.diag(-1, 1, 1, 1)
fn = lambda name: sp.Function(name)(T, x, y, z)
U, g4, a4 = fn("U"), fn("g4"), fn("a4")
gi = [fn("g%d" % i) for i in (1, 2, 3)]
w = [fn("w%d" % i) for i in (1, 2, 3)]
h = sp.Matrix(3, 3, lambda i, j: fn("h%d%d" % (min(i, j) + 1, max(i, j) + 1)))
general = sp.zeros(4, 4)
general[0, 0] = -1 + 2 * e ** 2 * U + e ** 4 * g4
for i in range(3):
    general[0, i + 1] = general[i + 1, 0] = e ** 3 * gi[i]
    for j in range(3):
        general[i + 1, j + 1] = (1 + 2 * e ** 2 * U) * (1 if i == j else 0) + e ** 4 * h[i, j]
R = ricci(general, flat, cart, order=4, slow_time=True)
h_functions = {h[i, j].func for i in range(3) for j in range(3)}
lap = lambda f: sum(sp.diff(f, c, 2) for c in (x, y, z))
r00 = {k: sp.expand(R[0, 0]).coeff(e, k) for k in (2, 3, 4)}
print("   R_00 at e^2:", sp.simplify(r00[2]), "  (= -Laplacian U:", sp.simplify(r00[2] + lap(U)) == 0, ")")
print("   R_00 at e^4 contains h_ij:", bool(h_functions & {f.func for f in r00[4].atoms(sp.Function)}))
expected = (-lap(g4 + 2 * U ** 2) / 2 + 4 * U * lap(U)
            + sum(sp.diff(gi[i], T, cart[i + 1]) for i in range(3)) - 3 * sp.diff(U, T, 2))
print("   R_00 at e^4 = -1/2 Lap (g4 + 2 U^2) + 4 U Lap U + d_T div g - 3 d_T^2 U:", sp.simplify(r00[4] - expected) == 0)
print("      so outside the sources, for static fields: Lap (g4 + 2 U^2) = 0, whatever h_ij and g_i are")
curl_curl = [sp.simplify(sp.expand(R[0, i + 1]).coeff(e, 3)
                         - (-lap(gi[i]) / 2 + sp.diff(sum(sp.diff(gi[j], cart[j + 1]) for j in range(3)), cart[i + 1]) / 2
                            - 2 * sp.diff(U, T, cart[i + 1]))) for i in range(3)]
print("   R_0i at e^3 = -1/2 Lap g_i + 1/2 d_i div g - 2 d_T d_i U:", all(c == 0 for c in curl_curl))
for i in range(3):
    r0i = sp.expand(R[0, i + 1]).coeff(e, 3)
    print("   R_0%d at e^3 contains h_ij:" % (i + 1), bool(h_functions & {f.func for f in r0i.atoms(sp.Function)}))
rij_has_h = any(h_functions & {f.func for f in sp.expand(R[i + 1, j + 1]).coeff(e, 4).atoms(sp.Function)} for i in range(3) for j in range(3))
print("   R_ij at e^4 contains h_ij:", bool(rij_has_h), "  R_ij at e^2:", [sp.simplify(sp.expand(R[i + 1, j + 1]).coeff(e, 2) + (lap(U) if i == j else 0)) for i in range(3) for j in range(i, 3)], "(after adding delta_ij Laplacian U)")

S = printed_tensor(flat, 1 - 2 * e ** 2 * U + e ** 4 * a4, [e * wi for wi in w], [1, 1, 1])
S = S.applyfunc(lambda expr: sp.expand(series(expr)))
w2 = sum(wi ** 2 for wi in w)
checks = [sp.simplify(S[0, 0] - (-1 + 2 * e ** 2 * U + e ** 4 * (-a4 + 4 * U * w2))) == 0]
checks += [sp.simplify(truncate(S[0, i + 1], 3) - e ** 3 * (-4 * U * w[i])) == 0 for i in range(3)]
checks += [sp.simplify(S[i + 1, j + 1] - ((1 + 2 * e ** 2 * U) * (1 if i == j else 0)
                                           + e ** 4 * ((4 * U ** 2 - a4) * (1 if i == j else 0) + 4 * U * w[i] * w[j]))) == 0
           for i in range(3) for j in range(3)]
print("   the printed tensor has this form with g4 = -a4 + 4 U w^2, g_i = -4 U w_i, h_ij = (4U^2 - a4) delta_ij + 4 U w_i w_j:", all(checks))

# ---------------------------------------------------------------- Parts B and C
r, th, ph = sp.symbols("r theta phi", positive=True)
sph = [T, r, th, ph]
flat_sph = sp.diag(-1, 1, r ** 2, r ** 2 * sp.sin(th) ** 2)
inverse_space = [1, 1 / r ** 2, 1 / (r ** 2 * sp.sin(th) ** 2)]

print("B. One static body: alpha_s^2 = 1 - 2 m/r + 3 m^2/r^2, radial flow w^2 = m/(4 r)")
S = printed_tensor(flat_sph, 1 - 2 * e ** 2 * m / r + 3 * e ** 4 * m ** 2 / r ** 2, [e * sp.sqrt(m / (4 * r)), 0, 0], inverse_space)
S = S.applyfunc(lambda expr: sp.simplify(series(expr)))
R = ricci(S, flat_sph, sph)
print("   Ricci tensor through e^4, ten components:", [sp.simplify(R[i, j]) for i in range(4) for j in range(i, 4)])

names = {(0, 0): "tt", (0, 1): "tr", (0, 2): "t theta", (1, 1): "rr", (1, 2): "r theta", (2, 2): "theta theta", (3, 3): "phi phi"}


def perturbed(l):
    """First order in t: U = m/r + t (r^l + q r^-(l+1)) P_l; flow (sqrt(m/4r) + t a P_l, t b dP_l/dtheta, 0); a4 = 3m^2/r^2 + t A P_l."""
    c = sp.cos(th)
    P = {1: c, 2: (3 * c ** 2 - 1) / 2}[l]
    a, b, A = (sp.Function(name)(r) for name in "abA")
    U = m / r + t * (r ** l + q / r ** (l + 1)) * P
    S = printed_tensor(flat_sph, 1 - 2 * e ** 2 * U + e ** 4 * (3 * m ** 2 / r ** 2 + t * A * P),
                       [e * (sp.sqrt(m / (4 * r)) + t * a * P), e * t * b * sp.diff(P, th), 0], inverse_space)
    S = S.applyfunc(lambda expr: sp.expand(sp.series(series(expr), t, 0, 2).removeO()))
    R = ricci(S, flat_sph, sph, linear_in_t=True)
    first = {name: sp.simplify(sp.expand(R[i, j]).coeff(t, 1)) for (i, j), name in names.items()}
    zeroth = [sp.simplify(sp.expand(R[i, j]).coeff(t, 0)) for (i, j) in names]
    return first, zeroth, (a, b, A), P


for l in ((1,) if QUICK else (1, 2)):
    print("C. l = %d: a body of mass m in the field t (r^%d + q/r^%d) P_%d of distant matter, first order in t" % (l, l, l + 1, l))
    first, zeroth, (a, b, A), P = perturbed(l)
    print("   order t^0 (must vanish by B):", zeroth)
    c = sp.cos(th)
    dP = sp.diff(P, th)
    # (1) the 0i equations: the flow perturbation is fixed by b alone
    tr = sp.simplify(first["tr"] / P / e ** 3)
    a_solution = sp.solve(tr, a)[0]
    print("   tr = 0 gives  a =", sp.simplify(a_solution))
    sub_a = lambda expr: sp.simplify(expr.subs(a, a_solution).doit())
    print("   t theta then vanishes identically:", sub_a(first["t theta"]) == 0)
    # (2) tt: Poisson equation for g4 + 2U^2
    w0 = sp.sqrt(m / (4 * r))
    g4_first = (-A + 4 * (r ** l + q / r ** (l + 1)) * w0 ** 2 + 4 * (m / r) * 2 * w0 * a) * P
    twoU2_first = 4 * (m / r) * (r ** l + q / r ** (l + 1)) * P
    Y = g4_first + twoU2_first
    lap_Y = sp.diff(r ** 2 * sp.diff(Y, r), r) / r ** 2 + sp.diff(sp.sin(th) * sp.diff(Y, th), th) / (r ** 2 * sp.sin(th))
    print("   tt = -1/2 Laplacian(g4 + 2U^2) at e^4, for any a, b:", sp.simplify(first["tt"] / e ** 4 + lap_Y / 2) == 0)
    print("      so g4 = -2 U^2 (Einstein's second-order potential, beta = 1), whatever the flow")
    A_solution = sp.solve(sp.simplify(Y / P), A)[0]
    sub = lambda expr: sp.simplify(expr.subs(A, A_solution).doit().subs(a, a_solution).doit())
    # (3) the spatial equations, with a and A eliminated: conditions on b alone
    rth = sp.simplify(sub(first["r theta"]) / dP / e ** 4)
    rr = sp.simplify(sub(first["rr"]) / P / e ** 4)
    thth = sub(first["theta theta"]) / e ** 4
    phph = sub(first["phi phi"]) / e ** 4 / sp.sin(th) ** 2
    angular_trace = sp.simplify((thth + phph) / P)
    angular_tracefree = sp.simplify(thth - phph)
    print("   remaining conditions on b(r):")
    print("      r theta            :", sp.factor(rth), "= 0")
    print("      rr                 :", sp.factor(rr), "= 0")
    print("      angular trace      :", sp.factor(angular_trace), "= 0")
    print("      angular trace-free :", sp.factor(angular_tracefree), "= 0")
    if l == 1:
        solution = sp.dsolve(sp.Eq(sp.numer(sp.together(rth)), 0), b)
        print("      r theta solved:", solution)
        b_solution = solution.rhs
        residuals = [sp.simplify(expr.subs(b, b_solution).doit()) for expr in (rr, angular_trace, angular_tracefree)]
        print("      the other three then read:", residuals, " -> the angular trace is left with a constant: no solution.")
        print("      Part D shows that general relativity has none either: a body held at rest in a uniform field is not in equilibrium.")
    else:
        beta = sp.Symbol("beta")
        tracefree_ode = sp.simplify(angular_tracefree / sp.sin(th) ** 2)
        print("      trace-free reduces to:", sp.factor(tracefree_ode), "= 0")
        b_solution = sp.dsolve(sp.Eq(sp.numer(sp.together(tracefree_ode)), 0), b).rhs
        b_solution = b_solution.subs(list(b_solution.free_symbols - {r, m, q})[0], beta) if (b_solution.free_symbols - {r, m, q}) else b_solution
        print("      its general solution: b =", b_solution)
        left = sp.simplify(rth.subs(b, b_solution).doit())
        print("      r theta with that b:", sp.factor(left), " (must vanish for all r)")
        powers = sp.Poly(sp.expand(sp.numer(sp.together(left)) ), sp.sqrt(r)).all_coeffs() if False else None
        print("      coefficients of the distinct powers of r:", sp.collect(sp.expand(left * r ** 6), r, evaluate=False))


# ---------------------------------------------------------------- Part D
print("D. Control: the same configurations with all six spatial components free (general relativity)")


def control(l):
    """g_tt = -1 + 2 e^2 U - 2 e^4 U^2, g_ij = (1 + 2 e^2 U) flat_ij + e^4 h_ij with h_ij the isotropic one-body term
    (3/2)(m/r)^2 flat_ij plus t times the general even-parity perturbation of multipole l, as powers of r:
    h_rr = cH m r^(l-1) P, h_r theta = cJ m r^l dP, h_theta theta = m r^(l+1) (cK P + cG d2P), h_phi phi likewise."""
    c = sp.cos(th)
    P = {1: c, 2: (3 * c ** 2 - 1) / 2}[l]
    dP, d2P = sp.diff(P, th), sp.diff(P, th, 2)
    cH, cJ, cK, cG = sp.symbols("cH cJ cK cG")
    U = m / r + t * r ** l * P
    metric = sp.zeros(4, 4)
    metric[0, 0] = -1 + 2 * e ** 2 * U - 2 * e ** 4 * U ** 2
    iso = sp.Rational(3, 2) * (m / r) ** 2
    metric[1, 1] = 1 + 2 * e ** 2 * U + e ** 4 * (iso + t * cH * m * r ** (l - 1) * P)
    metric[1, 2] = metric[2, 1] = e ** 4 * t * cJ * m * r ** l * dP
    metric[2, 2] = r ** 2 * (1 + 2 * e ** 2 * U) + e ** 4 * (iso * r ** 2 + t * m * r ** (l + 1) * (cK * P + cG * d2P))
    metric[3, 3] = sp.sin(th) ** 2 * (r ** 2 * (1 + 2 * e ** 2 * U) + e ** 4 * (iso * r ** 2 + t * m * r ** (l + 1) * (cK * P + cG * sp.cos(th) / sp.sin(th) * dP)))
    R = ricci(metric, flat_sph, sph, linear_in_t=True)
    equations = []
    for (i, j) in names:
        expr = sp.simplify(sp.expand(R[i, j]).coeff(t, 1))
        zero = sp.simplify(sp.expand(R[i, j]).coeff(t, 0))
        assert zero == 0, (names[(i, j)], zero)
        if expr != 0:
            poly = sp.Poly(sp.expand(sp.simplify(expr * r ** 3 / (m * e ** 4)).subs(sp.sin(th) ** 2, 1 - c ** 2)), c)
            equations += [coefficient for coefficient in poly.all_coeffs() if coefficient != 0]
    equations = [sp.simplify(eq / r ** sp.degree(eq, r)) if sp.degree(sp.numer(sp.together(eq)), r) else eq for eq in equations]
    solution = sp.solve(equations, [cH, cJ, cK, cG], dict=True)
    return equations, solution


for l in (1, 2):
    equations, solution = control(l)
    print("   l = %d: %d algebraic conditions on (cH, cJ, cK, cG); solutions:" % (l, len(equations)), solution if solution else "NONE")
print("   l = 1 has no solution in general relativity either: a body at rest in a uniform field is not in equilibrium.")
print("   l = 2 has a two-parameter family (the two parameters are the choice of spatial coordinates): the obstruction")
print("   found in part C for l = 2 is the printed tensor's, not the configuration's.")


# ---------------------------------------------------------------- Part E
print("E. The other one-body flows: w0^2 = m/(4r) + k solves the one-body equations for every constant k >= 0")
print("   (k is the square of a radial speed of the medium far from the body; k = 0 is a medium at rest there).")
k = sp.Symbol("k", positive=True)
W = sp.Function("W")(r)                                      # W^2 = m/(4r) + k, kept as a symbol until the end
d1 = -m / (8 * r ** 2 * W)
d2 = sp.diff(d1, r).subs(sp.Derivative(W, r), d1)
d3 = sp.diff(d2, r).subs(sp.Derivative(W, r), d1)
d4 = sp.diff(d3, r).subs(sp.Derivative(W, r), d1)
Wv = sp.Symbol("Wv", positive=True)


def reduce_derivatives(expr):
    return expr.subs(sp.Derivative(W, (r, 4)), d4).subs(sp.Derivative(W, (r, 3)), d3).subs(sp.Derivative(W, (r, 2)), d2).subs(sp.Derivative(W, r), d1)


def reduce_powers(expr):
    expr = sp.expand(reduce_derivatives(sp.expand(expr))).subs(W, Wv)
    numerator, denominator = sp.fraction(sp.together(expr))
    numerator = sp.rem(sp.Poly(sp.expand(numerator), Wv), sp.Poly(Wv ** 2 - m / (4 * r) - k, Wv)).as_expr()
    return sp.simplify(numerator / denominator)


c = sp.cos(th)
P = (3 * c ** 2 - 1) / 2
dP = sp.diff(P, th)
a, b, A = (sp.Function(name)(r) for name in "abA")
U = m / r + t * r ** 2 * P
S = printed_tensor(flat_sph, 1 - 2 * e ** 2 * U + e ** 4 * (2 * (m / r) ** 2 + 4 * (m / r) * (m / (4 * r) + k) + t * A * P),
                   [e * (W + t * a * P), e * t * b * dP, 0], inverse_space)
S = S.applyfunc(lambda expr: sp.expand(sp.series(series(expr), t, 0, 2).removeO()))
R = ricci(S, flat_sph, sph, linear_in_t=True)
print("   one body, all components at order t^0:", [reduce_powers(sp.expand(R[i, j]).coeff(t, 0)) for (i, j) in names])
first = {name: sp.expand(R[i, j]).coeff(t, 1) for (i, j), name in names.items()}
a_solution = sp.solve(sp.simplify(reduce_derivatives(first["tr"]) / P / e ** 3), a)[0]
with_a = lambda expr: reduce_derivatives(reduce_derivatives(expr).subs(a, a_solution).doit())
rth = sp.simplify(reduce_powers(with_a(first["r theta"])) / dP / e ** 4)
tracefree = sp.simplify((reduce_powers(with_a(first["theta theta"])) - reduce_powers(with_a(first["phi phi"])) / sp.sin(th) ** 2) / e ** 4 / sp.sin(th) ** 2)
print("   l = 2, angular trace-free:", sp.factor(tracefree), "= 0")
print("   l = 2, r theta           :", sp.factor(rth), "= 0      (Wv stands for w0 = sqrt(m/(4r) + k))")
f = r ** sp.Rational(3, 2) / sp.sqrt(m + 4 * k * r)
w0 = sp.sqrt((m + 4 * k * r) / (4 * r))
print("   trace-free is solved by b = beta r^(3/2)/sqrt(m + 4 k r) and by nothing else:",
      sp.simplify(tracefree.subs(Wv, w0).subs(b, f).doit()) == 0)
numerator = sp.numer(sp.together(rth)).subs(Wv, w0)
inhomogeneous = sp.simplify(numerator.subs(b, 0).doit())
homogeneous = sp.simplify(numerator.subs(b, f).doit() - inhomogeneous)       # the equation is linear in b
ratio = sp.simplify(homogeneous / inhomogeneous)
print("   r theta then reads beta x (homogeneous part) + (inhomogeneous part) = 0; homogeneous/inhomogeneous =", sp.factor(ratio))
print("   its derivative with respect to r:", sp.factor(sp.simplify(sp.diff(ratio, r))))
print("   which is not zero for any k >= 0, so no constant beta solves it: no solution")
