# mit-bag-model

Glueballs as gluon modes in a bag, the first quantitative prediction of their masses (Jaffe and
Johnson 1976).

**Postulates.** Gluons are free massless fields inside a static spherical cavity of radius R with
the bag boundary conditions; the cavity costs an energy (4π/3)BR³ and gains −Z₀/R; R adjusts to
minimize the energy. B^(1/4) = 145 MeV and Z₀ = 1.84 are the values fitted to the light hadrons by
DeGrand et al. (1975). **Both constants and the assignment of J^PC to mode pairs are typed from
memory**; the papers are not on this machine. The roots of the boundary conditions (2.744 for the
lowest TE mode, 4.493 for the lowest TM mode) are computed.

**What follows.** E = (4/3)(4πB)^(1/4)(Σx − Z₀)^(3/4): 961 MeV for (TE)² (0⁺⁺ and 2⁺⁺, degenerate),
1289 MeV for (TE)(TM) (0⁻⁺ and 2⁻⁺), 1463 MeV for (TE)³ (1⁺⁻). These reproduce the published
960 and 1290 MeV, which is the only check available here on the remembered constants.

**Where it fails.** `particle/glueball-candidates` (shown, not counted): the scalar and tensor
candidates lie 660 and 1330 MeV higher. Lattice QCD (the status quo's lookup) also lies higher.

**What is left out.** The colour-magnetic interaction between the gluons, which splits the 0⁺⁺ from
the 2⁺⁺; the model's quark sector (its fit to the light hadrons is not reproduced, so no other eval
is answered); centre-of-mass corrections.
