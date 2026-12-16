"""Conformal cosmology (Mannheim 2006, Sect. 10; Mannheim 2003).

The cosmological solution has a negative effective gravitational coupling, so the matter term is negligible
and the universe is open with a positive cosmological constant; the expansion is

    H(z)^2 = H0^2 [ Omega_L + (1 - Omega_L) (1 + z)^2 ],    q0 = -Omega_L,

which gives the authors' closed form d_L = -(c/H0) (1+z)^2 / q0 [1 - (1 + q0 - q0/(1+z)^2)^(1/2)].  Omega_L = 0.37
(q0 = -0.37) is the authors' fit to the supernova Hubble diagram.  The theory has no standard early universe:
the sound horizon and the CMB acoustic scale are not computed (abstained).  The CMB temperature law T0 (1 + z)
holds in any adiabatic expansion and is borrowed.
"""
import numpy as np
from pe_cosmology import Background, register
from pe_theory import Abstain, borrow, observable

borrow("status-quo", "modules/cosmology.py", only=["cosmo.cmb_temperature"])


def model(ctx):
    omega_l = ctx.parameters["Omega_Lambda_bar"]
    return Background(lambda z: np.sqrt(omega_l + (1.0 - omega_l) * (1.0 + z) ** 2), omega_k=1.0 - omega_l,
                      h0_km_s_mpc=ctx.parameters["H0_km_s_mpc"], c_km_s=ctx.constants["c"] / 1000.0)


register(model)


@observable("cosmo.cmb_acoustic_scale")
def cmb_acoustic_scale(inputs, ctx):
    raise Abstain("no early-universe calculation: the theory's radiation era and sound horizon are not stated in the sources used")


@observable("cosmo.bao_absolute")
def bao_absolute(inputs, ctx):
    raise Abstain("no sound horizon computed (as cosmo.cmb_acoustic_scale)")


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    raise Abstain("no account of primordial perturbations in the sources used")
