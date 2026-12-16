# quantized-inertia

McCulloch's quantised inertia (also MiHsC, "modified inertia by a Hubble-scale Casimir effect"), scored on the
formula its author printed for galaxies. Sources: the three papers by McCulloch and the critique by Renda in
`~/Uploads/01b_arxiv-outsider-toes/quantized-inertia/`. Page numbers are of those PDFs.

## What is claimed

- Inertia is the drag of Unruh radiation on an accelerated body. The cosmic horizon removes the Unruh waves
  that do not fit inside it, which lowers the inertial mass at very low acceleration (arXiv:1709.04918, p. 2):

      m_i = m (1 - 2 c^2 / (|a| Theta))                                   (Eq. 1)

  with Theta the diameter of the observable universe. Gravity is Newton's. There is no dark matter.
- For a star orbiting visible matter whose Newtonian pull is a_bar (pp. 3-4):

      a = a_bar sqrt(1 + 2 c^2 / (a_bar Theta))                           (Eq. 8)

  and at the edge of a galaxy v^4 = 2 G M c^2 / Theta (Eq. 11), at redshift z with Theta_now / (1 + z) (Eq. 9).
- "No adjustable parameter": Theta = 8.8e26 m, "93 billion light years" (p. 4).

## What is computed here

`modules/inertia.py` evaluates Eq. 8 with the printed Theta, for the acceleration relation, for rotation curves
(a_bar from the visible matter at the mass-to-light ratios the eval adopts) and for the Tully-Fisher question (Eq. 8
at the outermost radius, with Theta at the redshift the eval gives). Nothing is fitted, also where an eval offers
calibration data: the author's claim is that nothing needs to be.

Two things a reader should know about Eq. 8:

- It does not follow from Eq. 1 alone. Eq. 1 with Newton's gravity gives a = a_bar + 2 c^2 / Theta. The paper
  reaches Eq. 8 by adding a residual acceleration "due to inhomogeneities" set equal to the minimum acceleration,
  and by replacing a with a_bar on one side (Eqs. 5 to 7). The row takes the printed Eq. 8.
- The acceleration scale is 2 c^2 / Theta = 2.0e-10 m/s^2 with the printed Theta. The author's earlier papers
  used the Hubble diameter, 2.6e26 to 2.7e26 m (1709.04918 p. 4; 1004.3303 p. 3), which gives 6.7e-10 to 6.9e-10.
  The change was made in the paper that compares with the SPARC relation. The manifest charges 2 bits for it.

## Results (run of 2026-12-15, no probes)

| eval | verdict | note |
|---|---|---|
| galaxies/sparc-rotation-curves | PASS, at the edge: median chi2 per point of a galaxy 1.93 (band: PASS up to 2); holdout 2.26, TENSION | nothing fitted. `mond` with its fitted a0: 1.87 and 2.20; `newton`: 10.0 |
| galaxies/sparc-rar-binned | TENSION, chi2/dof 3.6 | the relation the paper's Figure 1 compares with |
| galaxies/sparc-btfr | TENSION, chi2/dof 2.1 | |
| galaxies/sparc-outer-from-inner | FAIL, chi2/dof 14.7 | the row declines to fit a mass-to-light scale to the inner curve |
| galaxies/lensing-rar-deprojected, lensing-btfr, lensing-circular-velocity | out of scope | no law for light; recognized by their inputs, see below |
| galaxies/kids-lensing-rar, slacs-light-vs-matter | out of scope | no law for light |
| lorentz/free-fall-universality | PASS | eta = 0, as the author states |
| dynamics/solar-system-extra-acceleration | FAIL, 21000 sigma | our inference; see below |

## What is honest to claim, and what is not

- Eq. 8 with one printed number describes the SPARC rotation curves about as well as `theories/mond` does with a
  fitted acceleration scale (median chi2 per point 1.93 against 1.87; on the held-out galaxies 2.26 against 2.20).
  The pass is at the edge of the band and becomes a tension on the holdout, as MOND's does. On the binned
  acceleration relation and the Tully-Fisher relation it is in tension (4.6 and 7.0 sigma). Its low-acceleration limit is the same as MOND's with a0 replaced by 2 c^2 / Theta; the printed value is
  1.9 times the a0 that `theories/mond` fits (1.1e-10 m/s^2), and the square-root interpolation is slower than MOND's, and the
  two differences partly cancel over the range of the data.
- **Lensing is out of scope.** The theory as published has no law for light: gravity is unchanged, and a photon is
  not a slowly accelerated body. Two evals ask about light by name and are declined. Three more ask the galaxy
  observables from the bending of light (`lensing-rar-deprojected`, `lensing-btfr`, `lensing-circular-velocity`);
  the module recognizes them by their inputs (a radius beyond 120 kpc, or an acceleration below 1e-12 m/s^2,
  neither of which a rotation curve reaches) and declines them too, on the lead's ruling. In version 0.1 the row
  answered those three with the acceleration of orbiting matter, and they came out PASS (chi2/dof 0.54, 1.6 and
  1.8). That is recorded here because it is a fact about Eq. 8, and it is not counted for the theory because the
  theory does not say that light follows Eq. 8.
