"""Mills's orbitsphere model of hydrogen, as reported by Rathke (arXiv:quant-ph/0505150).

What the source says the theory claims (p. 2 of the PDF):

  - the electron of an atom moves at a fixed distance from the nucleus on an "orbit sphere";
  - for the known states of hydrogen the radius of that sphere equals the radius of the
    corresponding orbit of Bohr's model;
  - there are further states, "hydrinos", with radius r = q a_H for fractions q and binding energy

        W_q = W_1 / q^2 ,      W_1 = the binding energy of the ordinary ground state;

  - the ordinary ground state is metastable; the lowest state is fixed by the requirement that the
    orbital speed not exceed the speed of light.

What is computed.  For the states the evals ask about (n = 1, 2, 3, ...) the theory takes over
Bohr's radii, and with them Bohr's energies: the module borrows theories/bohr/modules/atomic.py and calls
its formulas for the levels of different shells and for the ionization of one electron (the row declares
extends: bohr, which is how the source describes the theory on the known states).  Intervals
within one shell (fine structure, Lamb shift) are declined: Bohr's answer there is zero, and the
source does not say what Mills's is.  hydrino_binding_joule
below is the distinguishing claim; no eval on the board asks for it (derivations/hydrino_table.py
prints it).

Bell tests.  The theory is presented as deterministic and Lorentz invariant (p. 3).  A theory that is
local in Bell's sense and leaves the settings free obeys the Bell inequalities, and would take local
realism's failures.  But the only source here is a critic's summary; it has no statement by Mills on
locality, on free settings or on Bell tests.  The questions are declined, with that reason (the
independent reviewer's ruling, 2026-12-15: a theory known here only through its critic is not charged
failures on a sentence of the critic's).  To be revisited if Mills's own text is supplied.
"""
from pe_theory import Abstain, borrow, observable

bohr = borrow("bohr", "modules/atomic.py", only=[])
bohr_level_energy = bohr.level_energy


def hydrino_binding_joule(ctx, nuclear_mass_u, p):
    """W_q = W_1 / q^2 for q = 1/p: the binding energy of the hydrino state of order p (p = 2, 3, ...)."""
    return bohr.rydberg_joule(ctx, nuclear_mass_u) * p ** 2


def lowest_order(ctx):
    """Largest p allowed by 'the orbital speed must not exceed c': on a Bohr orbit of radius a_H / p
    around a unit charge the speed is p alpha c, so p <= 1 / alpha."""
    return int(1.0 / ctx.constants["alpha"])


@observable("atom.level_energy")
def level_energy(inputs, ctx):
    if round(inputs["n"]) == round(inputs["ref_n"]):
        raise Abstain("out of scope: an interval within one shell; the source on this machine reports Bohr's radii only, "
                      "and Mills's treatment of fine structure and of the Lamb shift is not in it")
    return bohr_level_energy(inputs, ctx)


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    if round(inputs["electrons"]) != 1:
        raise Abstain("out of scope: Mills's formulas for atoms with two or more electrons are not in the source on this machine")
    return {"ionization_energy_ev": bohr.binding_joule(ctx, inputs, inputs["n"]) / ctx.constants["e"]}


NOT_IN_SOURCE = ("out of scope: Mills's books give closed formulas for this, but none of his texts is on this machine; "
                 "the one source here (Rathke's critique) reports the hydrogen model only")

for name in ("constants.alpha", "constants.proton_electron_mass_ratio", "particle.mass", "lepton.anomalous_magnetic_moment"):
    def decline(inputs, ctx, reason=NOT_IN_SOURCE):
        raise Abstain(reason)
    observable(name)(decline)


NO_STATEMENT_ON_BELL = ("out of scope: the only source on this machine is a critique; it reports the theory as deterministic and Lorentz "
                        "invariant but has no statement by Mills on locality in Bell's sense, on free settings or on Bell tests, so the "
                        "local-realist bound is not charged to it")

for name in ("bell.correlations", "bell.ch_ratio", "bell.correlation_scan", "ghz.fourth_correlation", "photon.delayed_choice_interferometer"):
    def decline_bell(inputs, ctx, reason=NO_STATEMENT_ON_BELL):
        raise Abstain(reason)
    observable(name)(decline_bell)
