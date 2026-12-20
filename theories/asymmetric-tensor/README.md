# asymmetric-tensor

A minimal extraction of Binyamin's Asymmetric Metric-Tensor model, made for this repository by Claude and not by the model's author, pinned to
commit [`1e07bee`](https://github.com/lilalittle/asymmetric-tensor/tree/1e07bee2e765b237301ef8e69491dc4f3957f010),
with what the author settled, corrected or withdrew in his replies of 2026-12-16 folded in (version 0.2; see
[the update below](#the-authors-replies-of-2026-12-16-folded-in-in-02) and [docs/UPDATE-2026-12-20.md](docs/UPDATE-2026-12-20.md)).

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
  `implied` on the board (the classical tests of the static metric other than Mercury).
  The Higgs mass and Mercury's perihelion were in this list until the author printed both
  himself on 2026-12-16 (#132, #127).

## The author's replies of 2026-12-16, folded in in 0.2

The upstream code has no commit after `1e07bee`. On 2026-12-16 the author answered Tom's issues #105, #107, #18,
#26, #33 and #127-#133 and sent a fix ledger, `tom-fixes.tex`; both are snapshotted in [upstream/](upstream/). A
statement made there changes what this row answers only where it states something the manuscripts did not, or
withdraws something they did. Each change cites the comment (and the ledger line) it comes from. Promised edits to
the manuscripts that have not landed are not implemented; the three open pull requests #134-#136 are by Tom's agent,
not by the author, and change no answer here.

| observable | 0.1 (manuscripts at `1e07bee`) | 0.2 | source |
|---|---|---|---|
| orbit.perihelion_advance | geodesic of the areal line element, `stated: false` (implied) | the same number, now the author's: he names the areal line element and Levi-Civita geodesics as canonical for orbits and prints 42.98″/century | [#127](https://github.com/lilalittle/asymmetric-tensor/issues/127#issuecomment-7762833305); ledger L125-L130 |
| light.deflection, clock.gravitational_redshift, light.shapiro_delay, bh.shadow_diameter, gyro.precession | as before | unchanged numbers; citations added: the metric is settled (#127), clocks tick at α_s and the α_s² clock of Cavitation Mechanics is withdrawn (#131 item 1). Shadow, ray delay and gyroscope stay `stated: false` | #127, [#131](https://github.com/lilalittle/asymmetric-tensor/issues/131#issuecomment-7763223490) |
| gw.polarization_content | scalar only (FAIL) | tensor modes present: "Conceded directly", radiation is the transverse-traceless shear h_ij^TT | [#132 item 2](https://github.com/lilalittle/asymmetric-tensor/issues/132#issuecomment-7763280464); ledger L259 |
| binary.orbital_decay | abstains | abstains as `todo`: the spin-2 wave equation is, in the author's words, open (#129) | #132 |
| qcd.alpha_s_running | α_s = m_e c²/E (FAIL ×2) | out of scope by the author's ruling: α_s is the metric admittance, not the QCD coupling | [#128](https://github.com/lilalittle/asymmetric-tensor/issues/128#issuecomment-7762945709); ledger L213 |
| particle.mass (Higgs) | v/2 = 123.1 GeV, `stated: false` | the same number, now printed by the author as "an un-renormalized tree-level geometric ansatz" (still FAIL) | #132 item 6 |
| lepton.anomalous_magnetic_moment | α/2π | unchanged; the author now calls it the one-loop approximation | #131 item 7 |
| cosmology (distance modulus, BAO, H(z)) | the CLE laws | unchanged formulas; the author declares the supernova law "a phenomenological Fermat optical-path ansatz" and H0 = c/K "a SH0ES calibration", and concedes the BAO comparison must be redone | [#130](https://github.com/lilalittle/asymmetric-tensor/issues/130#issuecomment-7763177414); ledger L171-L177 |
| galaxies | as before | unchanged; two flags from the ledger are open questions, not changes (the 1/(2π) of a0 and the (1+z) scaling of a0(z), AMT-07 and AMT-08) | ledger L265, L267 |
| nuclear | abstains | abstains; the author's geometry rule is a variational minimization run by his modules, not ported | [#105](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7763405670) |

The author also asked (#133) that the extraction be pinned, once his edits land, to the Preprint with the Lean library,
Trefoil Nucleons V3.4 with Modules 00-06, and the Zenodo pre-registration 10.5281/zenodo.25133776, and that the Cheat
Sheet and Cavitation Mechanics be read as legacy where they conflict with those. Where this row still cites the Cheat
Sheet (atomic levels, a_e, the Higgs mass) it does not conflict with them. Before/after scores: [docs/UPDATE-2026-12-20.md](docs/UPDATE-2026-12-20.md).

The isotropic matrix is now scoped by the author to homogeneous bulk strain, not to the field of a body (#127); the
variant row [`asymmetric-tensor-isotropic`](../asymmetric-tensor-isotropic/) keeps the reading of the pinned text
for the record.
