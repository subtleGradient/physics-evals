"""The Diosi-Penrose model on the quantum pack: where gravity-related collapse does nothing.

The model (as set out in Donadi et al., arXiv:2111.13490, pp. 3-8 of the PDF): a superposition of two
positions of a mass distribution decays in a time

    tau = hbar / Delta_E ,     Delta_E(d) = -8 pi G Int Int mu(r) [mu(r' + d) - mu(r')] / |r - r'| dr dr'     (Eqs. 1, 2)

where mu is the mass density, smeared over a length R0.  Delta_E is the gravitational self-energy of
the DIFFERENCE of the two mass distributions.

The experiments of evals/quantum superpose polarizations of photons, or spin states of atoms held in
traps, or two paths of one photon.  In none of them do the branches differ in where mass is:
a photon has no rest mass for mu to describe, and the two spin states of an atom have the same mass
density.  Delta_E is zero, the collapse time is infinite, and the model's master equation reduces to
the Schroedinger equation: "gravity, whose effects are negligible at the level of atoms and molecules"
(p. 3).  The answers are therefore those of quantum theory, borrowed from theories/quantum-theory, the row it
declared.  That is a consequence of Eqs. 1-2, not an extra postulate, but nothing the model adds is
tested by these cells.

The model's other consequence, a universal diffusion of all matter that makes charged particles
radiate (Eq. 4, p. 8), is what has been tested; no eval on this board asks for it.  See the README.
"""
from pe_theory import borrow

borrow("quantum-theory", "modules/quantum_foundations.py")
