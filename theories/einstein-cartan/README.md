# einstein-cartan

The Einstein–Cartan–Kibble–Sciama theory, from the two papers in
`~/Uploads/05_arxiv-continuum-analogue-torsion/einstein-cartan-torsion/`: Poplawski, arXiv:1007.0587 (source) and
Mao, Tegmark, Guth and Cabi, arXiv:gr-qc/0608121 (test). Written by Claude (context th-outsider), 2026-12-15.

## What the theory says

- **Postulate.** The connection need not be symmetric; its antisymmetric part, the torsion tensor, is a
  dynamical variable next to the metric. The Lagrangian is the curvature scalar of that connection
  (1007.0587, p.1–2).
- **Consequence 1.** Varying with respect to torsion gives an *algebraic* equation: torsion = κ × spin
  tensor of matter (Eq. 3). Torsion does not propagate and is zero outside spinning matter. Put back in the
  Einstein equations it adds a term quadratic in the spin, of order κ² (Eq. 5): "If the spin vanishes, (5)
  reduces to the standard Einstein equations. ... the correction to the curvature from the spin in (5) is
  significant only at densities of matter much larger than the density of nuclear matter" (p.2).
- **Consequence 2 (Poplawski's cosmology).** For a fluid of randomly oriented spins the equations are
  Einstein's with density ε − κs²/4 and pressure p − κs²/4 (p.3). Printed numbers: torsion density parameter
  today Ω_S = −8.6 × 10⁻⁷⁰ (Eq. 23, p.4); minimum scale factor a_m = 9 × 10⁻⁶ m (p.5); at √2 a_m the density
  parameter is 1 + 8.9 × 10⁻⁶⁴ (Eq. 26), reached after 5.3 × 10⁻⁴⁶ s (Eq. 27). The claim: flatness and the
  horizon problem are solved without an inflaton.

## What is computed here

| observable | answer | whose |
|---|---|---|
| perihelion, deflection, Shapiro delay, redshift, geodetic precession, frame dragging, shadow | Schwarzschild geodesics, Lense–Thirring | general relativity's, **borrowed** from `status-quo` (as `general-relativity` borrows them) and marked `same_physics_as: general-relativity` |
| speed and polarization of gravitational waves | light speed, tensor | the same: the vacuum equations are Einstein's |
| spectral index and tensor ratio | **abstains** | the source computes no perturbations |
| binary pulsars | not answered | the interior of a neutron star is dense spinning matter; the source gives no calculation |
| everything else | out of scope | |

One treatment for rows whose source says "in vacuum this is general relativity" (reviewer's ruling,
2026-12-15): the cells are borrowed and declared, never retyped. `moffat-nonsymmetric-gravity` does the same.

**Nothing in this repository tests the torsion of this theory.** Its own numbers (Ω_S, a_m) are about
10⁻⁴⁶ s after a bounce and are not measured by anything. Mao et al. say the same from the other side: the
"well-entrenched folklore" is that torsion theories "predict observationally negligible torsion in the
solar system, since torsion (if it exists) couples only to the intrinsic spin of elementary particles, not to
rotational angular momentum" (abstract); Gravity Probe B constrains the *non-standard* theories they
construct, in which a rotating planet makes torsion, and classic solar-system tests rule out the
Hayashi–Shirafuji maximal-torsion Lagrangian. Einstein–Cartan theory proper predicts the general-relativistic
precessions, which is what `gravity/gyroscope-precession` scores.

What is not answered and would be worth an eval: the absence of a spectrum is the honest gap between this
"alternative to inflation" and inflation (`cosmology/planck2018-primordial`).

## What this means for the continuum rows of this repository

- **What may be built on.** A medium with a microstructure that carries orientation (a Cosserat continuum,
  a crystal with dislocations) has torsion in its geometric description, and Einstein–Cartan theory is the
  unique minimal way to give that torsion dynamics: it is fixed by the spin density, it vanishes in vacuum,
  and all vacuum tests stay those of general relativity. A continuum row may adopt this and keep every pass
  of the gravity pack, at the price that the passes are then general relativity's. The bounce (a minimum
  radius instead of a singularity) is a published consequence that such a row could cite for a
  `singularities: resolved` stance, with Poplawski's numbers.
- **What may not.** (a) Torsion cannot be the carrier of a long-range force or of light in this theory: it
  does not propagate. A model that needs a propagating antisymmetric field must add a kinetic term for it,
  and is then in the territory of `moffat-nonsymmetric-gravity` and of the Damour–Deser–McCarthy no-go (see
  that row's README). (b) If a model lets *macroscopic rotation* source torsion, it is one of the
  non-standard theories of gr-qc/0608121: its gyroscope precession differs from general relativity's
  through the parameters t₁, t₂, w₁…w₅, and `gravity/gyroscope-precession` (Gravity Probe B) together with
  the deflection and Shapiro evals constrain them (their Fig. 2, p.16; the Hayashi–Shirafuji case is ruled
  out). (c) The identification "antisymmetric part of the metric = torsion" is not available: torsion is
  the antisymmetric part of the *connection*. A row with a non-symmetric metric (`asymmetric-tensor`) is not
  an Einstein–Cartan theory and cannot borrow its consistency.
- **For `fluid4d`** (a fluid has no reference configuration and no lattice directions): a fluid without
  microstructure has no dislocations and so no torsion; Kleinert and Zaanen's "world nematic crystal"
  (gr-qc/0307033, in the elastic-spacetime folder) is the published argument for why a medium that has
  melted its dislocations shows curvature and no torsion. This supports P2 of `fluid4d` rather than
  constraining it.

## Who is favoured by this row existing

General relativity: the row passes exactly where it does and nowhere else. The row is owed the statement
that this agreement is a derived property of the theory, not an adjustment.
