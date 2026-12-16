# classical-wave-light

Maxwell's light without quanta, about 1900. It is here as the **known-wrong theory** of two evals of the quantum pack: the experiments of Millikan (1916) and Compton (1923) were read against it.

## Postulates

- **W1.** Light is an electromagnetic wave. Its energy is spread continuously over the wave front, with a density set by the field amplitude, at any frequency.
- **W2.** An electron is a point charge *e* of mass *m* that obeys Newton's law under the Lorentz force.

## What follows

| observable | answer | how |
|---|---|---|
| `photon.scattered_wavelength_shift` | 0 at every angle | the electron is driven at the frequency of the wave and radiates at that frequency (Thomson) |
| `photoelectric.stopping_potential_difference` | (e I / ε₀ c m)(1/ω₂² − 1/ω₁²), negative, −3.7e-18 V between Millikan's extreme lines at 1 W/m² | the largest kinetic energy of a free electron oscillating in the wave is e²E₀²/(2mω²) |

The second row is our working-out, not a printed formula (`stated: false`): classical physics never had one agreed formula for the photoelectric energy. What every classical version shares is that the energy follows the irradiance and has no term linear in the frequency, and that is what the measurement contradicts.

## Known failures

- **quantum/compton-shift.** The measured shift is 0.022 A at 90 degrees for X-rays and grows with angle for gamma rays; the theory says none. Compton (1923, p. 484) states this himself.
- **quantum/photoelectric-h.** Millikan found the stopping potential to rise by 4.12e-15 V per hertz whatever the intensity; the theory gives a fall, eighteen orders of magnitude smaller at 1 W/m² and proportional to the irradiance (the measured 1.69 V between the extreme lines would need 5e17 W/m², and would have the wrong sign).
- **quantum/hom-quantum-dot.** Successive pulses of a single-photon source meet on a beam splitter; 3.6 per cent of the chance coincidences between the two outputs remain at zero delay. A wave divides at every beam splitter: at least one half must remain (and the peaks one period away cannot be lowered to the measured 0.77). The light itself is already not a wave: behind a single beam splitter its zero-delay coincidences are 2.3 per cent of chance, and a wave gives at least 100. The row answers at its bound and fails by 389 of the errors.
- **quantum/photon-antibunching.** The same light behind one beam splitter, asked directly: both detectors click on the light of one pulse 2.1 per cent as often as on the light of two different pulses. For a wave the ratio is the mean square of the intensity over the square of its mean, at least 1. Closeness 1 per cent; shown, not counted (the status quo declines: for it the number is a property of the source).

## What it does not address

Atoms, spectra, interference of matter, entanglement: not implemented, out of scope. It does describe interference, diffraction and polarisation of light correctly; no eval in this pack asks for those yet.

## Stances and what it invokes

Signals travel at *c*; the evolution is deterministic; it needs a medium for the waves (listed under `invokes`), whose motion does not enter the two answers above.
