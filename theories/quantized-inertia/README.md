# quantized-inertia

M. E. McCulloch's quantised inertia (QI, earlier MiHsC), from the four papers in
`~/Uploads/01b_arxiv-outsider-toes/quantized-inertia/`. Written by Claude (context th-outsider), 2026-12-15.

## What the theory says

- **Postulates.** (1) Inertia is caused by Unruh radiation: an accelerated body sees a horizon behind it,
  the radiation is unbalanced and pushes back. (2) Unruh waves longer than the cosmic diameter Θ cannot
  exist (a "Hubble-scale Casimir effect"), so at low acceleration the mechanism weakens:
  m_i = m (1 − 2c²/(|a|Θ)) (1709.04918, Eq. 1). Gravity is Newton's; there is no dark matter.
- **Consequences claimed.** A minimum acceleration 2c²/Θ "close to the observed cosmic acceleration"
  (1004.3303); the acceleration relation of galaxies, a_pred = a_bar √(1 + 2c²/(a_bar Θ)) (1709.04918, Eq. 8),
  "comparable to that of MoND, yet it needs no adjustable parameter"; a growth of the anomaly with redshift
  (Θ was smaller); the orbital speeds of wide binary stars (1908.01434, Eq. 13).
- **The one number.** Θ = 8.8 × 10²⁶ m, "the co-moving cosmic diameter", so 2c²/Θ = 2.04 × 10⁻¹⁰ m/s². The
  author's earlier papers used Θ = 2.6 × 10²⁶ m (1709.04918 p.4); the value is an input taken from standard
  cosmology, with "an uncertainty in Θ of 9%" (1908.01434 p.5).

## What is computed here

| observable | answer | status |
|---|---|---|
| acceleration relation of galaxies | Eq. (8) | the author's formula and his own choice of data (binned SPARC) |
| extra acceleration of a planet toward the Sun | 2c²/Θ = 2.0 × 10⁻¹⁰ m/s², constant | implied: Eq. (4) as printed, applied to one body around a point mass |
| orbital speeds of wide binary stars | Eq. (13) of 1908.01434 with the paper's M = 10³⁰ kg per star: (v/v_Newton)² = [1 + √(1 + 4(2c²/Θ)/g_N)]/2 | the author's formula, against other data than his |
| everything else | out of scope | |

Last run (2026-12-15, no probes): `galaxies/sparc-rar-binned` TENSION, χ²/dof 3.63 (4.6σ; `mond`, whose a₀ was
fitted to SPARC, has 0.69); `galaxies/lensing-rar-deprojected` PASS, χ²/dof 0.54 (`mond` 0.57);
`dynamics/solar-system-extra-acceleration` FAIL by more than four orders of magnitude in σ (implied), as
`mond-simple-mu` fails it. The parameter-free formula is in tension with the data its author chose and
passes an independent lensing measurement. The solar-system row is the sharp one. The
author presents the constant extra acceleration as an explanation of the Pioneer anomaly; the same term acts
on every planet, and planetary ephemerides bound any such constant acceleration far below 10⁻¹⁰ m/s²
(`dynamics/solar-system-extra-acceleration`). A defender would say that |a| in Eq. (1) is the acceleration
"relative to surrounding matter" and that the residual term is present only at a galaxy's edge; the papers
here do not say what replaces Eq. (4) in the solar system, so the eval takes the equation as written and
marks the cell implied.

## The critique in the folder

Renda (arXiv:1908.01589) re-derives the force from the Unruh spectrum with the horizon cut-off and finds
"two major flaws ... in the original derivation": with a discrete spectrum the function F(a) that multiplies
the inertial mass is not the one of Eq. (1). "Such flaws, if they do not invalidate, at least will require a
major rethinking of the whole theory" (p.5). The row scores Eq. (1) as its author prints it.

## The test paper

McCulloch and Lucio (arXiv:1908.01434) compare Newton, MOND and QI with the relative velocities of 83 wide
binaries (Hernandez et al., Gaia DR2) in five bins of separation, and find that only QI follows the data.
The binned velocities and their errors are shown in a figure and not printed, so no eval can be built from
that paper's numbers; Hernandez et al. is not on this machine. The paper's own inputs show how soft the
comparison is: a mass "ranging from 0.5 M to 2 M".

The formula it tests can be scored, though, on the eval another helper built tonight from the two Gaia DR3
analyses (`galaxies/wide-binaries`, shown and not counted because the two analyses disagree with each other).
QI has no external-field effect, so its boost grows without limit as the binary widens: at the 30,000 au
edge of those samples Eq. (13) gives (v/v_Newton)² ≈ 8 (6 to 12 over the paper's range of masses), where Chae
finds 1.43 ± 0.06 and Banik et al. 0.99 ± 0.02. Last run: FAIL, 367σ. Whichever of the two analyses is right,
the formula that fitted 83 binaries in 2019 is far from 8,600 and 26,600 binaries in 2023–2024.

## Who is favoured by this row existing

The row is treated as MOND is: one formula on the galaxy relation, and the solar-system consequence of the
same formula. It is owed the statement that it has no fitted number.
