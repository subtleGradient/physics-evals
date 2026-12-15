# cosmology/desi-dr2-bao-absolute

**Question.** The thirteen DESI DR2 measurements of
[cosmology/desi-dr2-bao](../desi-dr2-bao/README.md) again, with nothing profiled: how large are the
distances in units of the sound horizon at the drag epoch, when the theory has to compute that ruler itself?

**Status: shown, not counted** (`counts: false`). Twelve of its thirteen degrees of freedom are the shape
information that the scale-free eval already counts. The one it adds is the absolute scale c/(H0 r_d): the
link between the early universe, where the ruler was made, and the late universe, where it is seen.

**Why it is here.** The scale-free eval gives every theory the ruler for nothing. That is fair to theories
without an early universe, but it hides the one place where the standard model makes a parameter-free
connection: once Ω_m and H0 are fixed (by supernova and BAO shapes and the CMB acoustic angle), the same
plasma physics gives r_d, and with it the thirteen numbers with no freedom left.

**Data.** As cosmology/desi-dr2-bao. Two more inputs, from Planck 2018 (Table 2): the drag redshift
z_drag = 1059.94 and the baryon density Ω_b h² = 0.02237.

**What the theory sees.** `z_eff`, `quantity`, `z_drag`, `omega_b_h2`. It returns the distances divided by
its own sound horizon at z_drag.

**Scoring.** χ² with the published covariance in linear space; 13 degrees of freedom, nothing profiled.

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | PASS | 97.4% | 10.3 / 13 | +0.0 | 0.4 |
| milne | ABSTAIN | | | | |
| asymmetric-tensor | ABSTAIN | | | | |
| eds | FAIL | 51.2% | 6582.7 / 13 | +6572.4 | 80.6 |
| tired-light | ABSTAIN | | | | |
| newton | ABSTAIN | | | | |

(2026-12-15.) status-quo computes r_d = 147.8 Mpc and c/(H0 r_d) = 29.47; the scale that DESI prefers for its
expansion history, profiled in the scale-free eval, is 29.47 ± 0.08. The absolute χ² is the same as the
scale-free one: the ruler lands where the data want it. No number was fitted to the BAO scale; but H0 and
Ω_m were fitted to, among others, the shape of these same data and the CMB angle, so this is a consistency
test between early and late universe rather than a blind prediction. Einstein–de Sitter, with the H0 the CMB
angle demands of it, is wrong by a factor of 1.4 in the scale.

**Known weaknesses.**

- Inherits everything from cosmology/desi-dr2-bao (fiducial cosmology, template, reconstruction).
- Only theories with a photon–baryon plasma can answer; the rest abstain. That is a limitation of coverage,
  not of the theories: the scale-free eval is where they are tested.
- The inputs z_drag and Ω_b h² come from a ΛCDM fit to the CMB and are uncertain (Ω_b h² ± 0.7% is 0.07% in
  r_d, small against the 0.3% with which DESI fixes the scale).
- status-quo states an uncertainty of 0.1% on its ruler (massless neutrinos); the strict verdict does not
  need it.

**Selftest (2026-12-15).** noise: FAIL, closeness 1%, χ²/dof ≈ 5 × 10⁴. oracle: PASS at 100%, flagged
`lookup-like`. Mutation: FAIL, χ²/dof 6.8.
