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

RESULTS_TABLE
