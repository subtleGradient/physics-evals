"""Measured constants the harness hands to a theory on request.

A theory lists the constants it consumes in theory.yaml.  It receives those and
no others, so "what this theory takes as input from experiment" is measured
rather than promised.  A theory that claims to derive a constant must not
request it; evals that ask for a constant refuse theories that consume it.

Values: CODATA 2022 (exact where SI defines them; data/codata-2022/, checked by
tests/test_harness.py), PDG 2025 for the electroweak masses and widths
(data/pdg-2025/), IAU 2015 nominal solar and astronomical values.
"""

CONSTANTS = {
    # name: (value, unit, exact?, note)
    "c": (299792458.0, "m/s", True, "speed of light in vacuum (SI definition)"),
    "h": (6.62607015e-34, "J s", True, "Planck constant (SI definition)"),
    "hbar": (1.054571817646156e-34, "J s", True, "h / 2 pi"),
    "e": (1.602176634e-19, "C", True, "elementary charge (SI definition)"),
    "k_B": (1.380649e-23, "J/K", True, "Boltzmann constant (SI definition)"),
    "N_A": (6.02214076e23, "1/mol", True, "Avogadro constant (SI definition)"),
    "G": (6.67430e-11, "m^3/(kg s^2)", False, "Newtonian constant of gravitation, CODATA 2022, rel. unc. 2.2e-5"),
    "alpha": (7.2973525643e-3, "1", False, "fine-structure constant, CODATA 2022"),
    "m_e": (9.1093837139e-31, "kg", False, "electron mass, CODATA 2022"),
    "m_p": (1.67262192595e-27, "kg", False, "proton mass, CODATA 2022"),
    "m_n": (1.67492750056e-27, "kg", False, "neutron mass, CODATA 2022"),
    "m_mu": (1.883531627e-28, "kg", False, "muon mass, CODATA 2022"),
    "m_u": (1.66053906892e-27, "kg", False, "atomic mass constant, CODATA 2022"),
    "epsilon_0": (8.8541878188e-12, "F/m", False, "vacuum electric permittivity, CODATA 2022"),
    "mu_0": (1.25663706127e-6, "N/A^2", False, "vacuum magnetic permeability, CODATA 2022"),
    "R_inf": (10973731.568157, "1/m", False, "Rydberg constant, CODATA 2022"),
    "a_0": (5.29177210544e-11, "m", False, "Bohr radius, CODATA 2022"),
    "eV": (1.602176634e-19, "J", True, "electron volt"),
    "MeV_per_u": (931.49410372, "MeV", False, "atomic mass constant energy equivalent, CODATA 2022"),
    "G_F": (1.1663787e-5, "GeV^-2", False, "Fermi coupling constant G_F/(hbar c)^3, CODATA 2022"),
    "m_tau": (1.77693, "GeV", False, "tau lepton mass, PDG 2025 (+-0.00009)"),
    "m_Z": (91.1880, "GeV", False, "Z boson mass, PDG 2025 (+-0.0020)"),
    "Gamma_Z": (2.4955, "GeV", False, "Z boson width, PDG 2025 (+-0.0023)"),
    "m_W": (80.369, "GeV", False, "W boson mass, PDG 2025 (+-0.013)"),
    "m_t": (172.56, "GeV", False, "top quark mass, PDG 2025 (+-0.31)"),
    "m_H": (125.20, "GeV", False, "Higgs boson mass, PDG 2025 (+-0.11)"),
    "T_cmb": (2.7255, "K", False, "temperature of the cosmic microwave background (Fixsen 2009, as quoted by Planck 2018 VI)"),
    "GM_sun": (1.3271244e20, "m^3/s^2", True, "nominal solar mass parameter, IAU 2015 Resolution B3"),
    "GM_earth": (3.986004e14, "m^3/s^2", True, "nominal terrestrial mass parameter, IAU 2015 Resolution B3"),
    "R_sun": (6.957e8, "m", True, "nominal solar radius, IAU 2015 Resolution B3"),
    "au": (149597870700.0, "m", True, "astronomical unit (IAU 2012 definition)"),
    "pc": (3.0856775814913673e16, "m", True, "parsec (derived from au)"),
    "julian_year": (31557600.0, "s", True, "Julian year"),
    "day": (86400.0, "s", True, "day"),
    "arcsec": (4.84813681109536e-6, "rad", True, "arcsecond"),
}


def select(names):
    """The constants a theory asked for, as {name: value}.  Unknown names raise."""
    unknown = [name for name in names if name not in CONSTANTS]
    if unknown:
        raise KeyError(f"unknown constant(s) requested: {', '.join(unknown)}; "
                       f"known: {', '.join(sorted(CONSTANTS))}")
    return {name: CONSTANTS[name][0] for name in names}
