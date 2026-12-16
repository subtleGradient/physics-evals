# thomson-scattering

J. J. Thomson's classical cross-section for the scattering of electromagnetic waves by a free electron
(1906), as a row of its own.

**Postulates.** Maxwell's equations; a free electron obeying Newton's second law in the electric field
of the wave; the radiation of an accelerated charge. The derivation is four lines and is in
`modules/scattering.py`.

**What it says.** Every electron removes the same fraction of the beam at every wave-length:
0.665 barn. The scattered radiation has the wave-length of the incident radiation.

**Where it fails.** Above about 20 keV the measured scattering falls below this value, to a third of
it at 1 MeV and an eightieth at 100 MeV (`quantum/photon-attenuation`, a preview against the NIST
table). The shift of wave-length is the subject of `quantum/compton-shift`, which the row
`classical-wave-light` answers with zero; this row does not repeat it.

**Where it has nothing to say.** The features of a gamma-ray spectrum (`nuclear/gamma-spectrum-features`):
an edge or an escape peak needs quanta and pair creation. The row declines, with that reason.

The constants it consumes are the charge and mass of the electron, the electric constant and the
speed of light. No fitted number.
