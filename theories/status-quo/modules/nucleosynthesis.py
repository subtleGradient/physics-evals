"""Helium from the first minutes (eval cross/primordial-helium).  Additive module (helper pk-cross, session 3).

Three pieces of the status quo enter one integration:

  general relativity    a homogeneous universe filled with radiation expands at H^2 = 8 pi G rho / 3 (Friedmann);
  the Standard Model    photons, electron-positron pairs of any temperature (exact Fermi integrals) and the
                        given number of neutrino families make up rho; neutrons and protons are turned into
                        each other by the six charged-current reactions n + nu <-> p + e, n + e+ <-> p + nubar,
                        n <-> p + e + nubar, with the V - A rates in the limit of heavy nucleons;
  nuclear physics       the deuteron's binding energy fixes, through the law of mass action, how much deuterium
                        survives the radiation; deuterons fuse and end as helium-4.

Chain.
 1. Entropy of photons and pairs in a comoving volume is conserved, which gives T(t): dT/dt = -3 H s / (ds/dT).
    Neutrinos decouple before the pairs annihilate (taken as instantaneous) and cool as 1/a, so their
    temperature follows from the same entropy: T_nu = T (s(T) / s_hot(T))^(1/3), which tends to (4/11)^(1/3) T.
 2. The six rates are integrals of Fermi factors over the lepton energies, with one constant in front that is
    fixed by the measured lifetime of the free neutron (an input of the eval): 1/tau = A * integral of
    E p (Q - E)^2 dE from m_e to Q.  No Coulomb, radiative or recoil correction.
 3. Baryons per unit entropy is conserved, so the baryon density at temperature T follows from today's density
    and today's radiation temperature (inputs of the eval).
 4. Deuterium is held at its equilibrium with free neutrons and protons (Saha), n_D / (n_n n_p) =
    (3/4) (4 pi hbar^2 / (m_N k T))^(3/2) exp(B / kT).  Two deuterons fuse at the rate <sigma v>, and each
    fusion is taken to end in one helium-4 (D + D -> T + p or 3He + n, then T + D or 3He + D -> 4He + nucleon,
    which are faster).  The integration runs from 3 MeV, where the weak rates hold equilibrium, to 0.01 MeV.

The one thing the status quo's postulates do not give in this repository is <sigma v> for D + D: it is a
strong-interaction cross section, measured in laboratories, and no measured value is on this machine.  It is
bounded instead.  Above: the s-wave unitarity limit pi / k^2 times the Coulomb penetration factor
g / (exp(g) - 1), g = sqrt(E_G / E), E_G = 2 mu (pi alpha)^2.  The cross section is taken as a fraction of that
bound: one tenth (the parameter dd_fusion_fraction_of_unitarity), with the range from one hundredth to the bound
itself propagated to the stated uncertainty.  The helium abundance depends on the rate logarithmically, because
the deuterium abundance rises exponentially as the universe cools (about 1.3 per cent per factor of ten).
The weak-rate corrections that are left out are of relative order alpha; alpha times the answer is added in
quadrature.  Both are uncomputed consequences of the status quo's own laws, not effects outside them.
"""
import functools
import math

import numpy as np
from pe_theory import observable

NODES = 80                                   # Gauss-Legendre nodes per integral (160 changes the ninth digit)
CUT = 60.0                                   # thermal integrals are cut at this many temperatures
START_MEV, END_MEV = 3.0, 10.0 ** -2         # range of the integration in temperature
STEP = 0.004                                 # Runge-Kutta step in ln T (0.001 changes the eighth digit)
FRACTION_RANGE = (10.0 ** -2, 1.0)           # the fusion cross section as a fraction of the unitarity bound
GL_X, GL_W = np.polynomial.legendre.leggauss(NODES)


def fermi(x):
    return 1.0 / (np.exp(np.clip(x, -700.0, 700.0)) + 1.0)


def to_infinity(function):
    """integral from 0 to CUT of function(x) dx, with x = y^2 (which removes a square-root start)."""
    top = math.sqrt(CUT)
    y = 0.5 * top * (GL_X + 1.0)
    return float(np.sum(GL_W * function(y * y) * 2.0 * y) * 0.5 * top)


def unit_interval(function):
    """integral from 0 to 1 of function(u) du, with u = y^2."""
    y = 0.5 * (GL_X + 1.0)
    return float(np.sum(GL_W * function(y * y) * 2.0 * y) * 0.5)


