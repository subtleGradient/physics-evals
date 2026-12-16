# stokes-dragged-ether

An ether that matter carries along completely. It is one of the three answers Fizeau's experiment was
built to tell apart, and it is the cheapest way to explain why Michelson and Morley saw no ether wind: at
the surface of the Earth the ether would be at rest with respect to the laboratory.

## Postulates

1. Light is a wave in an ether; in free ether at rest its speed is c.
2. Inside a moving body the ether moves with the body. Light has the speed c/n relative to it.
3. Space and time are absolute (Galilean addition of velocities).

## What follows

| observable | answer | how |
|---|---|---|
| `light.drag_coefficient` | 1 | light in flowing water moves at c/n + w |
| `light.sagnac_beat_frequency` | 0 | a ring fixed to the ground does not turn with respect to the ether at the ground |

## Known failures

`electromagnetism/fizeau-drag`: the measured coefficient is 0.434 ± 0.02, not 1.
`electromagnetism/sagnac-earth-rotation`: a ring laser on the ground beats at 280.4 Hz, not 0. Stellar aberration is
the other classical objection (a carried ether must be irrotational and slip at the Earth's surface, which
Lorentz showed to be incompatible for an incompressible ether); no eval here asks it.

## What is not claimed

The row answers two observables. The null result of the Michelson-Morley experiment, which this ether was
kept alive to explain, is not answered here: the isotropy eval of the Lorentz pack asks for the response to
a handle (the ratio of the limiting speed of matter to that of light) that this theory does not contain.
