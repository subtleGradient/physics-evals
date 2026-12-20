"""The "Cosmological Lensing Effect" distance laws, as written in the CLE Preprint.

Source (pinned): Cosmological Lensing Effect/CLE Preprint.tex
  https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex

Everything follows from the exponential potential v0(r) = c (1 - exp(-r/K)) and
the redshift inversion v0 = c z/(1 + z), which give the "true" coordinate
r_true(z) = K ln(1 + z)                                              [L242]
and, through the refractive index n = (1 - v0^2/c^2)^-1, the "optical" distance
r_opt(z) = K [z/2 + ln(2z + 1)/4]                                    [L266-L269]

The manuscript then states, observable by observable, which of the two enters:

  supernovae      d_L(z; K) = (1 + z) r_opt(z; K)                    [L474]
  BAO, transverse D_M = r_opt                                        [L266-L269]
  BAO, radial     D_H = d r_true/dz = K/(1 + z)                      [L265]
  BAO, volume     D_V = (z r_true^2 d r_true/dz)^(1/3)               [L270]
  chronometer     tau(z) = (K/c)/(1 + z)                             [L530-L533]

These assignments are the manuscript's; they are implemented as written and
are not derived here from the model's metric (the luminosity distance of that
metric is a different function).  Distances are returned in units of K: the
supernova and BAO evals profile the overall scale, so K = R_h0 matters only for
the expansion rate.

What the author said about these laws on 2026-12-16 (#130, https://github.com/lilalittle/asymmetric-tensor/issues/130#issuecomment-7763177414):
the redshift 1 + z = (1 - v0/c)^-1 = exp(r/K) of free-falling emitters is exact for his
areal metric and stays; the luminosity distance of that metric is (1 + z)^2 K ln(1 + z),
which fails Pantheon+ by Delta chi^2 ~ +3250, so "d_L^CLE(z) is currently a
phenomenological Fermat optical-path ansatz, not a geodesic consequence of the static
r^2 dOmega^2 metric"; H0 = c/K = 71.4 "is a SH0ES calibration, not an independent
prediction"; the BAO comparison of the CLE paper used Planck's K/r_d instead of its own
and "applied longitudinal refractive path lengthening r_opt to transverse D_M while
leaving longitudinal D_H un-lensed", to be redone (no replacement is printed yet).
None of this changes a formula implemented here: the laws are kept, as the author keeps
them, with their status as an ansatz (upstream/tom-fixes.tex L138, L171-L177).
The static redshift 1 + z = 1/alpha_s that the CLE paper's Sec. 1.2 also prints is
removed by the author (#131 item 3); it is not used here.

The manuscript has a single redshift.  z_cmb is used wherever it writes z,
including the (1 + z) factor of d_L (its scripts read the zHD column).
"""
import numpy as np
from pe_cosmology import Distances, answer_bao, answer_distance_modulus, answer_distance_modulus_absolute
from pe_theory import observable


def r_true(z):
    """r_true/K = ln(1 + z).   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L242"""
    return np.log1p(z)


def r_opt(z):
    """r_opt/K = z/2 + ln(2z + 1)/4.   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L266-L269"""
    return z / 2 + np.log1p(2 * z) / 4


def radial(z):
    """D_H/K = d(r_true/K)/dz = 1/(1 + z).   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L265"""
    return 1 / (1 + z)


def volume(z):
    """D_V/K = (z r_true^2 d r_true/dz)^(1/3).   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L270"""
    return np.cbrt(z * r_true(z) ** 2 * radial(z))


def luminosity(z_cmb, z_hel):
    """d_L/K = (1 + z) r_opt(z), one redshift.   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L474"""
    return (1 + z_cmb) * r_opt(z_cmb)


LAWS = Distances(dm=r_opt, dh=radial, dv=volume, dl=luminosity)


@observable("cosmo.distance_modulus")
def distance_modulus(inputs, ctx):
    return answer_distance_modulus(LAWS, inputs)


@observable("cosmo.distance_modulus_absolute")
def distance_modulus_absolute(inputs, ctx):
    """mu = 5 log10[(1 + z) r_opt(z; K) / Mpc] + 25 with the author's fitted K.   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L474
    K = R_h0 = 4200.4 Mpc was fitted to Pantheon+ with the SH0ES calibration   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L377"""
    laws = Distances(dm=r_opt, dh=radial, dv=volume, dl=luminosity, unit_mpc=ctx.parameters["R_h0_mpc"])
    return answer_distance_modulus_absolute(laws, inputs)


@observable("cosmo.bao")
def bao(inputs, ctx):
    return answer_bao(LAWS, inputs)


@observable("cosmo.hubble_rate")
def hubble_rate(inputs, ctx):
    """Differential-age expansion rate from the manuscript's chronometer.

    The proper age at redshift z is tau(z) = (K/c)/(1 + z)   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L530-L533
    Cosmic chronometers measure -(1 + z)^-1 dz/dtau, which for this tau(z) is
    (c/K)(1 + z): the same function the manuscript calls H_BAO   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L697
    K = R_h0 is the author's fitted scale radius   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L377
    """
    z = np.asarray(inputs["z"], dtype=float)
    h0 = ctx.constants["c"] / 1000 / ctx.parameters["R_h0_mpc"]          # km/s/Mpc
    return {"H_km_s_Mpc": h0 * (1 + z)}