def plasma(temperature, m_e):
    """(energy density, entropy density, d entropy / dT) of photons and electron-positron pairs; MeV units."""
    def energy(p):
        return np.sqrt(p * p + m_e * m_e)

    def density(x):
        p = temperature * x
        return p * p * energy(p) * fermi(energy(p) / temperature)

    def pressure(x):
        p = temperature * x
        return p ** 4 / (3.0 * energy(p)) * fermi(energy(p) / temperature)

    def density_slope(x):
        p = temperature * x
        occupation = fermi(energy(p) / temperature)
        return p * p * energy(p) ** 2 / temperature ** 2 * occupation * (1.0 - occupation)

    pairs = 2.0 / math.pi ** 2 * temperature                    # two spin states each of electron and positron
    rho_pairs, p_pairs, slope_pairs = (pairs * to_infinity(f) for f in (density, pressure, density_slope))
    rho_photons = math.pi ** 2 / 15.0 * temperature ** 4
    entropy = (4.0 / 3.0 * rho_photons + rho_pairs + p_pairs) / temperature
    entropy_slope = (4.0 * rho_photons / temperature + slope_pairs) / temperature
    return rho_photons + rho_pairs, entropy, entropy_slope


def weak_rates(temperature, t_nu, q, m_e):
    """(n to p, p to n) per nucleon, in units of the constant A fixed by the neutron lifetime (MeV^5)."""
    def momentum(e):
        return np.sqrt(np.maximum(e * e - m_e * m_e, 0.0))

    def decay(u, forward):                                     # n <-> p + e + nubar, electron energy m_e .. Q
        e = m_e + (q - m_e) * u
        electron, neutrino = fermi(e / temperature), fermi((q - e) / t_nu)
        occupation = (1.0 - electron) * (1.0 - neutrino) if forward else electron * neutrino
        return (q - m_e) * e * momentum(e) * (q - e) ** 2 * occupation

    n_to_p = (
        to_infinity(lambda x: t_nu * (t_nu * x) ** 2 * fermi(x) * (t_nu * x + q) * momentum(t_nu * x + q)
                    * (1.0 - fermi((t_nu * x + q) / temperature)))                                        # n + nu -> p + e
        + to_infinity(lambda x: temperature * (m_e + temperature * x) * momentum(m_e + temperature * x)
                      * fermi((m_e + temperature * x) / temperature) * (m_e + temperature * x + q) ** 2
                      * (1.0 - fermi((m_e + temperature * x + q) / t_nu)))                                # n + e+ -> p + nubar
        + unit_interval(lambda u: decay(u, True)))
    p_to_n = (
        to_infinity(lambda x: temperature * (q + temperature * x) * momentum(q + temperature * x)
                    * fermi((q + temperature * x) / temperature) * (temperature * x) ** 2
                    * (1.0 - fermi(temperature * x / t_nu)))                                              # p + e -> n + nu
        + to_infinity(lambda x: t_nu * (q + m_e + t_nu * x) ** 2 * fermi((q + m_e + t_nu * x) / t_nu)
                      * (m_e + t_nu * x) * momentum(m_e + t_nu * x)
                      * (1.0 - fermi((m_e + t_nu * x) / temperature)))                                    # p + nubar -> n + e+
        + unit_interval(lambda u: decay(u, False)))
    return n_to_p, p_to_n


def free_decay_integral(q, m_e):
    """integral of E p (Q - E)^2 dE over the electron energy of free neutron decay; 1 / tau = A times this."""
    def integrand(u):
        e = m_e + (q - m_e) * u
        return (q - m_e) * e * np.sqrt(np.maximum(e * e - m_e * m_e, 0.0)) * (q - e) ** 2
    return unit_interval(integrand)


def unitarity_fusion_rate(temperature, reduced_mass, gamow):
    """Thermal <sigma v> (MeV^-2) of two deuterons at the s-wave unitarity bound with the Coulomb factor."""
    def integrand(x):
        e = temperature * np.maximum(x, 10.0 ** -300)
        g = np.sqrt(gamow / e)
        sigma = math.pi / (2.0 * reduced_mass * e) * g / np.expm1(np.clip(g, 10.0 ** -12, 700.0))
        return temperature * sigma * e * np.exp(-x)
    return math.sqrt(8.0 / (math.pi * reduced_mass)) * temperature ** -1.5 * to_infinity(integrand)


@functools.lru_cache(maxsize=4)
def thermal_history(m_e, q, reduced_mass, gamow):
    """Everything that depends on temperature alone, on the half-step grid of the integration."""
    count = int(round(math.log(START_MEV / END_MEV) / STEP))
    hot = 11.0 * math.pi ** 2 / 45.0                           # entropy / T^3 of photons and massless pairs
    rows = []
    for index in range(2 * count + 1):
        temperature = math.exp(math.log(START_MEV) - 0.5 * STEP * index)
        rho, entropy, entropy_slope = plasma(temperature, m_e)
        t_nu = temperature * (entropy / temperature ** 3 / hot) ** (1.0 / 3.0)
        rows.append((temperature, t_nu, rho, entropy, entropy_slope) + weak_rates(temperature, t_nu, q, m_e)
                    + (unitarity_fusion_rate(temperature, reduced_mass, gamow),))
    return count, rows


