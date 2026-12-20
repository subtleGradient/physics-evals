"""The Rydberg frequency of hydrogen from the electron's charge, charge-to-mass ratio and Planck's constant.

For an electron of reduced mass mu bound to a proton by the Coulomb force e^2 / r^2 (Gaussian units),
the Schroedinger equation has the levels E_n = -mu e^4 / (2 hbar^2 n^2).  A line is emitted at the
frequency (E_n2 - E_n1) / h = N (1/n1^2 - 1/n2^2) with

    N = mu e^4 / (2 hbar^2 h) = 2 pi^2 mu e^4 / h^3.

With m = e / (e/m) and mu = m / (1 + m/M):  N = 2 pi^2 e^5 / (h^3 (e/m) (1 + m/M)).  The charge is given
in electrostatic units and e/m in electromagnetic units per gram; one electromagnetic unit of charge
is c (in cm/s) electrostatic units.
"""
import math

from pe_theory import observable


@observable("atom.rydberg_frequency")
def rydberg_frequency(inputs, ctx):
    c_cm_s = ctx.constants["c"] * 100.0
    charge = inputs["electron_charge_esu"]
    charge_to_mass = inputs["charge_to_mass_emu_per_g"] * c_cm_s           # esu per gram
    h = inputs["planck_constant_erg_s"]
    recoil = 1.0 + ctx.constants["m_e"] / ctx.constants["m_p"]
    return {"rydberg_frequency_hz": 2.0 * math.pi ** 2 * charge ** 5 / (h ** 3 * charge_to_mass * recoil)}
