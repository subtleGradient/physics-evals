"""Steady flow of a viscous fluid in a pipe.  Owner: pk-libs.  Additive.

The Navier-Stokes equations for an incompressible fluid of viscosity mu, in a straight pipe of radius a with
the fluid at rest on the wall, have an exact steady solution in which every particle moves parallel to the
axis (Hagen 1839, Poiseuille 1840, Stokes 1845): the axial speed obeys

    (mu / r) d/dr (r du/dr) = dp/dx      =>      u(r) = (-dp/dx) (a^2 - r^2) / (4 mu),

so the mean speed over the section is U = (-dp/dx) a^2 / (8 mu).  With the diameter D = 2a the friction factor
f = (-dp/dx) D / (rho U^2 / 2) is

    f = 64 mu / (rho U D) = 64 / Re,

with no constant of nature and no fitted number.

The same solution exists at every Reynolds number, and it is stable to infinitesimal disturbances at every
Reynolds number; real pipe flow nevertheless becomes turbulent, at a Reynolds number that depends on the
disturbances at the inlet.  The turbulent state obeys the same equations, and direct numerical simulations of
them reproduce the measured friction, but there is no closed calculation of it and none is run here.  The
status quo therefore answers when the flow is observed to be laminar and declines otherwise.
"""
import numpy as np
from pe_theory import Abstain, observable


@observable("pipe.friction_factor")
def pipe_friction_factor(inputs, ctx):
    if inputs.get("flow_regime") != "laminar":
        raise Abstain("turbulent and intermittent pipe flow obey the Navier-Stokes equations, but their friction has no closed "
                      "calculation: it would take a direct numerical simulation, which is not run here; the engineering "
                      "correlations are fits to measurements and are not the status quo's own answer")
    reynolds = np.atleast_1d(np.asarray(inputs["reynolds_number"], dtype=float))
    return {"darcy_friction_factor": 64.0 / reynolds}
