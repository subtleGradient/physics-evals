# fluid3d-river — second draft, kept as it failed

**R1.** As [`fluid3d-sink`](../fluid3d-sink/) S1–S2: an ideal fluid, a steady inflow *v(r)* = √(2*GM*/*r*) toward each mass.
**R2.** *All* matter is made of waves of the fluid, with one characteristic speed *c* relative to it. Bodies, rods and clocks are bound states of such waves.

What follows:

| observable | prediction | why |
|---|---|---|
| motion through the fluid | undetectable | rods and clocks are made of the same waves as light; their equilibrium shapes and rates transform with the wave equation (Lorentz 1904; Bell 1976). Shared with [`ether-lorentz`](../ether-lorentz/) |
| perihelion, light deflection, Shapiro delay, redshift, geodetic precession, shadow | the Einstein values | everything follows the acoustic metric of the inflow, which is the Schwarzschild geometry in Painlevé–Gullstrand form (Hamilton & Lisle, "the river model") |
| speed of gravitational disturbances | *c* | waves of the fluid |
| polarization of those waves | **longitudinal only** | a fluid carries no shear |
| frame dragging, orbital decay of binaries | no statement | the draft has no equation for a rotating or changing inflow |

Two defects no eval is needed to see. The inflow √(2*GM*/*r*) does not conserve a
fluid of uniform density (div **v** = −(3/2) *v*/*r* ≠ 0); a density ∝ *r*^(−3/2)
would conserve it, but then the wave speed and the conformal factor of the acoustic
metric are no longer constant, and the draft says nothing about either. And
nothing in R1–R2 says why the inflow has that profile rather than another.
(Both statements are machine-checked in [../fluid4d/derivations/lean/](../fluid4d/derivations/lean/).) The fix
([`fluid4d`](../fluid4d/)) is to stop treating the medium as a three-dimensional
fluid in a container.
