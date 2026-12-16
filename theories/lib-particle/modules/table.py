"""Adapter: particle masses looked up in the Scikit-HEP package 'particle' (the Particle Data Group's table as a Python object).

A lookup and nothing else.  The package ships the PDG's machine-readable mass and width table; the edition is
whatever the installed version carries (2026 for particle 1.1.0, one edition later than the evals' targets).
The adapter translates the eval's label into the PDG name the package uses and returns the mass.
"""
from particle import Particle
from pe_theory import Abstain, observable

# the eval's label -> the name under which the package files the particle
NAMES = {"H": "H0", "W": "W+", "Z": "Z0", "t": "t", "tau": "tau-", "mu": "mu-", "e": "e-"}


def _mass_mev(label):
    try:
        found = Particle.from_name(NAMES.get(label, label))
    except Exception:
        raise Abstain(f"no particle named {label!r} in the table") from None
    if found.mass is None:
        raise Abstain(f"the table gives no mass for {label!r}")
    return float(found.mass)


@observable("particle.mass")
def particle_mass(inputs, ctx):
    return {"mass_gev": _mass_mev(str(inputs["particle"])) / 1000.0}


@observable("hadron.multiplet_mass")
def multiplet_mass(inputs, ctx):
    return {"mass_mev": _mass_mev(str(inputs["particle"]))}


@observable("hadron.exotic_mass")
def exotic_mass(inputs, ctx):
    raise Abstain("the question describes the state by its quark content and does not name it; a table is looked up by name")
