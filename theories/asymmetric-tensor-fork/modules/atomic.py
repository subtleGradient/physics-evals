"""Atomic sector of the fork: out of scope, with the reasons.

The original (theories/asymmetric-tensor/modules/atomic.py) implements the Cheat Sheet's Bohr-type
shell formula E_n = -Z^2 alpha^2 m_e c^2 / (2 n^2) with no reduced mass, the one-electron binding
m_e c^2 (1 - sqrt(1 - (Z alpha)^2)) and a two-vortex closure for helium.  All three fail: the
hydrogen levels and the hydrogen-like ionization energies are measured to ten digits and the
formula lacks the reduced mass, the fine structure and the Lamb shift (the cells are flagged
insensitive: the answer ignores the nuclear mass the eval supplies); the helium closure is 40 per
cent off.

Nothing in the tensor gives the missing terms: the Cheat Sheet takes alpha and m_e as inputs and
reproduces Bohr.  The fork declares the atomic pack out of scope (theory.yaml: scope) and abstains.
"""
from pe_theory import Abstain, observable

REASON = ("out of the fork's scope: the Cheat Sheet's atomic statements are Bohr's formulas without reduced mass, "
          "fine structure or Lamb shift and fail the ten-digit data; no reading of the tensor supplies the missing terms")


@observable("atom.level_energy")
def level_energy(inputs, ctx):
    raise Abstain(REASON)


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    raise Abstain(REASON)
