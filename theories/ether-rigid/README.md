# ether-rigid

A stationary ether as it stood before 1887: light is a wave with speed *c* in one frame; matter
moving through that frame keeps its shape and its clocks keep their rate. It is here as the
**known-wrong theory** of `evals/lorentz/`: a medium whose motion can be detected.

## Postulates

1. Maxwell's equations hold in the ether frame; light has speed *c* there, at all frequencies.
2. Space and time are absolute (Galilean transformation between frames).
3. Rods are rigid and clocks are unaffected by motion through the ether.
4. Charged particles obey Newton's laws, with the forces that Maxwell's equations give in the ether frame.

## What follows, for a laboratory moving at *v = βc*

| observable | answer | how |
|---|---|---|
| `lorentz.light_speed_anisotropy` | √(1−β²) − (1−β²) ≈ β²/2 | round-trip times 2L/(c(1−β²)) along, 2L/(c√(1−β²)) across |
| `lorentz.electron_kinetic_anisotropy` | β²/(1−β²) | Heaviside's convection potential makes the Coulomb force anisotropic; kinetic energy stays isotropic |
| `lorentz.doppler_two_laser_resonance` | ν_a = ν₂/(2 − ν₁/ν_p) | classical Doppler shift, no time dilation |
| `lorentz.photon_time_of_flight` | 0 | the ether has no microscopic structure (postulate 1) |

It says nothing about gravity (`freefall.eotvos_parameter`, `gw.polarization_content`: not implemented),
and it abstains on cavities filled with matter: Fresnel's drag coefficient is a first-order statement
and the anisotropy asked for is second order.

## Known failures

All three kinematic evals, by 7 to 13 orders of magnitude in units of the measurement error. The symmetry-breaking handle
(`matter_to_light_speed_ratio`) is not used: matter has no limiting speed here. It passes the
vacuum-dispersion eval, correctly: a structureless ether does not disperse.

The partner theory [`ether-lorentz`](../ether-lorentz/README.md) keeps the ether and passes.
