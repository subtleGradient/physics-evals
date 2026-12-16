"""py-pde answering the sound-speed questions by integrating the equations of fluid motion.

A general-purpose PDE solver is given the conservation laws of a fluid at rest, linearized for a small
disturbance, in one dimension:

    mass       d(rho')/dt = -rho0 du/dx
    momentum   rho0 du/dt = -dp'/dx,     p' = (dp/drho)_T rho' + (dp/dT)_rho T'
    energy     rho0 cv dT'/dt = -T0 (dp/dT)_rho du/dx        (no heat conduction)

A small bump of density is released on a periodic line, the solver steps the three fields forward with
its Runge-Kutta scheme, and the speed of sound is read off as the speed at which the centre of the
right-going pressure pulse travels.  Whether the answer is Newton's isothermal speed or Laplace's
adiabatic one is decided by the energy equation inside the integration; no formula for the speed of
sound is typed here.

The adapter's part is the equation of state.  In units of the isothermal speed c_T = sqrt((dp/drho)_T)
the system has two dimensionless coefficients, b = T0 (dp/dT)_rho / (rho0 c_T^2) and
g = (dp/dT)_rho / (rho0 cv).  For the water questions they follow from the heat capacities and the
expansion coefficient given in the request through Mayer's relation cp - cv = T alpha^2 / (rho kappa_T):
b = T alpha, g = (cp - cv) / (T alpha cv), c_T^2 = (cp - cv) / (T alpha^2).  For air, which the request
only names, the adapter assumes an ideal gas of diatomic molecules with frozen vibrations: b = 1,
g = 2/5, c_T^2 = p / rho.
"""
import math
import sys
import warnings

import numpy as np
from pe_theory import observable, Abstain

sys.modules.setdefault("mpi4py", None)      # another package put mpi4py in the virtualenv without an MPI library; py-pde must not try it
try:
    from pde import PDE, CartesianGrid, ScalarField, FieldCollection
except Exception as error:  # the virtualenv is absent
    PDE = None
    _WHY = f"library not installed: py-pde ({type(error).__name__}); see docs/ENGINEERING.md"

POINTS = 256                 # grid points on a periodic line of unit length
WIDTH = 0.03                 # width of the initial density bump
TRAVEL_TIME = 0.2            # in units of (length of the line) / (isothermal speed)
_SYSTEM = {}


def _speed_over_isothermal(b, g):
    """Integrate the linearized fluid equations; return the speed of the right-going pressure pulse in units of c_T.
    The two coefficients ride along as constant fields so that one compiled system serves every question."""
    if PDE is None:
        raise Abstain(_WHY)
    if "equations" not in _SYSTEM:
        _SYSTEM["grid"] = CartesianGrid([[0.0, 1.0]], [POINTS], periodic=True)
        _SYSTEM["equations"] = PDE({"r": "-d_dx(u)", "u": "-d_dx(r) - b * d_dx(h)", "h": "-g * d_dx(u)", "b": "0", "g": "0"})
    grid = _SYSTEM["grid"]
    x = grid.axes_coords[0]
    bump = 1e-3 * np.exp(-0.5 * ((x - 0.5) / WIDTH) ** 2)
    start = FieldCollection([ScalarField(grid, bump), ScalarField(grid, 0.0), ScalarField(grid, 0.0),
                             ScalarField(grid, b), ScalarField(grid, g)])
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        end = _SYSTEM["equations"].solve(start, t_range=TRAVEL_TIME, dt=0.2 / POINTS, solver="runge-kutta",
                                         adaptive=False, backend="numpy", tracker=None)
    pressure = end[0].data + b * end[2].data
    right = x > 0.5
    centre = float(np.sum(x[right] * pressure[right]) / np.sum(pressure[right]))
    return (centre - 0.5) / TRAVEL_TIME


@observable("fluid.sound_speed")
def fluid_sound_speed(inputs, ctx):
    temperature, expansion = inputs["temperature_k"], inputs["thermal_expansion_per_k"]
    cp, cv = inputs["cp_j_kg_k"], inputs["cv_j_kg_k"]
    if expansion == 0.0 or cp <= cv:
        raise Abstain("out of scope: with no thermal expansion the heat capacities do not fix the compressibility")
    isothermal = math.sqrt((cp - cv) / (temperature * expansion ** 2))
    ratio = _speed_over_isothermal(temperature * expansion, (cp - cv) / (temperature * expansion * cv))
    return {"sound_speed_m_s": isothermal * ratio}


@observable("gas.sound_speed")
def gas_sound_speed(inputs, ctx):
    if str(inputs.get("gas", "")).lower() != "air":
        raise Abstain("out of scope: the adapter has an equation of state only for the label 'air'")
    ratio = _speed_over_isothermal(1.0, 2.0 / 5.0)
    return {"sound_speed_m_s": math.sqrt(inputs["pressure_pa"] / inputs["density_kg_m3"]) * ratio}
