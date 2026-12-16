"""The evals of the devices pack (evals/devices): condenser circuits and the cyclotron.

Circuit theory is the quasi-static limit of Maxwell's equations: a coil stores magnetic energy
L i^2 / 2, a condenser electric energy q^2 / 2C, and Kirchhoff's laws follow from Faraday's law and
the conservation of charge when the circuit is small against the wave length.

One circuit.  L dq/dt' + q/C = 0 along the loop with i = dq/dt gives q'' = -q / (LC): an oscillation of
angular frequency 1/sqrt(LC), period T = 2 pi sqrt(LC) (Kelvin 1853), wave length c T in free space.
Resistance is neglected (it changes the period in second order).

Two circuits coupled by a mutual inductance M.
    L1 q1'' + M q2'' + q1/C1 = 0,    L2 q2'' + M q1'' + q2/C2 = 0.
For q ~ exp(i w t), with w1^2 = 1/(L1 C1), w2^2 = 1/(L2 C2), k^2 = M^2/(L1 L2):
    (w1^2 - w^2)(w2^2 - w^2) = k^2 w^4.
Writing x = 1/w^2 (proportional to the square of the wave length), x1 = 1/w1^2, x2 = 1/w2^2:
    x^2 - (x1 + x2) x + (1 - k^2) x1 x2 = 0,
    2 x = x1 + x2 +- sqrt((x1 - x2)^2 + 4 k^2 x1 x2).
So the two wave lengths follow from the two uncoupled ones and k alone; no capacity and no speed of
light is needed.

Cyclotron.  A charge e of mass m moving at right angles to a field B feels the force e v B / c
(Gaussian units) and circles with angular frequency w = (e/m) B / c, independent of v while v << c.
An oscillator of wave length lambda = 2 pi c / w = 2 pi c^2 / ((e/m) B) stays in step with it.
"""
import math

from pe_theory import Abstain, observable

CM_PER_M = 100.0


@observable("circuit.discharge_wavelength")
def discharge_wavelength(inputs, ctx):
    """Wave lengths up to the common factor 2 pi c sqrt(C): the capacity is not given."""
    inductances = inputs["inductance_h"]
    inductances = inductances if isinstance(inductances, list) else [inductances]
    if any(value <= 0 for value in inductances):
        raise Abstain("an inductance must be positive")
    return {"wavelength_m": [math.sqrt(value) for value in inductances]}


@observable("circuit.natural_frequency")
def natural_frequency(inputs, ctx):
    inductance, capacitance = inputs["inductance_h"], inputs["capacitance_f"]
    if inductance <= 0 or capacitance <= 0:
        raise Abstain("inductance and capacity must be positive")
    return {"frequency_hz": 1.0 / (2.0 * math.pi * math.sqrt(inductance * capacitance))}


@observable("circuit.coupled_wavelengths")
def coupled_wavelengths(inputs, ctx):
    first, second = inputs["primary_wavelength_m"] ** 2, inputs["secondary_wavelength_m"] ** 2
    self_product = inputs["primary_inductance_h"] * inputs["secondary_inductance_h"]
    if self_product <= 0 or min(first, second) <= 0:
        raise Abstain("inductances and wave lengths must be positive")
    coupling_squared = inputs["mutual_inductance_h"] ** 2 / self_product
    if coupling_squared >= 1:
        raise Abstain("the mutual inductance cannot exceed the geometric mean of the self-inductances")
    root = math.sqrt((first - second) ** 2 + 4.0 * coupling_squared * first * second)
    return {"longer_wavelength_m": math.sqrt(0.5 * (first + second + root)),
            "shorter_wavelength_m": math.sqrt(0.5 * (first + second - root))}


@observable("cyclotron.resonant_wavelength")
def cyclotron_resonant_wavelength(inputs, ctx):
    field, ratio = inputs["magnetic_field_gauss"], inputs["charge_to_mass_esu_per_g"]
    if field <= 0 or ratio <= 0:
        raise Abstain("field and charge-to-mass ratio must be positive")
    light = ctx.constants["c"] * CM_PER_M                                     # cm/s
    return {"resonant_wavelength_m": 2.0 * math.pi * light ** 2 / (ratio * field) / CM_PER_M}
