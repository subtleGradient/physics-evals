"""Koide's relation between the masses of the three charged leptons.

Postulate (Koide 1981-83):

    Q = (m_e + m_mu + m_tau) / (sqrt(m_e) + sqrt(m_mu) + sqrt(m_tau))^2 = 2/3 ,

for the pole masses.  Q lies between 1/3 (three equal masses) and 1 (one mass much larger than the
others); 2/3 is the midpoint.  Equivalently, the vector (sqrt(m_e), sqrt(m_mu), sqrt(m_tau)) makes
an angle of 45 degrees with (1, 1, 1).

Given two masses the relation is a quadratic equation for the square root of the third.  With
a = sqrt(m_e) + sqrt(m_mu), b = m_e + m_mu and x = sqrt(m_tau):

    3 (b + x^2) = 2 (a + x)^2      =>      x = 2 a +- sqrt(6 a^2 - 3 b) .

The larger root is the tau.  (The smaller root, about 3.3 MeV, is not a charged lepton.)
Nothing else is claimed or computed: there is no accepted derivation of the relation.
"""
import math

from pe_theory import Abstain, observable

MEV_PER_GEV = 1000.0


def third_mass(first, second):
    """The heavier solution of Q = 2/3 for the third mass, in the units of the two given."""
    a = math.sqrt(first) + math.sqrt(second)
    b = first + second
    return (2 * a + math.sqrt(6 * a * a - 3 * b)) ** 2


@observable("particle.mass")
def particle_mass(inputs, ctx):
    if inputs["particle"] != "tau":
        raise Abstain("the relation connects the three charged leptons only")
    if "electron_mass_mev" not in inputs or "muon_mass_mev" not in inputs:
        raise Abstain("needs the electron and muon masses as inputs")
    return {"mass_gev": third_mass(inputs["electron_mass_mev"], inputs["muon_mass_mev"]) / MEV_PER_GEV}
