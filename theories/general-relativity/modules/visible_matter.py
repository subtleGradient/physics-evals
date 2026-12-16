"""General relativity with the matter that is seen and nothing else: no dark matter, no cosmological constant.

The answers of the gravity, dynamics and lorentz packs are those of theories/status-quo and are borrowed
(modules/borrowed.py).  The rotation of galaxies in the Newtonian limit with visible matter only is the
calculation of theories/newton and is borrowed from there.  This module holds the four answers that differ
from both lenders or that neither lender's module gives without its other physics.
"""
import math

import numpy as np
from pe_theory import observable


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """Outside an isolated mass the solution of the vacuum equations without a cosmological constant is
    Schwarzschild's, and its Newtonian limit is the inverse-square law with no remainder.  (The
    post-Newtonian terms are what the eval's ephemerides already contain.)"""
    return {"extra_acceleration_m_s2": 0.0}


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    """Light is deflected by the sum of the two metric potentials, twice the Newtonian value.  For a point
    mass the excess surface density is M / (pi R^2), so the quantity 4 G DeltaSigma that the eval reports
    is (4 / pi) g_bar: the visible matter and no halo."""
    return {"g_lens_m_s2": (4.0 / math.pi) * np.asarray(inputs["g_bar_m_s2"], dtype=float)}


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    """The two potentials of slowly moving matter are equal (gamma = 1): the mass that bends light is the
    mass that binds the stars, whatever that mass is made of."""
    return {"lensing_to_dynamical_mass_ratio": np.ones(len(inputs["sigma_star_kms"]))}


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    """In any homogeneous and isotropic metric every wavelength stretches with the scale factor; a black
    body with its photon number conserved stays a black body at T0 (1 + z).  No matter content enters."""
    return {"T_K": ctx.constants["T_cmb"] * (1 + np.asarray(inputs["z"], dtype=float))}
