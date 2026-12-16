"""The electric-era evals of the electromagnetism pack (evals/electromagnetism/hist-*).

Maxwell's equations in a medium of dielectric capacity K and magnetic capacity mu have transverse
wave solutions of speed V = 1 / sqrt(K mu) (Treatise, art. 786; in modern symbols 1 / sqrt(eps mu)).
The force between charges defines the electrostatic unit of charge (K = 1 in air), the force between
currents the electromagnetic unit (mu = 1 in air); written in either system the product K mu for air
is 1 / v^2, where v is the number of electrostatic units in one electromagnetic unit.  So V = v.
Nothing else is needed, and no value of the speed of light is taken from optics: the answer is the
bench measurement returned as a speed.
"""
from pe_theory import Abstain, observable


@observable("light.speed_from_unit_ratio")
def light_speed_from_unit_ratio(inputs, ctx):
    ratios = inputs["units_ratio_m_s"]
    ratios = ratios if isinstance(ratios, list) else [ratios]
    if any(ratio <= 0 for ratio in ratios):
        raise Abstain("the ratio of the units is a positive velocity")
    relative_permittivity = relative_permeability = 1.0        # air, to three parts in ten thousand
    return {"light_speed_m_s": [ratio / (relative_permittivity * relative_permeability) ** 0.5 for ratio in ratios]}
