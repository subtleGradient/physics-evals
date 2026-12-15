# ether-lorentz

Lorentz's ether of 1904: there is a preferred frame, light is a wave with speed *c* in it, and
matter is made of charges held in equilibrium by forces that propagate through the same ether.
A moving body is then a different equilibrium: shorter along the motion by √(1−β²), with all its
periods longer by 1/√(1−β²). The motion through the ether cannot be detected by these experiments.

It is here as the partner of [`ether-rigid`](../ether-rigid/README.md). The pair shows that the
Lorentz pack does not punish the idea of a medium; it punishes a medium whose rods and clocks do
not obey the same wave equation as its light.

## Postulates

1. Maxwell's equations hold in the ether frame; light has speed *c* there, at all frequencies.
2. All forces that hold matter together transform like electromagnetic forces (Lorentz's
   hypothesis). Generalized here to a characteristic speed *r c* so that the assumption can be
   varied: `matter_to_light_speed_ratio` is *r*, and Lorentz's hypothesis is *r* = 1.
3. The inertia of a particle depends on its speed through the ether as that of an electromagnetic
   field configuration does.

## What follows, for a laboratory moving at *v = βc*

With q² = (1−β²)/(1−β²/r²):

| observable | answer | at r = 1 |
|---|---|---|
| `lorentz.light_speed_anisotropy` | q − q² | 0 |
| `lorentz.electron_kinetic_anisotropy` | 1/q² − 1 | 0 |
| `lorentz.doppler_two_laser_resonance` | ν_a = ν₁ν₂/ν_p | same |
| `lorentz.photon_time_of_flight` | 0 | 0 (postulate 1) |

The first three are computed in the ether frame from contraction, clock slowing and the classical
Doppler shift; none uses the principle of relativity. It says nothing about gravity.

## What it costs

The same answers as special relativity, with one more object (the frame) that no experiment in
this pack can locate. The scoreboard cannot tell the two apart on accuracy; it records that this
theory's nulls respond to the handle, as those of special relativity do.
