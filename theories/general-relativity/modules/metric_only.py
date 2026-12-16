"""The two questions of the cosmology and galaxy packs that general relativity answers without being told
what the universe contains.  Everything else in those packs needs the matter content and the
cosmological constant, which are inputs to Einstein's equations (modules/out_of_scope.py declines them;
the row that supplies the inputs is lambda-cdm)."""
import numpy as np
from pe_theory import observable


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
