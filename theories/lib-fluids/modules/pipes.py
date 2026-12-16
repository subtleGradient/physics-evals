"""Adapter: pipe friction put to the Python package 'fluids' (Chemical Engineering Design Library).

The package offers the laminar formula and thirty correlations for turbulent flow; its default for turbulent
flow is Clamond's solution of the Colebrook equation, which for a smooth pipe is the Prandtl-von Karman law
with constants fitted to pipe measurements.  The adapter calls the function that matches the observed state
of the flow that the eval gives: friction_laminar for 'laminar', the default friction_factor otherwise.
"""
import numpy as np
from fluids.friction import friction_factor, friction_laminar
from pe_theory import Abstain, observable


@observable("pipe.friction_factor")
def pipe_friction_factor(inputs, ctx):
    reynolds = np.atleast_1d(np.asarray(inputs["reynolds_number"], dtype=float))
    roughness = float(inputs.get("relative_roughness", 0.0))
    regime = inputs.get("flow_regime")
    if regime == "laminar":
        values = [friction_laminar(float(value)) for value in reynolds]
    elif regime in ("turbulent", "intermittent"):
        values = [friction_factor(Re=float(value), eD=roughness) for value in reynolds]
    else:
        raise Abstain(f"unknown state of the flow: {regime!r}")
    return {"darcy_friction_factor": values}
