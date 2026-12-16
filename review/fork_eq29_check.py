#!/usr/bin/env python3
"""Independent numerical check (reviewer) of theories/asymmetric-tensor-fork/derivations/linearised_field_equation.py.

Eq. (29) of the collaborator's preprint:  Inc(h)^{mu nu} = (1/4) eps^{mu a g r} eps^{nu b d s} eta_{rs} d_a d_b h_{g d}.
In momentum space d_a -> i k_a.  Checked with random complex numbers, not symbols, and written without
looking at the helper's implementation:
  (a) on a symmetric h, Inc(h) is a constant times the linearised Einstein tensor;
  (b) on an antisymmetric A, Inc(A) is a constant times d_g H^{g mu nu}, H = dA (cyclic curl), hence zero when dA = 0;
  (c) number of propagating modes of Inc(h) = 0: dim of solutions on the light cone minus dim off it.
"""
import itertools
import numpy as np

rng = np.random.default_rng(3)
eta = np.diag([-1.0, 1, 1, 1])
eps = np.zeros((4, 4, 4, 4))
for p in itertools.permutations(range(4)):
    eps[p] = np.linalg.det(np.eye(4)[list(p)])


def inc(h, k):
    """h, k with lower indices; epsilons as printed (upper), contracted with eta_{rs}."""
    return 0.25 * np.einsum("magr,nbds,rs,a,b,gd->mn", eps, eps, eta, 1j * k, 1j * k, h)


def einstein_lin(h, k):
    """G_{mu nu} linearised, lower indices, d -> i k; returned with indices raised."""
    ku = eta @ k
    tr = np.einsum("ab,ab->", eta, h)
    # R_{mn} = 1/2 (d_a d_m h^a_n + d_a d_n h^a_m - box h_mn - d_m d_n h); with d -> i k each pair gives a minus sign
    R = 0.5 * (-(np.outer(k, ku @ h) + np.outer(ku @ h, k)) + (k @ ku) * h + np.outer(k, k) * tr)
    Rs = np.einsum("ab,ab->", eta, R)
    G = R - 0.5 * eta * Rs
    return eta @ G @ eta


k = rng.normal(size=4)
S = rng.normal(size=(4, 4)); S = S + S.T
A = rng.normal(size=(4, 4)); A = A - A.T
IS, IA, GS = inc(S, k), inc(A, k), einstein_lin(S, k)
ratio = IS[np.abs(GS) > 1e-9] / GS[np.abs(GS) > 1e-9]
print("(a) Inc(S) / G_lin(S): min %.6f max %.6f  (a constant => proportional)" % (ratio.real.min(), ratio.real.max()))
print("    Inc(S) symmetric:", np.allclose(IS, IS.T), "  Inc(A) antisymmetric:", np.allclose(IA, -IA.T))

# (b) H_{g m n} = d_g A_mn + d_m A_ng + d_n A_gm ; divergence d^g H_{g m n}
H = 1j * (np.einsum("g,mn->gmn", k, A) + np.einsum("m,ng->gmn", k, A) + np.einsum("n,gm->gmn", k, A))
div = np.einsum("g,gmn->mn", 1j * (eta @ k), H)
div_up = eta @ div @ eta
r = IA[np.abs(div_up) > 1e-9] / div_up[np.abs(div_up) > 1e-9]
print("(b) Inc(A) / d_g H^{g mu nu}: min %.6f max %.6f" % (r.real.min(), r.real.max()))
p = rng.normal(size=4)
Aclosed = np.outer(k, p) - np.outer(p, k)
print("    Inc(A) for A = k ^ p (dA = 0): max |entry| = %.2e" % np.abs(inc(Aclosed, k)).max())


def modes(basis, name):
    """dim ker of h -> Inc(h) on the span of 'basis', off and on the light cone."""
    def nullity(kv):
        M = np.array([inc(b, kv).ravel() for b in basis]).T
        return len(basis) - np.linalg.matrix_rank(M, tol=1e-9)
    off = nullity(np.array([-1.3, 0, 0, 0.7])); on = nullity(np.array([-1.0, 0, 0, 1.0]))
    print("(c) %-44s components %2d  solutions off the cone %d (gauge), on the cone %d  => waves %d" % (name, len(basis), off, on, on - off))


def E(i, j, sym):
    m = np.zeros((4, 4)); m[i, j] = 1; m[j, i] = sym
    if i == j: m[i, j] = 1
    return m


modes([E(i, j, 1) for i in range(4) for j in range(i, 4)], "general symmetric h")
modes([E(i, j, -1) for i in range(4) for j in range(i + 1, 4)], "general antisymmetric A")
scalar = np.diag([-2.0, -2, -2, -2])            # h_00 = -2 Phi, h_ij = -2 Phi delta_ij
modes([scalar] + [E(0, i, 1) for i in (1, 2, 3)], "printed symmetric part: Phi and S_0i")

# (d) angular integral behind the scalar quadrupole power: <(n_i n_j Q_ij)^2> over the sphere = (2 Q:Q + (tr Q)^2)/15
Q = rng.normal(size=(3, 3)); Q = Q + Q.T
n = rng.normal(size=(400000, 3)); n /= np.linalg.norm(n, axis=1)[:, None]
mc = np.mean(np.einsum("ni,nj,ij->n", n, n, Q) ** 2)
print("(d) <(nnQ)^2> Monte Carlo %.4f   (2 Q:Q + tr^2)/15 = %.4f" % (mc, (2 * np.sum(Q * Q) + np.trace(Q) ** 2) / 15))
print("    circular orbit, tr I''' = 0:  P_scalar/P_GR = [(1/16 pi)(4 pi/15) 2] / (1/5) = %.5f" % ((1 / (16 * np.pi)) * (4 * np.pi / 15) * 2 / (1 / 5)))
