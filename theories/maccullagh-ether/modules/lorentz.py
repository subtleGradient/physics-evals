"""MacCullagh's rotationally elastic ether with Larmor's matter, on the null tests.

The medium (M1).  A continuum that resists the rotation of its elements and nothing else,
L = (rho/2) |du/dt|^2 - (kappa/2) |curl u|^2.  Its equations of motion are Maxwell's vacuum
equations (derivations/rotational_elasticity_is_maxwell.py checks this symbolically), with wave
speed c = sqrt(kappa/rho) at every wavelength: the energy contains no length, so there is no
dispersion.  That is the one statement made here without borrowing.

Matter (M2, Larmor 1894-1900).  Electrons are centres of intrinsic rotational strain of the same
medium, and matter is a stable configuration of them held by the medium's own stresses.  All
forces inside a rod or a clock then propagate at the medium's wave speed, which is Lorentz's
hypothesis with matter_to_light_speed_ratio = 1: a moving configuration is the resting one
contracted along the motion and slowed (the theorem of corresponding states).  From here on the
calculation is that of theories/ether-lorentz and is borrowed from it: round trips of light and
the convection potential, all in the frame of the medium.

Without M2, that is with rods and clocks that are not made of the medium, the answers are those
of theories/ether-rigid, and they fail.
"""
from pe_theory import borrow, observable

borrow("ether-lorentz", "modules/lorentz.py", exclude=["lorentz.photon_time_of_flight"])


@observable("lorentz.photon_time_of_flight")
def photon_time_of_flight(inputs, ctx):
    """omega^2 = (kappa/rho) k^2 exactly, for every k (M1): no energy dependence of the speed of light,
    neither linear nor quadratic.  A medium with elements a distance apart would differ (theories/ether-lattice)."""
    return {"lag_linear_s_per_gev": 0.0, "lag_quadratic_s_per_gev2": 0.0}
