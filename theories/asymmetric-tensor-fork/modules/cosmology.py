"""Cosmology of the fork: the author's Hubble radius, with flat Lambda-CDM distances borrowed.

What the original does (theories/asymmetric-tensor/modules/cosmology.py): the CLE Preprint's two
distances, r_true = K ln(1 + z) (the "true" coordinate of the exponential potential and the
redshift inversion) and r_opt = K [z/2 + ln(2z + 1)/4] (the optical path through the index
n = (1 - v0^2/c^2)^-1), assigned observable by observable: d_L = (1 + z) r_opt, D_M = r_opt,
D_H = K/(1 + z), D_V from r_true, H(z) = (c/K)(1 + z).

Why no reading of those two distances repairs the baryon-acoustic cells: with the ruler
profiled, what BAO tests is the ratio D_M / D_H.  Against the measured ratios (flat Lambda-CDM
reproduces them to a per cent), r_opt / [K/(1 + z)] is 7 to 17 per cent too large from z = 0.3
to 2.3 (the original: 25 sigma); r_true / [K/(1 + z)], the R_h = ct reading, is within 5 per
cent below z = 1 but 12 per cent low at the Lyman-alpha point (theories/rh-ct: 14 sigma);
r_opt for both directions (D_H = d r_opt / dz) is 40 per cent off at z = 2.3.  The drifts,
normalised at z = 0.5, are in derivations/bao_readings.out.  Nothing in the manuscripts offers a third distance, and
a shape parameter added to the exponential potential would be a new cosmology, not a reading.

What the fork does instead, and declares as borrowed: the distances, the expansion rate and
the luminosity distance are those of flat Lambda-CDM (theories/status-quo/modules/cosmology.py,
reused through pe_theory.borrow, with its Omega_m), with ONE number of the author's kept:
the Hubble radius.  H0 = c / R_h0 with the author's fitted K = R_h0 = 4200.4 Mpc, which is
also what sets the yield acceleration a0 = c^2 / (2 pi R_h0) of the galactic sector.  So the
Hubble scale of his cosmology survives and ties galaxies to the horizon as in the text; the
shape of the expansion history is the standard one.  The early-universe questions (the sound
horizon, the CMB acoustic scale, the primordial spectrum) are not answered: the model has no
account of a hot early universe and the fork does not borrow one.
"""
from pe_theory import borrow, observable
from pe_cosmology import register

standard = borrow("status-quo", "modules/cosmology.py", only=[])        # helper functions only; no observable registered


class _WithAuthorsHubbleRadius:
    """The context, with H0 = c / R_h0 (the author's K) in place of a declared H0."""

    def __init__(self, ctx):
        self.constants = ctx.constants
        self.parameters = dict(ctx.parameters)
        self.parameters["H0_km_s_mpc"] = ctx.constants["c"] / 1000.0 / ctx.parameters["R_h0_mpc"]
        self.outputs, self.calibration, self.observable = ctx.outputs, ctx.calibration, ctx.observable


def background(ctx):
    """Flat Lambda-CDM of the status quo (matter, radiation, Lambda) at the author's H0 = c / R_h0."""
    return standard.background(_WithAuthorsHubbleRadius(ctx))


register(background)