def helium_fraction(baryon_density, t0_kelvin, lifetime, binding, families, constants, fusion_fraction):
    """4 n_He / n_b at the end of the integration."""
    mev = 10.0 ** 6 * constants["eV"]
    hbar = constants["hbar"] / mev                                             # MeV s
    hbar_c = hbar * constants["c"]                                             # MeV m
    m_e, m_p, m_n = (constants[name] * constants["c"] ** 2 / mev for name in ("m_e", "m_p", "m_n"))
    q, nucleon = m_n - m_p, 0.5 * (m_n + m_p)
    planck_mass = math.sqrt(constants["hbar"] * constants["c"] ** 5 / constants["G"]) / mev
    t0 = constants["k_B"] * t0_kelvin / mev
    baryons_today = baryon_density / (constants["m_p"] + constants["m_e"]) * hbar_c ** 3      # MeV^3; one hydrogen atom per baryon
    entropy_today = 4.0 * math.pi ** 2 / 45.0 * t0 ** 3
    reduced_mass = 0.5 * (m_n + m_p - binding)
    gamow = 2.0 * reduced_mass * (math.pi * constants["alpha"]) ** 2
    rate_constant = 1.0 / (lifetime * free_decay_integral(q, m_e))             # A, 1 / (s MeV^5)
    count, rows = thermal_history(m_e, q, reduced_mass, gamow)

    table = []
    for temperature, t_nu, rho, entropy, entropy_slope, n_to_p, p_to_n, fusion in rows:
        rho_total = rho + families * 7.0 * math.pi ** 2 / 120.0 * t_nu ** 4
        hubble = math.sqrt(8.0 * math.pi * rho_total / 3.0) / planck_mass / hbar              # 1/s
        cooling = -3.0 * hubble * entropy / (temperature * entropy_slope)                     # d ln T / dt
        baryons = baryons_today * entropy / entropy_today
        saha = 0.75 * baryons * (4.0 * math.pi / (nucleon * temperature)) ** 1.5 * math.exp(binding / temperature)
        table.append((cooling, rate_constant * n_to_p, rate_constant * p_to_n, saha,
                      fusion_fraction * baryons * fusion / hbar))

    def slopes(index, state):
        cooling, n_to_p, p_to_n, saha, burn = table[index]
        neutrons, protons = max(state[0], 0.0), max(state[1], 0.0)             # not in helium: free or in deuterium
        total = saha * (neutrons + protons) + 1.0
        deuterium = 2.0 * saha * neutrons * protons / (total + math.sqrt(max(total * total - 4.0 * saha * saha * neutrons * protons, 0.0)))
        weak = -n_to_p * (neutrons - deuterium) + p_to_n * (protons - deuterium)
        fused = 0.5 * deuterium * deuterium * burn                             # helium nuclei made per baryon per second
        return np.array([weak - 2.0 * fused, -weak - 2.0 * fused, fused]) / cooling

    neutron_share = 1.0 / (1.0 + math.exp(q / START_MEV))                      # weak equilibrium at the start
    state = np.array([neutron_share, 1.0 - neutron_share, 0.0])
    for step in range(count):
        i = 2 * step
        k1 = slopes(i, state)
        k2 = slopes(i + 1, state - 0.5 * STEP * k1)
        k3 = slopes(i + 1, state - 0.5 * STEP * k2)
        k4 = slopes(i + 2, state - STEP * k3)
        state = state - STEP / 6.0 * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
    return 4.0 * float(state[2])


@observable("cosmo.primordial_helium")
def primordial_helium(inputs, ctx):
    arguments = (inputs["baryon_density_kg_m3"], inputs["cmb_temperature_k"], inputs["neutron_lifetime_s"],
                 inputs["deuteron_binding_energy_mev"], inputs["neutrino_families"], ctx.constants)
    central = helium_fraction(*arguments, ctx.parameters["dd_fusion_fraction_of_unitarity"])
    low, high = (helium_fraction(*arguments, fraction) for fraction in FRACTION_RANGE)
    sigma = math.hypot(0.5 * abs(high - low), ctx.constants["alpha"] * central)
    return {"helium_nucleon_fraction": central}, {"sigma": {"helium_nucleon_fraction": sigma}}
