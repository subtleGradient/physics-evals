"""Weight counts nucleons; inertia is the measured mass."""
from pe_theory import observable


def nucleons_per_unit_mass(z, n, mass_u):
    return (z + n) / mass_u


@observable("freefall.eotvos_parameter")
def eotvos_parameter(inputs, ctx):
    """The acceleration of a body is its weight over its inertia, proportional to (Z + N)/mass.
    Electrons carry no weight here and binding energy none either, so the handle
    (binding_energy_weight_ratio) has nothing to act on."""
    b_a = nucleons_per_unit_mass(inputs["z_a"], inputs["n_a"], inputs["mass_a_u"])
    b_b = nucleons_per_unit_mass(inputs["z_b"], inputs["n_b"], inputs["mass_b_u"])
    return {"eotvos_parameter": 2.0 * (b_a - b_b) / (b_a + b_b)}
