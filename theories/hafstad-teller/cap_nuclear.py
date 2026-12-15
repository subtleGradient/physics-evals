"""Alpha-particle model of Hafstad and Teller, Phys. Rev. 54 (1938) 681.

A nucleus with N = Z = 2k is k alpha particles in a close-packed arrangement, and
    B = k B_alpha + eps * bonds(k),
with bonds(k) the number of touching pairs: 0, 1, 3 for k = 1, 2, 3 (point, dumbbell, triangle) and
3k - 6 for k >= 4 (a tetrahedron, then each further alpha sits in a hollow and touches three).

The 3k - 6 rule is the generic count for such a cluster.  Hafstad and Teller's own table (from
memory) has one more bond than this at 28Si and 32S (16 and 19), from particular geometries; the
generic rule is used here so that nothing is tabulated.  No Coulomb term, so it must fail for
heavy nuclei; it makes no statement about any nuclide that is not alpha-conjugate.
"""
import numpy as np

from pe.sdk import Declined


def register(T):

    @T.capability("nucleus.binding_energy")
    def binding_energy(ctx, Z, N):
        Z, N = np.atleast_1d(Z), np.atleast_1d(N)
        if np.any(Z != N) or np.any(Z % 2 != 0) or np.any(Z < 2):
            raise Declined("the alpha-particle model speaks only about nuclei with N = Z = 2k")
        k = Z / 2.0
        bonds = np.where(k < 4, k * (k - 1.0) / 2.0, 3.0 * k - 6.0)
        return {"B": k * ctx.params["B_alpha"] + bonds * ctx.params["bond_energy"]}
