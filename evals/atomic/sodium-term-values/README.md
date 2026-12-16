# atomic/sodium-term-values

**What is asked.** The energy needed to remove the valence electron of sodium from each of 46 levels (3s to
12s, 3p to 11p with both j, 3d to 10d, 4f to 9f, 5g), leaving Na+ in its ground state.

**Why this eval.** It is the first spectrum beyond hydrogen and helium on the board, and the simplest one that
hydrogen's formula gets wrong: in hydrogen the energy depends on n alone, in sodium 3s, 3p and 3d lie at 5.14,
3.04 and 1.52 eV. The size of the departure is the size of the core; its dependence on l is the shell
structure of the atom. The two j levels of each p and d term are separate cases, so the alkali doublets are
inside the eval (and are shown on their own in [sodium-doublets](../sodium-doublets/README.md)).

**Data.** NIST ASD 5.12, Na I (source named by the database: Sansonetti 2008),
[data/nist-asd-spectra](../../../data/nist-asd-spectra/PROVENANCE.md). Every row 2p6 nl without brackets is
used; bracketed rows (interpolated or from series formulas) are not. Nothing was typed.

**Error model, stated before any theory was run.** The database's uncertainties, 2.5e-7 to 9e-6 eV: level and
limit in quadrature. The limit is common to all cases and is treated as independent; no verdict on the board
can depend on that, because every answer misses by far more.

**Who is favoured.** Theories with shells and incomplete screening. `bohr` and `rydberg-1890` are named under
`selected_for`: how they fare was known before the eval was written.

**Weaknesses.**
- Term values rest on the ionization limit, which is an extrapolation of series by a quantum-defect formula; a
  formula of that family (the row `rydberg-1890`) is therefore tested partly against itself at high n.
- Labels n, l, j presuppose the one-electron picture.
- One atom; the heavier alkalis, where the doublets are a hundred times wider, are not on this machine.

## Results

First run, 2026-12-16 UTC, with probes. Every row fails the strict test (errors of 1e-7 to 1e-5 eV), as expected.

| row | closeness (all / holdout) | chi2/dof | fitted numbers | what it is |
|---|---|---|---|---|
| rydberg-1890 | 55.6 % / 55.9 % | 3.5e9 | 4 (on the dev split) | N0 / (n - delta)^2, one delta per series; declines 5g; flagged `in-sample` |
| status-quo | 45.7 % / 43.9 % | 1.6e10 | 0 | Hartree-Fock: frozen Na+ core, valence electron in its direct and exchange field, spin-orbit to first order |
| bohr | 29.5 % / 28.8 % | 1.7e13 | 0 | complete screening, Ry / n^2; flagged `implied` |

A selection of levels (eV):

| level | measured | bohr | rydberg-1890 | status-quo | status-quo minus measured |
|---|---|---|---|---|---|
| 3s 1/2 | 5.1390770 | 1.511708 | 5.089496 | 4.946951 | -3.739 % |
| 4s 1/2 | 1.9477239 | 0.850336 | 1.959517 | 1.907646 | -2.058 % |
| 12s 1/2 | 0.1199194 | 0.094482 | 0.120292 | 0.119332 | -0.490 % |
| 3p 1/2 | 3.0367798 | 1.511708 | 2.975590 | 2.978928 | -1.905 % |
| 3p 3/2 | 3.0346478 | 1.511708 | 2.975590 | 2.977363 | -1.888 % |
| 4p 1/2 | 1.3864485 | 0.850336 | 1.381406 | 1.369622 | -1.214 % |
| 11p 3/2 | 0.1322110 | 0.112441 | 0.132367 | 0.131728 | -0.365 % |
| 3d 3/2 | 1.5220999 | 1.511708 | 1.523976 | 1.514737 | -0.484 % |
| 3d 5/2 | 1.5221061 | 1.511708 | 1.523976 | 1.514731 | -0.485 % |
| 10d 5/2 | 0.1364491 | 0.136054 | 0.136384 | 0.136204 | -0.180 % |
| 4f 5/2 7/2 | 0.8508454 | 0.850336 | 0.850931 | 0.850340 | -0.059 % |
| 9f 5/2 7/2 | 0.1680310 | 0.167968 | 0.168020 | 0.167969 | -0.037 % |
| 5g 7/2 9/2 | 0.5442800 | 0.544215 | declined | 0.544215 | -0.012 % |

What the table shows.

- **Hydrogen's formula** is wrong by a factor 3.4 at 3s and by a factor 2 at 3p, and right to 0.06 % at 4f: the
  error is the penetration of the core, and it dies with l.
- **The calculation with nothing fitted** (status-quo) gets 3s to 3.7 % and is low everywhere. What it lacks is
  the correlation of the valence electron with the core, above all the polarization of the core by the valence
  electron; that is in the theory and not in this implementation. The sign of every residual is the sign of
  that effect.
- **For f and g levels the Hartree-Fock answer is hydrogen's** to the digits shown: the electron does not enter
  the core, so there is no penetration and no exchange to compute, and the whole measured departure from
  hydrogen (0.0005 eV at 4f, 0.00007 eV at 5g) is core polarization. There the status quo as implemented adds
  nothing to `bohr`.
- **Four fitted numbers beat it** overall (rydberg-1890), most clearly at high n, where a constant defect is
  nearly exact, and lose to it nowhere by much. A fitted formula is a description, and says nothing about
  another atom; the calculation gives other atoms by changing Z and the core, and is asked for six of them in
  [valence-electron-ionization](../valence-electron-ionization/README.md).
- The two 3p levels differ by 2.13 meV; the status quo gives 1.57 meV, `bohr` and `rydberg-1890` zero. See
  [sodium-doublets](../sodium-doublets/README.md).

