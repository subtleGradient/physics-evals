# asymmetric-tensor

A minimal extraction of Binyamin's Asymmetric Metric-Tensor model, made for this repository by Claude and not by the model's author, pinned to
commit [`1e07bee`](https://github.com/lilalittle/asymmetric-tensor/tree/1e07bee2e765b237301ef8e69491dc4f3957f010).

Rules for this theory:

- One module per domain under `modules/`. Every function cites the manuscript lines
  it implements with a permalink of the form
  `https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/<path>#L<first>-L<last>`
  (spaces in paths as `%20`).
- Implement what is written, with its stated inputs. Do not repair, extend or
  reinterpret. Where the manuscripts give no statement, abstain with the reason.
- Where the manuscripts give two inequivalent statements of one thing, this theory
  implements the one the author writes out in most of his documents (for the static
  metric: the line element printed in four of the five); a variant theory (its own
  directory, `borrows: [asymmetric-tensor]`) implements the other.
- Numbers that the manuscripts adjust to data are declared `fitted`, with the data
  named. Numbers the manuscripts assert are `postulated`.
- A constant that a manuscript claims to derive must not be requested from the
  harness by the module that derives it.

## Readings that matter (from the independent review, [../../review/](../../review/))

- **Static metric.** The manuscripts give two inequivalent forms. This theory uses the
  areal line element that the Cheat Sheet, the CLE Preprint, Cavitation Mechanics and
  Nuclear Geometry print; the Cartesian matrix of the main Preprint (Section 3.1) and of
  the Lean library is the variant [`asymmetric-tensor-isotropic`](../asymmetric-tensor-isotropic/).
  The author computes neither a perihelion nor a shadow from either form: those cells are
  consequences drawn in this repository and are flagged `implied`.
- **Galaxies.** One statement of the manuscripts ("Newtonian, then flat beyond
  r_t = √(GM/a₀)") is read in two ways by this theory's own module: with the total
  baryonic mass for `galaxy.rotation_curve`, point by point for
  `galaxy.radial_acceleration`. On SPARC rotation curves (median galaxy χ²/n; PASS ≤ 2):

  | reading | median χ²/n |
  |---|---|
  | global transition, as implemented | 7.52 |
  | local transition, flat at v² = a₀ r_t | 6.34 |
  | local transition, flat at (a₀GM)^¼ | 5.02 |
  | pointwise g = max(g_N, √(a₀ g_N)) | 2.28 |

  Every reading that keeps "Newtonian, then flat" fails; only the pointwise one, which
  is not flat, comes near. The failing verdict does not depend on the choice.
- **Answers the author never printed** carry `stated: false` in the manifest and the flag
  `implied` on the board (the Higgs mass from the printed μ_EW; the classical tests of
  the static metric).
