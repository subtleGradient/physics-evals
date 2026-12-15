# fluid3d-sink — first draft, kept as it failed

The least unfit first shape of "gravity is a fluid": the oldest one.

**S1.** Space is filled with an ideal fluid at rest at infinity. Time is absolute.
**S2.** A mass *M* is a sink. The steady inflow is *v(r)* = √(2*GM*/*r*), the speed of free fall from rest at infinity.
**S3.** Bodies are carried by the flow: their acceleration is (*v*·∇)*v* = −*GM*/*r*², Newton's law, the same for every body.
**S4.** Light is a wave of the fluid and travels at *c* relative to it.

What follows, without further assumption:

| observable | prediction | why |
|---|---|---|
| perihelion advance | zero | S3 is exactly Newton's inverse-square law |
| light deflection, Shapiro delay, black-hole shadow | **the full Einstein values** | a wave in a flow *v* sees the acoustic metric −c²dT² + (d**x** − **v**dT)², which for S2 is the Schwarzschild geometry in Painlevé–Gullstrand form |
| gravitational redshift, gyroscope precession | zero | clocks tick absolute time; spin axes are carried rigidly |
| speed of gravitational disturbances | *c* | they are waves of the fluid |
| polarization of those waves | longitudinal only | a fluid carries no shear |
| motion through the fluid | detectable at order (*v*/*c*)² | rods are rigid and clocks absolute (shared with [`ether-rigid`](../ether-rigid/)) |
| universal free fall | exact | everything is carried alike |

It gets light right and matter wrong. The scoreboard shows where; the fix
([`fluid3d-river`](../fluid3d-river/)) is to make matter out of the same waves.
