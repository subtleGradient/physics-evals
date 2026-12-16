"""The "Cosmological Lensing Effect" distance laws of the CLE Preprint, kept in the fork with one change (F6, below).
The temperature of the background radiation is not stated by the model and is out of scope (at the end).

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


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    """Signals from a source at redshift z arrive (1 + z) times further apart than they were sent.

    The manuscripts do not mention light curves.  They do say what the redshift is: "the total kinematic strain
    (1 + z) of a wave escaping the continuum evaluates as the product of geometric time dilation, macroscopic
    Doppler shift, and kinematic time dilation" (Cheat Sheet L940-L966), i.e.
        1 + z = gamma_Phi x gamma_kin x (1 + v0/c) = 1/(1 - v0/c).
    Each of the three factors is a ratio of rates that holds for any train of signals and not only for the crests
    of one wave: the two gammas say that the source's clock is seen to run slow, and the Doppler factor says that
    successive signals from a receding source have further to travel.  So two events dt apart at the source are
    received (1 + z) dt apart: the observed duration of a supernova is (1 + z) times its own, and the exponent b is
    exactly 1.  The same follows without the decomposition from counting crests: the N crests sent between two
    events of the source all arrive, at the lower frequency, so they take (1 + z) times as long to arrive.
    This is every expanding model's answer and the status quo's; it does not depend on K or on the distance laws
    (and so not on the fork's F6)."""
    outputs = {}
    if "aging_rate" in ctx.outputs:
        outputs["aging_rate"] = 1.0 / (1.0 + np.asarray(inputs["z"], dtype=float))
    if "stretch_exponent" in ctx.outputs:
        outputs["stretch_exponent"] = 1.0
    return outputs


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    """The author's printed vacuum term, with the row's one horizon.

    "P_macro (4 pi R_h^2) = c^4/G ... Lambda = 8 pi G P_macro / c^4 = 2/R_h^2"
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L294-L317
    As a mass density, P_macro / c^2 = c^2 / (4 pi G R_h^2); over the Planck density c^5/(hbar G^2) that is
    l_p^2 / (4 pi R_h^2).  R_h is the row's K = R_h0 (the same number that fixes a0 and the chronometer rate),
    not the expansion rate the eval hands out and not the 1.37e26 m the author quotes next to the formula.

    What is being compared (README, "The vacuum term").  The eval's number is the constant density that a
    Lambda-CDM fit infers from an accelerating expansion.  This model has no accelerated expansion; its Lambda
    falls as 1/t^2 and does nothing in its own distance laws.  The answer is given because the author prints the
    formula and the comparison with Planck; the eval names this row under selected_for."""
    constants = ctx.constants
    planck_length_squared = constants["hbar"] * constants["G"] / constants["c"] ** 3
    hubble_radius = ctx.parameters["R_h0_mpc"] * 1e6 * constants["pc"]
    return {"vacuum_density_planck_units": planck_length_squared / (4.0 * np.pi * hubble_radius ** 2)}


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    """Not stated by the model: out of scope since 0.2.

    0.1 answered T(z) = T0 on the premise that the medium is static and homogeneous, and failed at 53 sigma.
    The premise was the fork's and the manuscripts contradict it: the background is a linear expansion,
    R_h = c t, of which the static refractive metric is an "effective static mapping" (CLE Preprint L117-L135;
    Cheat Sheet L860-L897).  The manuscripts use the microwave background as a backlight at z ~ 1100 (CLE L277,
    L734) and do not state its temperature at redshift z; the author's repository lists it as under-specified
    (empirical/cosmology/REPORT.md L264).  T0 (1 + z) would follow from photons conserved along the null rays of
    one metric, but that premise also implies d_L = (1 + z) D_M, which this fork breaks by its own F6
    (d_L = (1 + z) r_opt with D_M = r_true).  So the fork cannot claim it, and does not."""
    raise Abstain("out of scope: the manuscripts do not state T(z); the photon-conservation argument for T0 (1 + z) "
                  "is closed to the fork by its own F6, which breaks distance duality")


@observable("cosmo.surface_brightness_dimming")
def surface_brightness_dimming(inputs, ctx):
    """Surface brightness falls as (1 + z)^4 times (r_true / r_opt)^2: the fork's two distances do not cancel.

    Flux: L / (4 pi d_L^2) with the printed d_L = (1 + z) r_opt (kept).  Angle of a ruler R: R (1 + z) / D_M with
    D_M = r_true (the fork's F6).  Flux per solid angle is then proportional to (1 + z)^-4 (r_true / r_opt)^2.
    In any one metric the two distances cancel and the exponent is exactly 4; here F6 broke distance duality, and
    the exponent at redshift z is 4 + 2 ln(r_opt / r_true) / ln(1 + z), about 4.3 at z = 0.8 to 0.9.  (With the
    author's own listed D_M = r_opt it would be 4.)  What the eval asks is the exponent the published reduction
    would measure, which needs two more terms, as for every row:
      - evolution: the fork has no stellar-population calculation and takes the midpoint the eval offers;
      - frame: the reduction's linear radii are rescaled by the fork's own angular-size distance,
        r_true / (1 + z) in units of K = c / H0, over the reference distance."""
    evolution = list(np.atleast_1d(np.asarray(inputs["passive_evolution_exponent"], dtype=float)))
    answers = []
    for index, suffix in enumerate(("r", "i")):
        z = np.atleast_1d(np.asarray(inputs[f"redshift_{suffix}"], dtype=float))
        reference = np.atleast_1d(np.asarray(inputs[f"reference_distance_c_over_h0_{suffix}"], dtype=float))
        law = 4.0 + float(np.mean(2.0 * np.log(r_opt(z) / r_true(z)) / np.log1p(z)))
        frame = inputs["exponent_per_dex_of_radius"] * float(np.mean(np.log10(r_true(z) / (1.0 + z) / reference)))
        answers.append(law - evolution[index] + frame)
    return {"apparent_exponent": answers}


@observable("cosmo.surface_brightness_matched_pairs")
def surface_brightness_matched_pairs(inputs, ctx):
    raise Abstain("out of scope: needs the change of the sizes of disc galaxies at fixed ultraviolet luminosity between z = 1 to 5 and today, "
                  "which the model does not compute; and the pairs were matched with the distance c z / H0, so with the fork's distances "
                  "they are not matched samples")


@observable("cmb.monopole_spectrum")
def cmb_monopole_spectrum(inputs, ctx):
    raise Abstain("out of scope: the manuscripts use the microwave background as a backlight at z ~ 1100 (CLE L277, L734) and state neither its "
                  "origin nor its spectrum; a Planck curve needs a thermal history of the early universe, which the model does not have")


@observable("cosmo.primordial_helium")
def primordial_helium(inputs, ctx):
    raise Abstain("out of scope: no thermal history of the early universe and no reaction rates; the manuscripts do not mention the synthesis "
                  "of the light elements (with their linear expansion the standard calculation would not apply unchanged)")
