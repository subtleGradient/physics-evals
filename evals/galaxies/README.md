# Galaxies pack: dynamics and lensing of galaxies

Six evals that ask how matter moves and how light bends in and around galaxies,
from 0.2 kpc to 300 kpc and from 10⁻⁸ to 10⁻¹⁴ m/s².

| eval | observable | cases · points | data | counts |
|---|---|---|---|---|
| [sparc-rotation-curves](sparc-rotation-curves/) | `galaxy.rotation_curve` | 149 galaxies · 2,700 | SPARC rotation curves and mass models (Lelli+ 2016) | yes |
| [sparc-outer-from-inner](sparc-outer-from-inner/) | `galaxy.rotation_curve` with calibration data | 113 galaxies · 1,247 scored, 1,295 offered | same | no |
| [sparc-btfr](sparc-btfr/) | `galaxy.tully_fisher` | 123 galaxies · 123 | Lelli+ 2019 | no |
| [sparc-rar-binned](sparc-rar-binned/) | `galaxy.radial_acceleration` | 1 · 14 | Lelli+ 2017, data behind Fig. 2 | no |
| [kids-lensing-rar](kids-lensing-rar/) | `lensing.galaxy_acceleration` | 1 · 29 (full covariance) | KiDS-1000, Brouwer+ 2021 | yes |
| [slacs-light-vs-matter](slacs-light-vs-matter/) | `lensing.mass_ratio` | 1 · 5 bins of 71 lenses | SLACS, Treu+ 2009 / Bolton+ 2008 | yes |
| [bullet-cluster-2006](bullet-cluster-2006/) | `cluster.lensing_peak_offset` | 2 clusters · 4 | the Bullet Cluster: lensing-mass and gas peaks, Bradač+ 2006 (masses also Clowe+ 2006) | yes |
| [kmos3d-peak-speed](kmos3d-peak-speed/) | `galaxy.tully_fisher` at 2.2 scale lengths | 116 galaxies · 116 | KMOS3D discs at z = 0.6–2.6, Übler+ 2017 with sizes from Wisnioski+ 2019 | yes |
| [wide-binaries-chae2023](wide-binaries-chae2023/) | `binary.internal_acceleration_ratio` | 1 · 2 | wide binary stars in Gaia DR3, Chae 2023 (arXiv:2305.04613), Table 2 | no (disputed) |
| [wide-binaries-banik2024](wide-binaries-banik2024/) | `binary.internal_acceleration_ratio` | 1 · 1 | the same kind of sample analysed by Banik et al. 2024 (arXiv:2311.03436), Table 3 and Eq. 39 | no (disputed) |

"counts: no" means the eval is shown but not summed into a theory's totals,
because its numbers are a re-use of the rotation-curve points. The two wide-binary evals (session 3,
pk-decisive) are not counted for another reason: the two analyses of the same kind of Gaia sample reach opposite
conclusions, and the board shows both without choosing ([docs/session3/pk-decisive.md](../../docs/session3/pk-decisive.md)).

