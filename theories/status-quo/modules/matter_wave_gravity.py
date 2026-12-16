"""A matter wave in the gravity of a laboratory source (eval cross/big-g-matter-wave).  Additive module
(helper pk-cross, session 3).

Two pieces of the status quo enter one expression:

  quantum mechanics   an atom of inertial mass m is a wave; between light pulses its phase along a path is
                      the classical action over hbar (Feynman's form of the Schrodinger equation; exact for a
                      Lagrangian at most quadratic, first order in a weak extra potential otherwise); a Raman
                      pulse of effective wave vector k changes its momentum by hbar k;
  gravity             the source puts the atom in the Newtonian potential Phi (the weak-field, slow-motion
                      limit of general relativity), and the atom's potential energy is m_g Phi with
                      m_g = m: the equivalence principle, which general relativity postulates.

Chain.  A pi/2 - pi - pi/2 sequence with pulse separation T sends the atom along two paths, A (kicked at 0,
stopped at T) and B (kicked at T), that differ by the recoil velocity hbar k / m and close at 2T.  The source
shifts the phase between them, to first order in its potential, by

    phi = -(m_g / hbar) * integral_0^2T [Phi(z_A(t)) - Phi(z_B(t))] dt.

The paths are a distance (hbar k / m) t apart, so the bracket is proportional to hbar k / m: Planck's constant
cancels, and the mass cancels as m_g / m.  To leading order in the path separation phi = k a T^2 with
a = -(m_g / m) dPhi/dz, the acceleration a falling stone would have.  The interferometer is an accelerometer
whose ruler is the wavelength of the light and whose reading does not depend on what falls.

What the experiment reports is the G for which this same expression, evaluated for its source masses, equals
the measured phase (Rosi et al.: 'the phase shift for an atom is obtained as 1/hbar times the classical
action').  So the G it reads is G_bulk * (m_g / m) * phi(hbar, m) / phi_model, where phi_model is the
reduction's phase per unit G.  In the status quo the two phases are one expression and m_g = m, and the
answer is the macroscopic G.  The module computes both from their definitions (the theory's with the atom's
mass and hbar, the model's in units where both are 1) so that a theory with another phase law, or another
m_g / m, can replace one function and get its own number.

Geometry used for the evaluation (the ratio does not depend on it; the derivations check varies it): a point
source of the given mass on the vertical axis, one cloud separation below the atom, which starts at rest.
The wave number of the light is not an input of the eval and does not affect the ratio; 10^7 per metre is used.
"""
from pe_theory import observable

WEIGHT_TO_INERTIA = 1.0              # m_g / m of the atom: the equivalence principle (postulated)
WAVE_NUMBER = 10.0 ** 7              # effective wave number of the light pulses, 1/m; cancels in the answer
PANELS = 200                         # Simpson panels per half of the sequence


def simpson(function, lower, upper, panels=PANELS):
    step = (upper - lower) / (2 * panels)
    total = function(lower) + function(upper)
    for index in range(1, 2 * panels):
        total += (4.0 if index % 2 else 2.0) * function(lower + index * step)
    return total * step / 3.0


def phase(g, source_mass, distance, pulse_separation, wave_number, mass, hbar, weight_to_inertia=WEIGHT_TO_INERTIA):
    """Phase between the two paths from the potential -g M / z of a point source, z measured up from the source."""
    recoil = hbar * wave_number / mass                                  # velocity given by one pulse
    top = distance + recoil * pulse_separation                          # where path A waits and path B ends

    def potential_difference(z_a, z_b):
        return -g * source_mass * (1.0 / z_a - 1.0 / z_b)

    first = simpson(lambda t: potential_difference(distance + recoil * t, distance), 0.0, pulse_separation)
    second = simpson(lambda t: potential_difference(top, distance + recoil * (t - pulse_separation)),
                     pulse_separation, 2.0 * pulse_separation)
    return -(weight_to_inertia * mass / hbar) * (first + second)


def leading_order_phase(g, source_mass, distance, pulse_separation, wave_number):
    """k a T^2 with a the acceleration of a classical body at the starting point (towards the source: negative)."""
    return wave_number * (-g * source_mass / distance ** 2) * pulse_separation ** 2


@observable("matterwave.newton_constant")
def newton_constant(inputs, ctx):
    g_bulk = inputs["g_bulk_m3_kg_s2"]
    geometry = (inputs["source_mass_kg"], inputs["cloud_separation_m"], inputs["pulse_separation_s"], WAVE_NUMBER)
    mass = inputs["probe_mass_u"] * ctx.constants["m_u"]
    theory = phase(g_bulk, *geometry, mass, ctx.constants["hbar"])
    # The reduction's model per unit G.  Its mass and hbar are set so that the recoil velocity is the same
    # (the experimenters know their atom); only their ratio enters.
    model_per_unit_g = phase(1.0, *geometry, mass / ctx.constants["hbar"], 1.0, weight_to_inertia=1.0)
    return {"g_read_m3_kg_s2": theory / model_per_unit_g}
