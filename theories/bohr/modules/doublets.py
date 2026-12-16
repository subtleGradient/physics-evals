"""Bohr's atom of 1913 has one energy for each orbit: no level is double.

The energy of the valence electron depends on n alone (see alkali.py), so the two levels that the
spectroscopists call j = l + 1/2 and j = l - 1/2 coincide and their interval is zero.  The 1913 theory has
no spin and no relativity with which to split them.
"""
from pe_theory import observable


@observable("atom.fine_structure_interval")
def fine_structure_interval(inputs, ctx):
    return {"interval_ev": 0.0 * inputs["n"]}
