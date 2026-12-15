#!/usr/bin/env python3
"""Check by computer algebra: the defect density of a strained continuum is curvature.

In the continuum theory of defects, a strain field e_ij that does not derive from
a displacement has a non-zero incompatibility tensor (Kroener)

    inc(e)_ij = eps_ikl eps_jmn d_k d_m e_ln ,

which measures the density of disclinations.  Read the strain as a metric,
g_ij = delta_ij + 2 e_ij.  This script verifies, for an arbitrary smooth strain
field in three dimensions and to first order in the strain, that

    inc(e)_ij = G_ij[g]          (G = Einstein tensor of g)

so "no defects" is "flat", and Einstein's equation G = kappa T reads "the defect
density of the medium equals the stress-energy of matter".  (Postulates P1-P3 of
the README make this the equation of motion; this script only checks the identity.)
"""
import itertools

import sympy as sp

x = sp.symbols("x0:3")
epsilon = sp.Symbol("epsilon")
e = sp.Matrix(3, 3, lambda i, j: sp.Function(f"e{min(i, j)}{max(i, j)}")(*x))
g = sp.eye(3) + 2 * epsilon * e
g_inverse = sp.eye(3) - 2 * epsilon * e          # first order is enough


def first_order(expression):
    return sp.expand(sp.series(sp.expand(expression), epsilon, 0, 2).removeO())


christoffel = [[[sum(g_inverse[a, d] * (sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d]))
                     for d in range(3)) / 2 for c in range(3)] for b in range(3)] for a in range(3)]


def ricci(b, c):
    total = 0
    for a in range(3):
        total += sp.diff(christoffel[a][b][c], x[a]) - sp.diff(christoffel[a][b][a], x[c])
        for d in range(3):
            total += christoffel[a][a][d] * christoffel[d][b][c] - christoffel[a][c][d] * christoffel[d][b][a]
    return first_order(total)


ricci_tensor = sp.Matrix(3, 3, ricci)
scalar = first_order(sum(g_inverse[i, j] * ricci_tensor[i, j] for i in range(3) for j in range(3)))
einstein = sp.Matrix(3, 3, lambda i, j: first_order(ricci_tensor[i, j] - g[i, j] * scalar / 2))

incompatibility = sp.Matrix(3, 3, lambda i, j: sum(
    sp.LeviCivita(i, k, l) * sp.LeviCivita(j, m, n) * sp.diff(e[l, n], x[k], x[m])
    for k, l, m, n in itertools.product(range(3), repeat=4)))

difference = (einstein - epsilon * incompatibility).applyfunc(sp.simplify)
assert difference == sp.zeros(3, 3), difference
print("verified: inc(e)_ij = G_ij[delta + 2e] to first order, for an arbitrary strain field in 3D")
