# atomic/mercury-lande-g

**What is asked.** In a weak magnetic field a level of an atom splits into 2J + 1 sublevels, g mu_B B apart. For
twenty levels of neutral mercury, named by their spectroscopic designations, what is g?

**Why this eval.** It is the anomalous Zeeman effect in its cleanest form. A spinless electron on an orbit has
the magnetic moment e/2m times its angular momentum, so every level has g = 1 and every line is a normal
triplet. Mercury's measured values run from 0.499 (6s6d 3D1) to 2.009 (6s9s 3S1). The eval asks for the number
that the electron's spin, its g of about 2, the addition of angular momenta and the mixing of singlet with
triplet have to produce together.

**Data.** The column `Lande` of the NIST ASD level table of Hg I (ver. 5.12; source named by the database:
Saloman 2006), [data/nist-asd-spectra](../../../data/nist-asd-spectra/PROVENANCE.md). All twenty levels that carry
a value are used: seventeen of the configurations 6s ns, 6s np, 6s nd (LS designations) and three of
5d9 6s2 6p (J1K designations). Nothing was typed.

**Inputs.** The designation (quantum numbers as numbers) and, for the 6s nl levels, the measured energies of the
four levels of the configuration. The energies are there because in mercury the spin-orbit interaction mixes
the singlet and the triplet level of equal J, and the amount of mixing can be computed from where the four
levels lie. A theory that does not need them ignores them.

**Error model, stated before any theory was run.** The table prints no uncertainty. Sigma is one unit of the last
printed digit: 1e-6 for 6s6p 3P1, 1e-5 for eight levels, 1e-4 for ten, 1e-3 for one. It is our guess. With it, no
calculation that stops short of a relativistic many-electron treatment passes the strict test, and none on the
board does; what the eval ranks is closeness, the number of printed digits reproduced.

**Who is favoured.** Any theory with electron spin and vector addition of angular momenta. The pure-coupling
values were worked out by hand for a few levels while the eval was designed, so `lande-1923` is named under
`selected_for`.

**Weaknesses.**
- The error model is invented, and the measurements behind the table are not identified in any file here.
- Designations are theory-laden labels. The three J1K levels are strongly mixed with neighbouring series; a
  pure-coupling answer for them is off by 0.05 to 0.11, and nothing among the inputs lets a theory do better.
- One atom. The other level tables of the folder (Na I, Cd I, Ne I, He I, H I, Hg II) carry no g column.
- It does not test the Zeeman patterns of lines directly (no measured splittings are on this machine); a line's
  pattern follows from the g of its two levels.

## Results

First run, 2026-12-16 UTC, with probes. Every row fails the strict test, as the error model said it would.

| row | closeness | chi2/dof | answered | what it is |
|---|---|---|---|---|
| status-quo | 48.6 % | 1.8e6 | 20 of 20 | Lande's formula with g_s = 2 (1 + alpha/2 pi), singlet-triplet mixing from the level energies, pure J1K coupling for the three core-excited levels |
| lande-1923 | 39.1 % | 1.5e7 | 17 of 20 | pure LS coupling, spin g exactly 2; declines the J1K levels (which score zero) |
| lorentz-normal-zeeman | 10.5 % | 1.3e10 | 20 of 20 | g = 1 everywhere; flagged `insensitive` (an honest constant) and `implied` |

