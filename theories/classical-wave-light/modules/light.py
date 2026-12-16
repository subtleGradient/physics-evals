"""Light as a continuous wave, matter as classical point electrons.

Scattering (J. J. Thomson).  A free electron in a plane wave E cos(w t) obeys m x'' = -e E cos(w t):
it oscillates at w and nowhere else, and an oscillating charge radiates at its own frequency of
oscillation.  The scattered wave therefore has the frequency, and the wavelength, of the primary at
every angle.  (Radiation pressure would set the electron drifting and add a Doppler shift that grows
with exposure; for an electron initially at rest and a weak beam it is nil.)

Photoelectric effect.  The same electron takes up energy from the wave continuously.  Its kinetic
energy of oscillation is e^2 E^2 / (4 m w^2) on average: proportional to the intensity and
decreasing with frequency; at any laboratory intensity it is many orders of magnitude below a volt.
Whatever else sets the speed with which electrons leave a metal (a resonance of the bound electron,
the energy it already had in the atom), nothing in the theory makes the stopping potential rise in
proportion to the frequency at a rate of volts per 10^15 hertz.  The answer given for the change of
stopping potential between two lines is zero."""
from pe_theory import observable


@observable("scattering.scattered_wavelength")
def scattered_wavelength(inputs, ctx):
    return {"scattered_wavelength_angstrom": [inputs["primary_wavelength_angstrom"] for _ in inputs["scattering_angle_deg"]]}


@observable("photoelectric.stopping_potential_difference")
def stopping_potential_difference(inputs, ctx):
    return {"stopping_potential_difference_v": 0.0}