- **The planets.** Eq. 8, or Eq. 1, applied to a planet gives an extra sunward acceleration of about c^2 / Theta
  = 1.0e-10 m/s^2 (Eq. 1 alone: twice that). The ephemerides exclude that by four orders of magnitude. The author
  applied the same law to the Pioneer spacecraft and claimed the result as a success (1004.3303, p. 3: 6.9e-10
  m/s^2), and noted that the planets show nothing (p. 2), calling the effect "dependent on trajectory" without a
  formula that exempts bound orbits. The cell is flagged `implied` (`stated: false`): it is our application of
  the printed law, not a printed prediction.
- The derivation of Eq. 1 is disputed: Renda (arXiv:1908.01589, abstract) finds "two major flaws" in it and a
  different F(a) when the horizon-limited spectrum is summed correctly. The row does not depend on the
  derivation; it tests the law.
- Unruh radiation has not been observed (Renda, p. 1).

## Out of scope

Cosmology (the author claims the cosmic acceleration in 1004.3303, abstract, as a minimum acceleration "close to
the observed" one, without an expansion history that the cosmology evals could score), lensing, and everything
outside gravity and inertia.

## The measurement that would decide it

- The Tully-Fisher relation at redshift 1 to 2 with measured baryonic masses: Eq. 12 predicts v^4 proportional
  to (1 + z) at fixed mass. The paper cites Uebler et al. 2017 and Genzel et al. 2017 as first data (pp. 5-6); neither
  is on this machine.
- Wide binary stars (arXiv:1908.01434). On the board since session 3: see the next section.
- The planetary ephemerides, which are on the board and which the printed law fails unless bound orbits are
  exempted by a rule the papers do not give.

## Wide binaries: the row's own test (added in session 3)

The claims block of this row lists "wide binary stars orbit faster than Newton and than MOND predict" as an untested
prediction, decided by Gaia wide binaries. The board has two reductions of those binaries
(galaxies/wide-binaries-banik2024 and galaxies/wide-binaries-chae2023, both disputed and shown, not counted), and the
row had no answer on either. `modules/wide_binaries.py` now answers with the formula the paper prints (Eq. 13, p.4),
adopted as printed (`postulated`): the acceleration holding the pair exceeds Newton's by the factor
[1 + sqrt(1 + 8 a_QI/g_N)]/2, with a_QI = 2c²/Θ and g_N the Newtonian acceleration between the stars.

**Expectation, written before the first run** (2026-12-15, fixer-2; the reviewer audit-rows-b evaluated the formula
on the evals' inputs by hand and sent the numbers, which I have not reproduced yet): the formula gives a large boost
at the low accelerations the evals probe, because a_QI is of the order of 2 × 10⁻¹⁰ m/s² and the binaries sit at
10⁻⁹ to 10⁻¹² m/s². Banik et al. measure no boost, so the row should FAIL there by a wide margin (the reviewer's
figure: about +1.2 dex against −0.004 ± 0.009). Chae measures a boost of 0.05 and 0.15 dex in his two bins; the
reviewer's figures for the row are +0.10 and +0.47 dex, so FAIL there as well. If the run disagrees with these
figures the module is wrong or the reviewer's arithmetic is, and that is said below.

**Result** (2026-12-15 21:12 PST, `./pe run -t quantized-inertia -e "galaxies/wide-binaries-*" --no-probes --no-board`):
the module returns +1.156 dex on Banik 2024 and +0.101, +0.470 dex on Chae's two bins, the reviewer's figures to the
digits he gave. FAIL on both: χ²/dof 1.6 × 10⁴ (125σ) and 162 (17.8σ). The expectation held. Both evals are disputed
reductions of the same Gaia stars and are shown, not counted, so no total of the row moves; what changes is that the
claims block no longer lists wide binaries as untested. What this does and does not show: the printed formula has no
external-field term and assumes equal masses, and it is the authors' own (their Fig. 1 compares it with 83 binaries
of Gaia DR2 and finds agreement); against either later reduction it predicts far too large a boost, most of all
where the two reductions disagree least with it, at the widest separations.

## Why the lensing cells are out of scope, and what that hides

Version 0.1 of this row answered the three uncounted weak-lensing evals
(`galaxies/lensing-rar-deprojected`, `lensing-btfr`, `lensing-circular-velocity`) because they reuse
the galaxy observables, and it passed all three, better than the two rows built in this repository
(`fluid4d`, `asymmetric-tensor-fork`) do. The lead ruled those cells out of scope: the papers on this
machine print no law for how light moves, and a lensing measurement is a statement about light.
The row `mond` answers the same evals on a declared assumption (light follows the same potential
as in general relativity), which relativistic MOND theories are built to satisfy and which the
lensing papers themselves use to draw the MOND line; no such statement by the author of quantised
inertia is on this machine. If he has made one, the cells come back, and they pass.