Level by level (the status quo's own uncertainty is returned only for levels it treats as mixed):

| level | measured | lande-1923 | status-quo | status-quo minus measured | status-quo's own +- | split |
|---|---|---|---|---|---|---|
| 6s 6p 3P J=1 | 1.486094 | 1.5000 | 1.48052 | -0.00558 | 0.0016 | holdout |
| 6s 6p 3P J=2 | 1.50100 | 1.5000 | 1.50116 | +0.00016 |  | holdout |
| 6s 6p 1P J=1 | 1.01453 | 1.0000 | 1.02064 | +0.00611 | 0.0016 | dev |
| 6s 7s 3S J=1 | 2.00285 | 2.0000 | 2.00232 | -0.00053 |  | dev |
| 5d9 6s2 (2D5/2) 6p 2[3/2] J=1 | 1.2103 | declined | 1.10023 | -0.11007 |  | dev |
| 5d9 6s2 (2D5/2) 6p 2[7/2] J=3 | 1.0867 | declined | 1.03580 | -0.05090 |  | dev |
| 6s 6d 1D J=2 | 1.05803 | 1.0000 | 1.06683 | +0.00880 | 0.0167 | holdout |
| 6s 6d 3D J=1 | 0.49864 | 0.5000 | 0.49884 | +0.00020 |  | dev |
| 6s 6d 3D J=2 | 1.10908 | 1.1667 | 1.10022 | -0.00886 | 0.0167 | dev |
| 6s 6d 3D J=3 | 1.33430 | 1.3333 | 1.33411 | -0.00019 |  | dev |
| 6s 8s 3S J=1 | 2.00375 | 2.0000 | 2.00232 | -0.00143 |  | dev |
| 6s 8p 3P J=1 | 1.4946 | 1.5000 | 1.36642 | -0.12818 | 0.0043 | holdout |
| 6s 8p 3P J=2 | 1.4825 | 1.5000 | 1.50116 | +0.01866 |  | dev |
| 6s 7d 1D J=2 | 1.0219 | 1.0000 | 1.03342 | +0.01152 | 0.0501 | dev |
| 6s 7d 3D J=1 | 0.4996 | 0.5000 | 0.49884 | -0.00076 |  | dev |
| 6s 7d 3D J=2 | 1.1465 | 1.1667 | 1.13364 | -0.01286 | 0.0501 | dev |
| 6s 7d 3D J=3 | 1.3306 | 1.3333 | 1.33411 | +0.00351 |  | dev |
| 6s 9s 3S J=1 | 2.0088 | 2.0000 | 2.00232 | -0.00648 |  | dev |
| 5d9 6s2 (2D5/2) 6p 2[5/2] J=2 | 1.1170 | declined | 1.04009 | -0.07691 |  | holdout |
| 6s 8d 1D J=2 | 1.028 | 1.0000 | 1.02198 | -0.00602 | 0.0107 | dev |

What the table shows.

- **The spinless answer** is wrong by up to 1.0.
- **Lande's formula** is right to 0.001 to 0.003 on unmixed levels of the lower configurations and wrong by 0.015 to
  0.06 where singlet and triplet mix.
- **The radiative correction** to the spin's g is visible: on 6s7s 3S1 the measured 2.00285 is reached to 0.0005
  with it and to 0.003 without.
- **The mixing computed from the energies** takes two thirds of the error away in 6s6p (1.4805 against 1.4861
  measured and 1.5 pure) and most of it in 6s6d and 6s7d. The uncertainty the status quo states for 6s6p, 0.0016,
  is a quarter of its actual error there: the one-configuration model is more consistent with its input energies
  than it is right.
- **Where the status quo does worse than the pure formula: 6s8p 3P1** (1.366 against 1.4946 measured; pure 1.5).
  The four energies of 6s8p, read as one configuration, imply a 27 % admixture of the singlet; the measured g says
  about 1 %. The configuration is perturbed from outside (its 3P2 level has g = 1.4825, which no mixing within
  the configuration can produce), the model has no way to know, and its stated uncertainty (0.004) does not cover
  the miss. This is a failure of the calculation as implemented here, left as it is.
- **The three 5d9 6s2 6p levels** are off by 0.05 to 0.11 in pure J1K coupling, with no uncertainty stated.
- 6s9s 3S1 is measured at 2.0088 where any single-configuration answer is 2.0023; the table gives it to four
  decimals, and the difference is either mixing with another J = 1 level or an error larger than the last digit.

