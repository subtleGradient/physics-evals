# cosmic-fabric

Tenev and Horstemeyer, "The Mechanics of Spacetime - A Solid Mechanics Perspective on the Theory
of General Relativity" (`~/Uploads/05_arxiv-continuum-analogue-torsion/elastic-spacetime/src__1603.07655.pdf`).

## Postulates (p.8)

The cosmic fabric is (1) an elastic thin hyperplate, with (2) matter-energy fields as inclusions, and
(3) a lapse rate of proper time proportional to the shear-wave speed.

## What the paper shows, and where it stops

- For small strain and nearly static fields, outside inclusions, the plate's Lagrangian has the form
  of the Einstein-Hilbert Lagrangian (abstract).  That is linearized general relativity.
- How matter moves through a stiff solid is "beyond the scope of this paper" (p.9).
- The cosmological constant is omitted (p.2).
- That the analogy holds for waves is assumed: "We leave the rigorous proof for a future article"
  (p.17).

## What it says on the three questions asked of every continuum row

- **Gravitational waves.**  This is the paper's most useful page for anyone proposing space as a
  medium.  An ordinary elastic solid carries a longitudinal wave faster than its shear wave.  No
  such wave is seen, so the authors require Poisson's ratio = 1, for which the longitudinal modulus
  is zero (Eq. 3.4, p.17).  Shear waves then have two polarizations (p.18) and speed
  sqrt(mu/rho) = c.  The density is not predicted: it is fixed by demanding that speed (Eq. 3.14).
  (A Poisson's ratio of 1 lies outside the range for which an ordinary isotropic solid is stable,
  -1 to 1/2; from memory.  The authors point to woven and wire materials that show it in one
  direction of loading, p.16.)
- **Lorentz invariance.**  Asserted, not derived: a Lorentz ether is "experimentally
  indistinguishable" from special relativity (p.2).  Nothing about matter is derived, so the lorentz
  pack is out of scope.
- **Entanglement.**  Nothing.

## Cells

None.  Until turn 5 five cells were general relativity's, borrowed from status-quo: light deflection,
Shapiro delay and gravitational redshift (first order in the potential), `dynamics/gw170817-speed` and
`lorentz/gw-polarization`.  The plate is not solved for the first three, and the last two are fixed by
choices made to agree with observation (the density that makes the shear speed c, Poisson's ratio 1),
so all five are now out of scope with those reasons; general relativity's answers are the row
`general-relativity`'s.

**The row adds no cell of its own.**  It is on the board for its claims block: an elastic model that
reproduces linearized gravity needs a fourth spatial dimension, Poisson's ratio 1, and a density
of 1.3e96 kg/m^3 whose gravity is left unexplained.

Generated files: `python3 theories/cosmic-fabric/derivations/sync.py`.
