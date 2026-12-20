"""Spontaneous radiation from matter at rest in quantum theory: none.  Owner: pk-limits (session 3).  Additive file.

The chain:

  1. The state of a closed system changes in time only by the Schroedinger equation (unitary evolution);
     there is no other process.
  2. The germanium crystal and the atoms of its shield are in stationary states of matter coupled to the
     electromagnetic field: the ground state, plus thermal excitations of the lattice at the meV scale.
  3. The expected number of photons in any mode is constant in a stationary state, and a state of lowest
     energy cannot emit a photon of 1 to 3.8 MeV: there is no lower state to go to.  Thermal excitations
     carry a millionth of the energy needed, suppressed by exp(-E/kT).

Hence matter that is not radioactive emits nothing in the window.  Radioactive nuclei (excited or unstable
states) do emit; those are the 'known radionuclides' whose contribution the question subtracts.  Cosmic
rays that reach the detector are also outside the question's subtraction; quantum theory does not say
how many there are in this laboratory, and no allowance for them is made here: the answer is zero.
"""
from pe_theory import observable


@observable("collapse.spontaneous_radiation_counts")
def excess_counts(inputs, ctx):
    return {"excess_counts": 0.0}
