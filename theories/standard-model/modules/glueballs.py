"""Glueball masses: a lookup of pure-gauge lattice QCD results.  Additive module; owner: pk-hadrons.

QCD gives no analytic mass for a bound state of gluons, and nothing in this
repository computes one.  The status quo's answer is the set of three masses
that the PDG 2026 review "Quark Model" prints as "the most recent prediction"
(Sec. 15.4.2, p. 12), carried as declared parameters.  Other quantum numbers
are not printed there with errors, so they are not answered.
"""
from pe_theory import Abstain, observable

NAMES = {(0, 1, 1): "scalar", (2, 1, 1): "tensor", (0, -1, 1): "pseudoscalar"}


@observable("hadron.glueball_mass")
def glueball_mass(inputs, ctx):
    name = NAMES.get((int(inputs["spin"]), int(inputs["parity"]), int(inputs["charge_parity"])))
    if name is None or int(inputs["isospin"]) != 0:
        raise Abstain("out of scope: the lattice masses carried here are for J^PC = 0++, 2++ and 0-+ only")
    p = ctx.parameters
    return {"mass_mev": p[f"glueball_lattice_{name}_mev"]}, {"sigma": {"mass_mev": p[f"glueball_lattice_{name}_error_mev"]}}
