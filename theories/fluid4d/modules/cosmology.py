"""Expansion and initial conditions.

P5: one conserved fluid near equilibrium is Lambda plus pressureless matter, so the background is
flat Lambda-CDM's.  The distance integrals, the sound horizon of the photon-baryon plasma and the
cooling of the black body are then standard and are borrowed from status-quo's module.

P7 is this model's own: the next gradient order of the medium's action, l^2 R^2, makes the early
universe inflate (Starobinsky 1980).  In slow roll on its potential V0 (1 - 1/x)^2, x = exp(sqrt(2/3) phi),

    epsilon = 4 / (3 (x - 1)^2),    eta = -4 (x - 2) / (3 (x - 1)^2),
    n_s = 1 - 6 epsilon + 2 eta,    r = 16 epsilon,
    N = (3/4) [(x - ln x) - (x_end - ln x_end)],    x_end = 1 + 2/sqrt(3)  (epsilon = 1),

so the tilt and the tensor amplitude follow from the number N of e-folds alone; to leading order
n_s = 1 - 2/N and r = 12/N^2.  (The formulas are machine-checked in derivations/lean.)

N is computed, not typed (version 0.5).  A scale k leaves the horizon when k = a H; from then to the end of
inflation (epsilon = 1) the medium expands by e^N; afterwards the breathing mode oscillates (pressureless on
average) until its energy has become heat at some density rho_reh, and from then on entropy is conserved down
to the black body of today:

    a_exit = k / H_k,            H_k^2 = 8 pi^2 epsilon_k A_s                 (reduced Planck units; A_s measured)
    a_end  = a_reh (rho_reh / rho_end)^(1/3),       rho_end = (3/2) V(x_end)
    a_reh  = (g_today / g_reh)^(1/3) T_today / T_reh,   rho_reh = (pi^2 / 30) g_reh T_reh^4
    N = ln(a_end / a_exit),       solved together with x_k = field_at(N).

The one thing the model cannot compute is rho_reh: the breathing mode decays into matter only through the
metric (P4), at a rate that depends on which fields exist, and the model does not say which.  Two bounds are
certain: reheating is not faster than instantaneous (rho_reh = rho_end), and it is over before the
neutron-to-proton ratio freezes, at a temperature of the order of their mass difference.  N is answered as the
middle of that bracket, and the half-width of the bracket is the stated uncertainty; nothing else is in it.
The count of relativistic species is the photons, electrons and neutrinos (N_eff) that the borrowed background
already uses; a hundred more species at reheating would lower N by 0.2.
"""
import math

import numpy as np
from pe_theory import borrow, observable
from scipy.optimize import brentq

borrow("status-quo", "modules/cosmology.py", exclude=["cosmo.primordial_spectrum"])


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    # P1 with P5: a homogeneous medium expands by one scale factor, and a signal on its cone (P4) is stretched
    # by the same ratio of scale factors as its wavelength: every interval at the source is seen 1 + z longer.
    return {"duration_ratio": 1.0 + np.asarray(inputs["z"], dtype=float)}


def field_at(efolds):
    """x = exp(sqrt(2/3) phi) at which the scale left the horizon, N e-folds before the end of inflation."""
    end = 1 + 2 / math.sqrt(3)
    target = 4 * efolds / 3 + end - math.log(end)
    return brentq(lambda x: x - math.log(x) - target, end, 2 * target + end)


def tilt_and_tensor_ratio(efolds):
    x = field_at(efolds)
    epsilon = 4 / (3 * (x - 1) ** 2)
    eta = -4 * (x - 2) / (3 * (x - 1) ** 2)
    return {"n_s": 1 - 6 * epsilon + 2 * eta, "r": 16 * epsilon}


def potential_shape(x):
    return (1 - 1 / x) ** 2


def efolds(ctx, k_per_mpc, instant):
    """N for the scale k, for instantaneous reheating or for the latest reheating nucleosynthesis allows."""
    constants, mega = ctx.constants, 1e6
    planck = math.sqrt(constants["hbar"] * constants["c"] ** 5 / (8 * math.pi * constants["G"]))     # reduced, joule
    k = constants["hbar"] * constants["c"] * k_per_mpc / (mega * constants["pc"]) / planck
    temperature_today = constants["k_B"] * constants["T_cmb"] / planck
    freeze_out = (constants["m_n"] - constants["m_p"]) * constants["c"] ** 2 / planck
    neutrinos = ctx.parameters["N_eff"]
    g_today = 2 + 7 / 8 * 2 * neutrinos * 4 / 11              # entropy: photons, and neutrinos colder by (4/11)^(1/3)
    g_early = 2 + 7 / 8 * (4 + 2 * neutrinos)                 # photons, electrons and positrons, neutrinos
    amplitude = ctx.parameters["scalar_amplitude_1e9"] / 1e9
    end = 1 + 2 / math.sqrt(3)

    def mismatch(n):
        x = field_at(n)
        hubble_squared = 8 * math.pi ** 2 * amplitude * 4 / (3 * (x - 1) ** 2)
        density_end = 3 / 2 * 3 * hubble_squared * potential_shape(end) / potential_shape(x)
        density_heat = density_end if instant else math.pi ** 2 / 30 * g_early * freeze_out ** 4
        temperature_heat = (30 * density_heat / (math.pi ** 2 * g_early)) ** (1 / 4)
        a_heat = (g_today / g_early) ** (1 / 3) * temperature_today / temperature_heat
        a_end = a_heat * (density_heat / density_end) ** (1 / 3)
        return n - math.log(a_end * math.sqrt(hubble_squared) / k)

    return brentq(mismatch, 20, 90)


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    latest, earliest = (efolds(ctx, inputs["pivot_k_per_mpc"], instant) for instant in (False, True))
    answer, low, high = (tilt_and_tensor_ratio(value) for value in ((latest + earliest) / 2, latest, earliest))
    sigma = {name: abs(high[name] - low[name]) / 2 for name in answer}       # the bracket of reheating, nothing else
    return {name: answer[name] for name in ctx.outputs}, {"sigma": {name: sigma[name] for name in ctx.outputs}}
