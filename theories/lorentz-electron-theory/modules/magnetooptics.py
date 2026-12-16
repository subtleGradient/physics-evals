"""Light in a body made of elastically bound electrons, in a magnetic field."""
import math

from pe_theory import observable


def refractive_index(wavelength, strengths, resonances):
    """n^2 = 1 + sum B_i lambda^2 / (lambda^2 - lambda_i^2): one term for each kind of oscillator."""
    return math.sqrt(1.0 + sum(b * wavelength ** 2 / (wavelength ** 2 - r ** 2) for b, r in zip(strengths, resonances)))


def electronic_dispersion(wavelength, strengths, resonances):
    """-lambda dn/dlambda from the resonances that electrons can have.  Differentiating the formula,
    -lambda dn/dlambda = (lambda^2 / n) sum B_i lambda_i^2 / (lambda^2 - lambda_i^2)^2.
    A resonance at a longer wavelength than the light is a vibration of whole ions; its share of the
    rotation is smaller by the ratio of the electron's mass to the ion's and is dropped."""
    n = refractive_index(wavelength, strengths, resonances)
    total = sum(b * r ** 2 / (wavelength ** 2 - r ** 2) ** 2 for b, r in zip(strengths, resonances) if r < wavelength)
    return wavelength ** 2 / n * total


@observable("magnetooptic.verdet_constant")
def verdet_constant(inputs, ctx):
    """In a field B along the beam an oscillating electron feels the Lorentz force; in the frame
    turning at the Larmor frequency e B / 2 m it moves as without the field.  Circular light of the
    two senses therefore sees the dispersion curve shifted by -+ e B / 2 m in angular frequency,
    the two indices differ by (dn/d omega)(e B / m), and the plane of polarization turns by
    (omega / 2 c)(n_- - n_+) per unit length:  V = (e / 2 m c) (-lambda dn/dlambda)."""
    larmor = ctx.constants["e"] / (2.0 * ctx.constants["m_e"] * ctx.constants["c"])
    strengths = inputs["sellmeier_strengths"]
    resonances = inputs["sellmeier_resonance_wavelengths_m"]
    wavelengths = inputs["wavelength_m"]
    wavelengths = wavelengths if isinstance(wavelengths, list) else [wavelengths]
    return {"verdet_rad_per_t_m": [larmor * electronic_dispersion(w, strengths, resonances) for w in wavelengths]}
