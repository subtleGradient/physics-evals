"""Asymmetric Metric-Tensor (Binyamin): cosmology, as the "Cosmological Lensing Effect" manuscript states it.

The manuscript (CLE Preprint.tex) does not use an expanding FLRW metric.  It posits a static
"vacuum potential" with velocity profile v0(r) = c (1 - exp(-r/K)), reads redshift as
1 + z = exp(r_true/K), and gives closed forms for the observables.  Everything below is a
formula the manuscript states; nothing is derived from a metric here, and the harness adapters
(which assume FLRW) are not used: every capability is answered directly.

  [1] "true" radial coordinate           r_true(z) = K ln(1+z)
      https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L265
  [2] optical path ("apparent distance") r_opt(z) = K [ z/2 + (1/4) ln(2z+1) ]
      https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L268
  [3] luminosity distance                d_L(z; K) = (1+z) r_opt(z; K)
      https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L474
  [4] BAO, along the line of sight       D_H,true(z) = d r_true/dz = K/(1+z)
      https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L265
  [5] BAO, across the line of sight      D_M(z) = r_opt(z)   ("Transverse Width", and F_AP = D_M/D_H at #L271)
      https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L266-L268
  [6] BAO, volume average                D_V,true = (z r_true^2 dr_true/dz)^(1/3)
      https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L270
  [7] expansion rate                     H_BAO(z) = c/D_H,true(z) = H0 (1+z),  H0 = c/K
      https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L246
      https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L697
  [8] age at redshift z                  tau(z) = (K/c)/(1+z)
      https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L532

Parameters.  K is the manuscript's single free parameter (it quotes K = 4200.4 Mpc from
Pantheon+ with the SH0ES calibration, #L377).  In [3] K is an overall factor of d_L, so the
shape of the Hubble diagram has no free parameter at all.  The manuscript does not predict the
BAO ruler r_d; it adopts "the Planck acoustic ratio K/r_d = 30.24" (#L274).  That ratio is
declared here as the free parameter cle_K_over_rd, starting at 30.24.

Judgment calls, reported rather than resolved:
  * Redshifts.  The manuscript and its scripts use one redshift per supernova (Pantheon+ zHD) in
    both factors of [3]; so does this file (z_cmb everywhere, z_hel ignored).
  * D_V.  [6] is what the manuscript states for volume-averaged BAO; it is not the combination
    (z D_M^2 D_H)^(1/3) of its own [5] and [4] (that would use r_opt in place of r_true).  [6] is used.
  * H(z) for cosmic chronometers.  The manuscript never mentions chronometers.  The capability
    asks for -(1+z)^-1 dz/dt with t the age of galaxies at z; the manuscript's age-redshift
    relation [8] gives exactly its H_BAO(z) = H0 (1+z) of [7], which is returned.  (Its other
    "Hubble" function, H_slope = H0/(1+z), is defined as the velocity-distance slope dv0/dr,
    not as a rate of change of redshift with age.)

Not implemented because the sources state nothing usable: cosmology.expansion_rate and
cosmology.curvature (no FLRW background), cosmology.sound_horizon (r_d is borrowed from Planck),
cosmology.cmb_acoustic_scale (the manuscript proposes a qualitative "Schlieren" reading of the CMB and
leaves its amplitude to future work).
"""
import numpy as np


def _r_opt_over_K(z):
    return 0.5 * z + 0.25 * np.log(2.0 * z + 1.0)            # [2]


def register(T):

    @T.capability("cosmology.distance_modulus")
    def distance_modulus(ctx, z_cmb, z_hel):
        z = np.asarray(z_cmb, dtype=float)
        # [3] with H0 = c/K from [7]: d_L H0 / c = (1+z) r_opt(z)/K
        return {"mu": 5.0 * np.log10((1.0 + z) * _r_opt_over_K(z))}

    @T.capability("cosmology.bao")
    def bao(ctx, z):
        z = np.asarray(z, dtype=float)
        k_over_rd = ctx.params["cle_K_over_rd"]
        r_true = np.log1p(z)                                  # [1], in units of K
        d_h = 1.0 / (1.0 + z)                                 # [4], in units of K
        return {"DM_over_rd": k_over_rd * _r_opt_over_K(z),   # [5]
                "DH_over_rd": k_over_rd * d_h,
                "DV_over_rd": k_over_rd * np.cbrt(z * r_true ** 2 * d_h)}   # [6]

    @T.capability("cosmology.hubble_constant")
    def hubble_constant(ctx):
        return {"H0": ctx.const["c"] / ctx.params["cle_K"]}   # [7]

    @T.capability("cosmology.hubble_rate")
    def hubble_rate(ctx, z):
        z = np.asarray(z, dtype=float)
        return {"H": ctx.const["c"] / ctx.params["cle_K"] * (1.0 + z)}      # [7], [8]
