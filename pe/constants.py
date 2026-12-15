"""Measured constants the harness hands to theories.

A theory reads them through ctx.const[...].  The SDK records each read, and
the harness also observes the dependence itself by perturbing each constant
(pe/probes.py), so "which measured inputs does this theory consume" does not
rest on the theory's word alone.  Values: CODATA 2018 (exact SI-defining constants are exact).
Nothing derived is offered (no Rydberg constant, no Bohr radius, no solar mass):
deriving those is the theory's job, and astronomical inputs belong to the eval
that asks the question.
"""
from __future__ import annotations

from . import units

# name: (SI value, dims, standard uncertainty (0 = exact by definition), description)
CODATA = {
    "c":       (299792458.0,          "L T^-1",             0.0,      "speed of light in vacuum"),
    "h":       (6.62607015e-34,       "M L^2 T^-1",         0.0,      "Planck constant"),
    "hbar":    (1.0545718176461565e-34, "M L^2 T^-1",       0.0,      "reduced Planck constant"),
    "e":       (1.602176634e-19,      "I T",                0.0,      "elementary charge"),
    "k_B":     (1.380649e-23,         "M L^2 T^-2 K^-1",    0.0,      "Boltzmann constant"),
    "G":       (6.67430e-11,          "M^-1 L^3 T^-2",      1.5e-15,  "Newtonian constant of gravitation"),
    "eps0":    (8.8541878128e-12,     "M^-1 L^-3 T^4 I^2",  1.3e-21,  "vacuum electric permittivity"),
    "mu0":     (1.25663706212e-6,     "M L T^-2 I^-2",      1.9e-16,  "vacuum magnetic permeability"),
    "alpha":   (7.2973525693e-3,      "",                   1.1e-12,  "fine-structure constant"),
    "m_e":     (9.1093837015e-31,     "M",                  2.8e-40,  "electron mass"),
    "m_mu":    (1.883531627e-28,      "M",                  4.2e-36,  "muon mass"),
    "m_p":     (1.67262192369e-27,    "M",                  5.1e-37,  "proton mass"),
    "m_n":     (1.67492749804e-27,    "M",                  9.5e-37,  "neutron mass"),
    "m_u":     (1.66053906660e-27,    "M",                  5.0e-37,  "atomic mass constant"),
}


def in_system(system=None) -> dict:
    system = system or units.SI
    return {name: value * units.factor(dims, system) for name, (value, dims, _, _) in CODATA.items()}


def dims_of(name) -> dict:
    return units.parse_dims(CODATA[name][1])
