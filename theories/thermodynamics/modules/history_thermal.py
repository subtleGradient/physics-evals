"""N e from the Brownian movement of a charged drop, in the status quo (kinetic theory and the atom of charge).

A drop in a gas obeys  m dv/dt = -g v + random force,  with g its friction coefficient.  In
equilibrium at temperature T its mean kinetic energy per direction is kT/2 (equipartition), which
fixes the strength of the random force; integrating, the mean square displacement along one axis
in a time t long compared with m/g is  2 (kT/g) t  (Einstein 1905, Langevin 1908).

In a field E a drop with charge q = n e drifts at  q E / g;  under gravity at  m_eff g_grav / g.
Measuring both drifts and the Brownian spread eliminates g and the mass and gives
kT / e, that is R T / (N e) with k = R / N.  So the experiment measures N e.

In electrolysis one gram-equivalent of a substance is carried by N ions of valence one, each with
charge e: the charge that liberates it is N e.  If the drop's unit of charge is the ion's, the two
are the same number.
"""
from pe_theory import observable


@observable("brownian.avogadro_times_charge")
def avogadro_times_charge(inputs, ctx):
    return {"ne_brownian_esu": float(inputs["electrolysis_charge_per_equivalent_esu"])}
