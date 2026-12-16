# classical-fluid

Euler's ideal fluid with Helmholtz's and Kelvin's vortex theorems, kept as the classical half of the
question "is a quantum fluid just a fluid?".

## What is claimed

- A continuum with density, pressure and velocity obeys conservation of mass and Euler's equation of
  motion; there is no viscosity.
- Circulation round a loop that moves with the fluid is conserved (Kelvin), so vortex lines move with
  the fluid and keep their strength (Helmholtz).

There is no constant of nature in it. In particular there is no ħ: circulation can take any value, a
vortex has no core of definite size, and a flow at rest in its lowest state emits nothing. Nothing is
fitted and nothing is borrowed.

## What it says about the quantum-fluid measurements

- **matter/bec-vortex-dipole: declines (scored as out of scope).** Two opposite vortices in a
  non-uniform layer rest where the drift of each round the centre, which goes as Γ ln(R/a)/R² for
  circulation Γ and core radius a, cancels the speed Γ/(2πd) at which they carry each other. Γ cancels
  from the answer, so the missing quantum of circulation is not the obstacle. The core radius does not
  cancel, and Euler's equations contain no length that could fix it; for a point vortex the drift is
  unbounded. The theory has no definite answer, and it is not given one here.
- **Spontaneous radiation from a sonic horizon (no eval exists).** A stationary classical flow that
  passes the speed of sound amplifies sound waves that are sent into it but emits none by itself: the
  temperature of spontaneous emission is zero. This is stated, not scored: no paper on this machine prints
  a measured temperature with an error.

## What it does not answer

Everything else. It could answer `fluid.sound_speed` in the way `thermodynamics` does (Euler's equations
with the laws of thermodynamics give Laplace's sound), but that would be the status quo's module under
another name, so it is left out.

## Last run

2026-12-15: one question asked (matter/bec-vortex-dipole), one abstention with the reason above.
