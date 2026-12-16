"""The atomic pack without QED, stapled from two rows: theories/dirac for one electron, theories/quantum-mechanics
for two.  The switch below is the only code this fixture has."""
from pe_theory import borrow, observable

dirac = borrow("dirac", "modules/atomic.py", only=["atom.level_energy"])
schroedinger = borrow("quantum-mechanics", "modules/atomic.py", only=[])


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    if round(inputs["electrons"]) == 1:
        return dirac.ionization_energy(inputs, ctx)
    return schroedinger.ionization_energy(inputs, ctx)
