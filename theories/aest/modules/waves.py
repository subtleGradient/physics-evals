"""AeST where gravity moves: the tensor waves.

Skordis and Zlosnik (arXiv:2007.00082): the theory is built from "a general class of theories ... where the
tensor mode speed equals the speed of light in all situations, satisfying requirement (v)" (p.2), and on
expanding the action to second order about Minkowski space "the tensor mode action is as in GR as expected"
(p.5).  Matter and light couple to the one metric g (p.3), whose tensor perturbations these are.  So a
gravitational wave and a flash of light cross the same curved background on the same null cone.

This is a requirement the theory was constructed to meet after GW170817 (p.2 cites the event as the reason),
not a prediction made before it.

The rest of the pack is declined: the source does not compute the post-Newtonian preferred-frame parameters
of its unit timelike vector, the radiation of its scalar and vector modes by binaries, or the motion of
self-gravitating bodies.
"""
from pe_theory import Abstain, observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    return {"c_over_vgw_minus_1": 0.0}


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    return {"gw_minus_light_delay_s": 0.0}


def decline(name, reason):
    @observable(name)
    def answer(inputs, ctx):
        raise Abstain("out of scope: " + reason)
    return answer


NOT_COMPUTED = "Skordis & Zlosnik (arXiv:2007.00082) do not compute it; "
decline("gravity.preferred_frame", NOT_COMPUTED + "the unit timelike vector makes gravity Lorentz-violating (p.2), and the size of alpha_1, alpha_2 depends on K_B, lambda_s and the free function")
decline("binary.orbital_decay", NOT_COMPUTED + "the scalar and vector modes (dispersion relations on p.5) could carry energy; the vector modes 'are not expected to be generated to leading order by compact objects'")
decline("binary.post_keplerian", NOT_COMPUTED + "the strong-field solution for a neutron star is not in the source")
decline("freefall.self_gravity", NOT_COMPUTED + "the scalar is screened or tracks near a body, with a strength the free function sets")
decline("gravity.constant_drift", NOT_COMPUTED + "the cosmological evolution of the scalar could move the local G; no formula is given")
decline("orbit.anomalous_acceleration", "the correction to the inverse-square law at the planets depends on the free function J at large gradients (tracking or screening, p.2); the source gives a bound to be met, not a value")
decline("gw.polarization_content", NOT_COMPUTED + "tensor modes are as in general relativity (p.5), but whether a binary also radiates the scalar mode is not worked out")
decline("bh.shadow_diameter", NOT_COMPUTED + "no strong-field solution is given")
decline("gyro.precession", NOT_COMPUTED + "frame dragging with the vector field is not worked out")
decline("cosmo.primordial_spectrum", "the source takes 'a standard initial power spectrum' with free amplitude and tilt (p.4)")