Observable signatures: [OBSERVABLES.md](OBSERVABLES.md). Shared code:
[_shared.py](_shared.py) (SPARC parsing, selection, error model),
[_kids.py](_kids.py) (lensing files). Checks: `python3 -m unittest discover -s
evals/galaxies/tests` (23 tests: parsing, counts against the papers, the recount
of the published binned relation, the covariance, the degrees-of-freedom probe,
the theories' lens projection against a brute-force integral).
Preregistered predictions of the asymmetric-tensor model and their outcomes:
[prereg/](prereg/README.md). Error-model diagnostics: [diagnostics/](diagnostics/).

## Theories run against the pack

| theory | what it is here | numbers |
|---|---|---|
| `newton` | visible matter only; light as Newtonian corpuscles (half the relativistic deflection) | none |
| `status-quo` | Newtonian limit of general relativity plus an NFW halo. Without data on a galaxy: halo mass from abundance matching and one concentration (Genzel+ 2020, Eq. A13 and App. A.1). With calibration data: halo mass, concentration and a mass-to-light scale fitted per galaxy, those relations as priors | 10 fitted numbers of the halo relations + H0, Ωm; 2 postulated prior widths; up to 3 per galaxy when fitting (1.3 measured) |
| `mond` | g = ν(g_N/a0) g_N with ν(y) = 1/(1 − e^(−√y)); light assumed to follow the same potential | a0 = 1.1 × 10⁻¹⁰ m/s² fitted on the dev split; 1 per galaxy when fitting (0.6–0.7 measured) |
| `asymmetric-tensor` | the manuscripts' Sect. 11.6: Newtonian inside r_t = √(G M/a0), flat at (a0 G M)^¼ outside, a0 = c²/(2π R_h0); lensing by the stated refractive indices | none beyond R_h0 (fitted by the author to supernovae) |
| `_spline` (fixture) | interpolates calibration data, abstains elsewhere | one per calibration point (measured: 7.62 of 7.6) |
| `_halofit` (fixture) | an NFW halo and mass-to-light scale per galaxy, fitted beforehand to the scored rotation curves | 447 stored numbers |
| `fluid4d` | the lead's continuum model (not written by this pack) | see its README |

## Scores

Snapshot of 2026-12-15 (strict verdicts, probes on). Regenerate with
`./pe run -e 'galaxies/*'` and `python3 evals/galaxies/diagnostics/score_table.py`.
"Median rule" and "pooled rule" apply the same thresholds (2 and 4) to the
median galaxy and to the pooled χ²/dof; the two rotation-curve evals use the
median rule, for the reasons and with the cautions given in
[sparc-rotation-curves/README.md](sparc-rotation-curves/README.md).

### galaxies/sparc-rotation-curves

| theory | verdict | closeness | pooled χ²/dof | median galaxy χ²/n | pooled rule | median rule | holdout χ²/dof | fitted dof per galaxy (measured) | flags |
|---|---|---|---|---|---|---|---|---|---|
| newton | **FAIL** | 52.8% | 20.8 | 9.97 | FAIL | FAIL | 14.1 |  |  |
| asymmetric-tensor | **FAIL** | 85.8% | 18.7 | 7.52 | FAIL | FAIL | 21.5 |  |  |
| status-quo | **TENSION (marginal)** | 86.7% | 7.76 | 2.11 | FAIL | TENSION | 5.28 |  | approximate |
| mond | **PASS (marginal)** | 93.7% | 4.44 | 1.87 | FAIL | PASS | 3.83 |  | in-sample |
| _spline | abstain | | | | | | | | |
| _halofit | **PASS** | 99.6% | 3.01 | 0.735 | TENSION | PASS | 2.22 |  |  |
| _noise | **FAIL** | -0.1% | 1.46e+04 | 2.19e+03 | FAIL | FAIL | 6.74e+03 |  | nondeterministic, rough-response |
| _oracle | **PASS** | 100.0% | 0 | 0 | PASS | PASS | 0 |  | lookup-like |
| fluid4d | **PASS (marginal)** | 93.0% | 4.47 | 1.82 | FAIL | PASS | 3.82 |  | in-sample |
| superfluid-dark-matter | **TENSION (marginal)** | 90.3% | 5.76 | 2.26 | FAIL | TENSION | 4.28 |  | borrows:status-quo |
| teves | **PASS (marginal)** | 93.7% | 4.44 | 1.87 | FAIL | PASS | 3.83 |  | in-sample, borrows:mond |
| verlinde-emergent | **FAIL (marginal)** | 85.0% | 11.3 | 4.23 | FAIL | FAIL | 12.5 |  |  |

### galaxies/sparc-outer-from-inner

| theory | verdict | closeness | pooled χ²/dof | median galaxy χ²/n | pooled rule | median rule | holdout χ²/dof | fitted dof per galaxy (measured) | flags |
|---|---|---|---|---|---|---|---|---|---|
| newton | **FAIL** | 25.9% | 232 | 106 | FAIL | FAIL | 255 | 0.00 of 7.6 points |  |
| asymmetric-tensor | **FAIL** | 65.5% | 29.9 | 5.34 | FAIL | FAIL | 17.4 | 0.00 of 7.6 points |  |
| status-quo | **PASS (marginal)** | 80.2% | 13 | 1.93 | FAIL | PASS | 4.12 | 1.75 of 7.6 points | in-sample, approximate |
| mond | **TENSION (marginal)** | 82.5% | 6.26 | 2.13 | FAIL | TENSION | 5.8 | 0.75 of 7.6 points |  |
| _spline | **PASS** | 84.2% | 6.25 | 1.55 | FAIL | PASS | 3.34 | 1.00 of 7.6 points | insensitive |
| _halofit | abstain | | | | | | | | |
| _noise | **FAIL** | -1.1% | 3.18e+04 | 4.5e+03 | FAIL | FAIL | 1.58e+04 | 3.75 of 7.6 points | nondeterministic, rough-response, fits-many-numbers |
| _oracle | **PASS** | 100.0% | 0 | 0 | PASS | PASS | 0 | 0.00 of 7.6 points | lookup-like |
| fluid4d | **PASS (marginal)** | 81.6% | 6.34 | 1.97 | FAIL | PASS | 5.22 | 0.88 of 7.6 points |  |
| superfluid-dark-matter | **TENSION** | 79.4% | 10.2 | 2.78 | FAIL | TENSION | 9.75 | 0.88 of 7.6 points | borrows:status-quo |
| teves | **TENSION (marginal)** | 82.5% | 6.26 | 2.13 | FAIL | TENSION | 5.8 | 0.75 of 7.6 points | borrows:mond |
| verlinde-emergent | **FAIL** | 76.0% | 22.1 | 5.91 | FAIL | FAIL | 28.3 | 0.75 of 7.6 points |  |

### galaxies/sparc-btfr

| theory | verdict | closeness | pooled χ²/dof | median galaxy χ²/n | holdout χ²/dof | fitted dof per galaxy (measured) | flags |
|---|---|---|---|---|---|---|---|
| newton | **FAIL** | 30.3% | 51.8 | 29.8 | 54 |  |  |
| asymmetric-tensor | **PASS (marginal)** | 90.2% | 1.93 | 0.661 | 1.77 |  |  |
| status-quo | **FAIL (marginal)** | 82.6% | 4.37 | 1.45 | 4.45 |  | approximate |
| mond | **PASS** | 94.1% | 1.13 | 0.541 | 1.01 |  |  |
| _spline | abstain | | | | | | |
| _halofit | abstain | | | | | | |
| _noise | **FAIL** | 2.6% | 477 | 178 | 649 |  | nondeterministic, rough-response |
| _oracle | **PASS** | 100.0% | 0 | 0 | 0 |  | lookup-like |
| fluid4d | **PASS** | 93.8% | 1.2 | 0.342 | 0.896 |  |  |
| superfluid-dark-matter | **TENSION** | 85.7% | 2.8 | 1.41 | 2.89 |  | borrows:status-quo |
| teves | **PASS** | 94.1% | 1.13 | 0.541 | 1.01 |  | borrows:mond |
| verlinde-emergent | **PASS** | 91.6% | 1.56 | 0.778 | 1.72 |  |  |

### galaxies/sparc-rar-binned

| theory | verdict | closeness | pooled χ²/dof | median galaxy χ²/n | holdout χ²/dof | fitted dof per galaxy (measured) | flags |
|---|---|---|---|---|---|---|---|
| newton | **FAIL** | 48.3% | 242 |  |  |  |  |
| asymmetric-tensor | **FAIL** | 84.1% | 10.5 |  |  |  |  |
| status-quo | abstain | | | | | | |
| mond | **PASS** | 99.9% | 0.694 |  |  |  |  |
| _spline | abstain | | | | | | |
| _halofit | abstain | | | | | | |
| _noise | **FAIL** | -6.6% | 7.6e+03 |  |  |  | nondeterministic |
| _oracle | **PASS** | 100.0% | 0 |  |  |  | lookup-like |
| fluid4d | **PASS (marginal)** | 98.0% | 1.85 |  |  |  |  |
| superfluid-dark-matter | **PASS** | 91.5% | 1.1 |  |  |  |  |
| teves | **PASS** | 99.9% | 0.694 |  |  |  | borrows:mond |
| verlinde-emergent | **PASS** | 93.3% | 1.32 |  |  |  |  |

### galaxies/kids-lensing-rar

| theory | verdict | closeness | pooled χ²/dof | median galaxy χ²/n | holdout χ²/dof | fitted dof per galaxy (measured) | flags |
|---|---|---|---|---|---|---|---|
| newton | **FAIL** | -7.4% | 25 |  |  |  |  |
| asymmetric-tensor | **TENSION (marginal)** | 78.9% | 2.07 |  |  |  |  |
| status-quo | **FAIL** | 89.8% | 4.57 |  |  |  | approximate |
| mond | **PASS** | 93.8% | 1.47 |  |  |  |  |
| _spline | abstain | | | | | | |
| _halofit | abstain | | | | | | |
| _noise | **FAIL** | -6.6% | 711 |  |  |  | nondeterministic, rough-response |
| _oracle | **PASS** | 100.0% | 0 |  |  |  | lookup-like |
| fluid4d | **PASS (marginal)** | 90.3% | 1.54 |  |  |  |  |
| superfluid-dark-matter | **FAIL** | 69.4% | 13.2 |  |  |  | borrows:status-quo |
| teves | **PASS** | 93.8% | 1.47 |  |  |  | borrows:mond |
| verlinde-emergent | **PASS (marginal)** | 94.8% | 1.68 |  |  |  |  |

### galaxies/slacs-light-vs-matter

| theory | verdict | closeness | pooled χ²/dof | median galaxy χ²/n | holdout χ²/dof | fitted dof per galaxy (measured) | flags |
|---|---|---|---|---|---|---|---|
| newton | **TENSION** | 27.4% | 4.74 |  |  |  |  |
| asymmetric-tensor | **PASS** | 100.0% | 0.399 |  |  |  |  |
| status-quo | **PASS** | 100.0% | 0.399 |  |  |  |  |
| mond | **PASS** | 100.0% | 0.399 |  |  |  |  |
| _spline | abstain | | | | | | |
| _halofit | abstain | | | | | | |
| _noise | **FAIL** | -15.1% | 1.02e+03 |  |  |  | nondeterministic |
| _oracle | **PASS** | 100.0% | 0 |  |  |  |  |
| fluid4d | **PASS** | 100.0% | 0.399 |  |  |  |  |
| teves | **PASS** | 100.0% | 0.399 |  |  |  | borrows:mond |
| verlinde-emergent | **PASS** | 100.0% | 0.399 |  |  |  |  |

## What the pack shows

- **Visible matter with Newtonian gravity fails everything** that involves the
  mass discrepancy, by 25σ to 500σ, and is in 3.7σ tension on the light-bending
  ratio, where the test is limited to 14% by our systematic.
- **One function of the Newtonian acceleration with one fitted number (mond)**
  is within the ceiling of the rotation-curve data (median galaxy 1.9; the
  ceiling with three fitted numbers per galaxy is 0.7–1.0), passes the binned
  relation and the Tully-Fisher relation (χ²/dof 1.13), and passes lensing two
  decades further out (2.0σ). Its pooled χ² on rotation curves is 4.4, near the
  ceiling of 3 that a per-galaxy fit reaches. (An earlier version of this theory
  answered the Tully-Fisher eval with the asymptotic speed (a0 G M)^¼, which is 8%
  low at all masses and gave 1.94; it now evaluates its function at the radius
  where the flat speed is measured.)
- **The standard model without per-galaxy numbers** (abundance-matched NFW
  halos) is close behind on rotation curves (median 2.1, pooled 7.8), fails the
  Tully-Fisher relation (χ²/dof 4.4: its flat speeds are 19% too high on
  average and 45% too high above 10¹¹ M☉, where the abundance-matching relation
  assigns very massive halos) and fails the lensing eval (7.9σ)
  by overshooting the inner profile of the heaviest lenses. **With three numbers
  per galaxy fitted to the inner half** it predicts the outer half at median
  1.9, pooled 13; the harness measures 1.3 effective fitted numbers per galaxy.
  The simplest extrapolation, "the curve stays at its last measured value"
  (`_spline`), does better on both statistics (1.55, 6.3), which says how little
  the outer-from-inner question discriminates by itself.
- **The asymmetric-tensor law** has the right Tully-Fisher scaling (χ²/dof 1.93,
  a marginal pass; the same formula as deep MOND) but its abrupt switch from Newtonian to flat
  fails the rotation curves (median 7.5) and the binned relation (10σ); its
  lensing prediction is 3.4σ low because of the sin(inclination) factor. One prediction drawn from its manuscripts fails decisively (the
  high-redshift Tully–Fisher shift: opposite sign, 0.6 to 0.8 dex off); one zero-point is 0.15 dex
  from the data; one is undecided. They were extracted and registered by an auditor, not by the
  model's author ([prereg/](prereg/README.md)).

## Conventions and choices made in this pack (all stated where they are used)

| choice | where | alternative that was rejected or is open |
|---|---|---|
| input-side errors (distance, mass-to-light, gas) are moved to the data with the Newtonian response ½ × share | SPARC evals | per-theory response measured by the harness (proposed; not implemented) |
| five per-galaxy error modes, disk and bulge mass-to-light independent, 0.1 dex each, gas 10% | SPARC evals | one common stellar scale; the 0.11 dex of the literature (not on this machine) |
| per-point errors treated as independent | SPARC evals | they are not (neighbour test); no correlation model is supported by the data |
| verdict on the median galaxy instead of pooled χ² | two rotation-curve evals | pooled (nothing can pass, fitted halos included) |
| scored points of the outer half carry the covariance conditioned on the inner half | outer-from-inner | marginal covariance (would excuse a fit that extrapolates 10% high) |
| mass errors moved to the velocity axis with the data's own slope 0.27 | btfr | a theory's own slope |
| error of a bin mean = sd/√(galaxies), not sd/√(points); common stellar-scale mode 0.088 dex | rar-binned | the published point counts |
| output defined as 4 G ΔΣ, no deprojection; 0.2 dex stellar-mass systematic read as 1σ; cuts at 30 kpc and 0.3 Mpc on radius | kids-lensing | the paper's g_obs with its 0.1 dex conversion error; all 60 points |
| bins of lens redshift; systematic of the mean ratio = size of the aperture correction (0.14 in ln) | slacs | bins of σ* (spurious trend); the literature's Jeans-model systematic (not on this machine) |

## What is not here, and why

- **High-redshift Tully-Fisher as an eval.** The KMOS3D table on this machine
  has no velocity errors and no radii; KROSS has no gas masses. The one sharp
  claim these data can decide (evolution of the zero-point) is decided in
  [prereg/](prereg/README.md) from the published fits.
- **Lelli et al. 2017 and Li et al. 2018**, whose treatment of distance,
  inclination and mass-to-light errors the SPARC evals were meant to follow,
  are not on this machine (the PDFs filed under those arXiv numbers are the
  SPARC data paper and the KMOS3D Tully-Fisher paper). The error model rests on
  the SPARC data paper instead.
- **The lensing signal beyond 0.3 Mpc** is now on the board, uncounted, from two later
  reductions of the same KiDS-1000 lenses (Mistele et al. 2023, 2024: `lensing-btfr`,
  `lensing-circular-velocity`, `lensing-rar-deprojected`). They are not summed because
  `kids-lensing-rar` already counts that survey. They are the only test of the MOND-like laws on
  data those laws were not shaped on: the shape holds to 1 Mpc, the zero point is low by 9 to 15%
  in speed, and the verdict depends on how the stellar-mass systematic is treated (see the
  sensitivity table in `lensing-btfr/README.md`). A flatness test point by point needs the full
  Table 1 of Mistele et al. (2024) with its covariance, and a ΛCDM mock of the stacked signal so
  that the status quo can answer; neither is on this machine.
- **Disks at redshift 4 to 5** (Rizzo et al. 2020, Lelli et al. 2021) were read and not used:
  one tabulated flat velocity, and baryonic masses that are outputs of a fit to the same curve.

## A caveat on the holdout of the SPARC evals

The interpolating function ν(y) = 1/(1 − e^(−√y)) used by `mond` and `fluid4d` was fitted by
McGaugh, Lelli & Schombert (2016) to all of these galaxies, the held-out ones included. The
holdout split is therefore clean for the value of a₀ fitted here and for the halo relations,
but not for the shape of that function. Both theories carry a ten-bit charge for it.

## What separates the status quo from the one-function laws here (independent review, F13)

- **Rotation curves.** Give the status quo's halo recipe what `mond` has, one number fitted on the
  dev split (the normalisation of the halo mass), and its median galaxy χ²/n goes from 2.11
  (TENSION) to 1.91 (PASS; holdout 2.07), the same as `mond` (1.87) and `fluid4d` (1.82). The
  difference on the board between the status quo and the one-function laws on this eval is the
  price of one fitted number that one side was allowed and the other was not.
- **The fitted shift is −0.5 dex, and it makes the weak-lensing eval worse** (10.7σ): the one-halo
  recipe cannot satisfy both. That is a real statement about the recipe, not about ΛCDM: the source
  paper of the lensing eval finds that a full ΛCDM mock reproduces the measurement. The status
  quo's cells on these evals are flagged `approximate`.
- The status quo's failure on the lensing eval is robust to its recipe's two numbers (5.8σ to 9.4σ
  for concentrations 7 to 10.9 and a halo mass 0.3 dex lower).

Scripts: `review/status_quo_one_number_fit.py`, `review/status_quo_halo_sensitivity.py`.
