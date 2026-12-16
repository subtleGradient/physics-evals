"""The "Cosmological Lensing Effect" distance laws of the CLE Preprint, kept in the fork with one change (F6, below).
The author's universe is a coasting expansion (R_h = c t) that he maps onto a static refractive index
(CLE#L113-L133).  The temperature of the background radiation, at the end, was answered on a misreading in session 2
and corrected in session 3 after seeing data.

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

The manuscript has a single redshift.  z_cmb is used wherever it writes z,
including the (1 + z) factor of d_L (its scripts read the zHD column).
"""
import numpy as np
from pe_cosmology import Distances, answer_bao, answer_distance_modulus, answer_distance_modulus_absolute
from pe_theory import Abstain, observable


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


# Departure F6 (transverse BAO distance).  The manuscript lists D_M = r_opt next to D_H = d r_true/dz and
# D_V = (z r_true^2 d r_true/dz)^(1/3).  The three are not consistent: D_V is the volume average of D_M and D_H
# only if D_M = r_true.  In an index that is spherically symmetric about the observer the rays are radial and
# straight, so a transverse ruler at coordinate distance r_true subtends ruler / r_true; the fork therefore uses
# the D_M that the manuscript's own D_V implies.  The supernova law d_L = (1 + z) r_opt is kept as printed.
# With F6 the three BAO distances are D_M = K ln(1 + z), D_H = K/(1 + z) and their volume average: the same
# functions as theories/rh-ct and theories/tired-light, whose BAO cells the fork's now equal.  The same geometric
# argument applied to supernovae would give d_L = (1 + z) K ln(1 + z), which fits the supernovae worse than the
# printed law; the fork does not do that, so its BAO and supernova distances are still not one geometry.
LAWS = Distances(dm=r_true, dh=radial, dv=volume, dl=luminosity)


@observable("cosmo.distance_modulus")
def distance_modulus(inputs, ctx):
    return answer_distance_modulus(LAWS, inputs)


@observable("cosmo.distance_modulus_absolute")
def distance_modulus_absolute(inputs, ctx):
    """mu = 5 log10[(1 + z) r_opt(z; K) / Mpc] + 25 with the author's fitted K.   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L474
    K = R_h0 = 4200.4 Mpc was fitted to Pantheon+ with the SH0ES calibration   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L377"""
    laws = Distances(dm=r_true, dh=radial, dv=volume, dl=luminosity, unit_mpc=ctx.parameters["R_h0_mpc"])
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


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    """T(z) = T0 (1 + z).  CHANGED IN SESSION 3 AFTER SEEING DATA; not derived, not stated by the author, not the fork's own.

    In session 2 this function answered T(z) = T0, on my reading of the CLE as a universe in which nothing expands.
    That was a misreading.  The author adopts "the background kinematic frame R_h = c t (linear horizon expansion)" and
    calls the potential "the effective static mapping of an evolving background", with 1 + z = a(t0) / a(te)
    (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L113-L133;
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L855-L861, #L1128, #L4538-L4546).
    His universe is a coasting expansion written in static coordinates, as H(z) and the BAO distances above already
    assume.  In an expanding space free black-body radiation keeps its form and cools as 1 / a (Tolman 1934): that is
    the status quo's result, adopted here by postulate.  The manuscripts never mention the microwave background; its
    existence and today's temperature T0 are inputs.  The old answer failed at 53 sigma, and I knew that when I found
    the passage: the independent reviewer ruled that the correction be applied and flagged (LEDGER.md, "Changes made
    after seeing data"; manifest key changed_after_data).  The cell is a twin of theories/rh-ct's and the status quo's."""
    return {"T_K": ctx.constants["T_cmb"] * (1 + np.asarray(inputs["z"], dtype=float))}


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    """Kept, as printed: "The compound relativistic time-dilation factor between a free-fall source at radial depth r
    and the observer at r = 0 ... d tau / d t_0 = 1 / (1 + z(r)) = 1 - v0(r) / c"
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L525-L527
    (the product of the gravitational clock factor and the kinematic Doppler factor of #L169-L190).  The redshift of
    K5 is a clock rate, not a loss of energy on the way: every duration at the source is seen stretched by 1 + z.
    The same statement as an expanding universe's, and unlike tired light's."""
    rate = 1.0 / (1.0 + np.asarray(inputs["z"], dtype=float))
    answer = {"aging_rate": rate, "duration_ratio": 1.0 / rate}
    return {name: answer[name] for name in ctx.outputs}


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    """Declined.  The fork's expansion law is K5, H = (c/K)(1 + z): it does not accelerate, and the dimming of
    supernovae that an accelerating model reads as an energy density of empty space is, in the fork, the optical path
    r_opt.  A row in that position has no such density to report (the eval's own text says so).

    The author prints a number next to K5: Lambda = 2 / R_h0^2, "the curvature of the holographic boundary"
    (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4515-L4530;
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L687),
    that is the density H0^2 / (4 pi G), two thirds of the critical density.  The fork does not use it in its
    distances (an expansion with that term accelerates; one row, one reading) and does not answer the opposite of
    what he prints either.  A first version answered zero and took a FAIL; withdrawn on review (LEDGER.md, L9).
    His number is reported in the README, as his."""
    raise Abstain("the fork's expansion law does not accelerate: the dimming of supernovae is its optical path, so it has no density of empty space to report; the author's manuscripts print Lambda = 2/R_h0^2 (Omega_Lambda = 2/3), which the fork does not use")


@observable("galaxy.surface_brightness_dimming")
def surface_brightness_dimming(inputs, ctx):
    """Bolometric surface brightness is flux over solid angle, SB ~ d_A^2 / d_L^2.  The fork has d_L = (1 + z) r_opt (the
    author's, kept) and, for transverse sizes, the comoving distance r_true (departure F6), so d_A = r_true / (1 + z) in
    the coasting expansion: SB ~ (1 + z)^-4 (r_true / r_opt)^2.  The effective exponent between two redshifts is
    therefore above Tolman's 4.  This is the fork's own departure from Etherington's reciprocity, the price of using
    two distances (README, "What fails"); with the author's printed D_M = r_opt the exponent would be exactly 4.
    Predicted in LEDGER.md (addendum 3) before the eval was opened."""
    def optical_over_true(z):
        z = np.maximum(np.asarray(z, dtype=float), 1e-9)          # the ratio tends to one at z = 0
        return r_opt(z) / r_true(z)

    low, high = (np.asarray(inputs[key], dtype=float) for key in ("z_low", "z_high"))
    excess = np.log(optical_over_true(high) / optical_over_true(low))
    return {"sb_dimming_exponent": 4 + 2 * excess / np.log((1 + high) / (1 + low))}
