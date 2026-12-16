"""Radiation emitted by matter under Diosi-Penrose collapse, with Penrose's length.

Donadi et al., arXiv:2111.13490, Eq. (4): the collapse noise makes each nucleus of atomic number N radiate

    d Gamma / d omega = (2/3) G e^2 N^2 N_atoms / (pi^(3/2) eps0 c^3 R0^3 omega).

The eval hands over the response of the set-up to exactly this rate: counts = sensitivity / L^3 when the
length in the formula is L.  The model supplies the length.  Penrose: the mass density of a particle is
m |psi|^2, so R0 is the size of the wave function of a nucleus, which in a crystal is its root-mean-square
displacement from the lattice site (p.16-17).  That displacement is a measured property of the crystal
and is an input of the eval.  No parameter is left.
"""
from pe_theory import observable


@observable("matter.spontaneous_radiation")
def spontaneous_radiation(inputs, ctx):
    return {"signal_counts": inputs["sensitivity_m3"] / inputs["nuclear_position_spread_m"] ** 3}
