"""Sommerfeld's relativistic extension of Bohr's atom (1916), applied to the K-alpha doublet.

An electron on a Kepler ellipse around a charge Z e, with relativistic mechanics and the two
quantum conditions (radial n_r, azimuthal k, n = n_r + k, k = 1..n), has the total energy

    E(n, k) = m c^2 / sqrt(1 + (alpha Z)^2 / (n - k + sqrt(k^2 - (alpha Z)^2))^2).

For n = 2 there are two levels, the circle k = 2 and the ellipse k = 1; for n = 1 one.  Jumps
to n = 1 from the two n = 2 levels give a doublet: Sommerfeld identified it with the K-alpha
doublet (and the splitting of n = 2 with the 'regular' L doublet).

Screening.  The inner electrons hide part of the nuclear charge.  Two empirical constants are
carried as declared parameters:
  - for the energy of the line, Moseley's 1: both levels are taken at Z - 1;
  - for the splitting of the n = 2 level, Sommerfeld's 3.5: the splitting is taken at Z - 3.5.
Using the relativistic formula with Moseley's screening for the line itself is our combination;
Sommerfeld's own test was the doublet."""
import math

from pe_theory import Abstain, observable


def level_energy_ev(n, k, charge, ctx):
    """Total energy including the rest energy, in eV."""
    constants = ctx.constants
    rest = constants["m_e"] * constants["c"] ** 2 / constants["e"]
    coupling = constants["alpha"] * charge
    if coupling >= k:
        raise Abstain("the orbit k = %d does not exist for a charge this large (alpha Z >= k)" % k)
    return rest / math.sqrt(1.0 + coupling ** 2 / (n - k + math.sqrt(k * k - coupling ** 2)) ** 2)


@observable("xray.k_alpha")
def k_alpha(inputs, ctx):
    z = inputs["atomic_number"]
    line_charge = z - ctx.parameters["k_alpha_screening"]
    doublet_charge = z - ctx.parameters["l_doublet_screening"]
    if line_charge <= 0 or doublet_charge <= 0:
        raise Abstain("the screening constants exceed the nuclear charge: no inner shells to speak of")
    line = level_energy_ev(2, 2, line_charge, ctx) - level_energy_ev(1, 1, line_charge, ctx)
    doublet = level_energy_ev(2, 2, doublet_charge, ctx) - level_energy_ev(2, 1, doublet_charge, ctx)
    return {"k_alpha1_ev": line, "k_alpha_doublet_ev": doublet}
