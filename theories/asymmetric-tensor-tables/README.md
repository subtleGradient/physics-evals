# asymmetric-tensor-tables

**A lookup table, declared as one.** This directory holds the nuclear results that the
"Nuclear Geometry" monograph of the Asymmetric Metric-Tensor model reports, exactly as
committed by its author at
[`1e07bee`](https://github.com/lilalittle/asymmetric-tensor/tree/1e07bee2e765b237301ef8e69491dc4f3957f010),
and serves them back. It computes nothing except differences of two table entries.

## Why it exists

The main extraction, [`theories/asymmetric-tensor`](../asymmetric-tensor/), abstains on
every nuclear eval: the monograph states no function of Z and N. Each nuclide is
set up by hand (cluster geometry, basis, scale grid) and run through numerical
modules with committed run times of one minute to two hours
(`trefoil_03`: 68 s, `trefoil_04`: 6655 s, `trefoil_05`: 526 s), and the numbers in the
text are the printed outputs of those runs. The suite's rule for that theory is to
implement stated formulae and to store no results.

The numbers exist, however, and the author stands behind them. This variant puts them on
the scoreboard in the only honest form available: as a table, so that one can read off

- how close the committed numbers are, on the nuclides they cover;
- what a table costs: every digit stored is counted as a knob, no question about a
  nuclide outside the table can be answered, and the harness flags the theory
  `lookup-like`.

It is **not** a prediction machine and must not be read as the score of the model.
Whether these numbers are predictions at all (how the per-nuclide choices were made, and
whether they were made with the answer in view) is a question for an audit of the
author's repository, not for this table; see the session log of 2026-12-15 in that
repository.

## What is in the table

[`tables/nuclear.csv`](tables/nuclear.csv), 56 numbers, each with its line in the
manuscript and the committed output file it was printed to
([`derivations/nuclear_sources.csv`](derivations/nuclear_sources.csv)):

| quantity | entries | manuscript |
|---|---|---|
| binding energy (−E₀) | 23: ³H, ³He, ⁴He, ⁶He, ⁶Li, ⁷Li, ⁷Be, ⁸Be, ⁹Be, ¹⁰B, ¹²C, ¹³C, ¹⁴C, ¹⁴N, ¹⁶O, ²⁰Ne, ²⁴Mg, ²⁸Si, ³²S, ³⁶Ar, ⁴⁰Ca, ⁵²Fe, ⁵⁶Ni | [A = 2–5 table](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Nuclear%20Geometry/Nuclear%20Geometry.tex#L901-L930), [Z = 2–7 table](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1294-L1328), [Z = 8–28 tournament](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1448-L1485) |
| rms charge radius | 24: the same without ⁸Be, plus ²H and ⁵⁶Fe | same tables |
| separation energy | 8: S_n(¹⁷O), S_p(¹⁷F), S_p(¹⁶O), S_n(¹⁶O), S_n(⁴¹Ca), S_p(⁴¹Sc), S_p(⁴⁰Ca), S_n(⁴⁰Ca) | [particle/hole ladder](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1519-L1541) |
| ³H–³He mirror splitting | 1 (769.2 keV) | [A = 2–5 table, mirror row](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Nuclear%20Geometry/Nuclear%20Geometry.tex#L923) |

The table is rebuilt and checked by
[`derivations/build_tables.py`](derivations/build_tables.py): every value must occur
verbatim in the committed output file it is attributed to *and* on a line of the TeX that
names the nuclide. The list of values started from the transcription made for the audit
of 2026-12-15 (`empirical/nuclear/model_predictions.json` in the author's repository).

Left out on purpose:

- **²H binding energy** (−2.2246 MeV): it is the calibration input that fixes the model's
  coupling G_S, not a result.
- **⁵⁶Fe binding energy**: the manuscript gives two inequivalent statements (−449.03 MeV
  from a fixed-width "tournament" that the text itself says carries a clamping penalty,
  and a mass per nucleon from a two-step ladder). Neither is stored.
- Excitation energies, γ-ray energies, half-lives, moments and NN phase shifts (no nuclear
  eval asks for the first four as printed; see `nuclear/excitation-energies` for the three
  level energies that are asked).
- **⁴⁰Ca binding energy** (removed 2026-12-20): the author withdrew the printed −342.10 MeV on
  2026-12-16 because it "sits on the `sc_grid` lower edge"; on a converged grid the same functional
  falls to about −359 MeV ([#105](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7763405670);
  ledger [`../asymmetric-tensor/upstream/tom-fixes.tex`](../asymmetric-tensor/upstream/tom-fixes.tex) L484, NUC-01 at L405).
  The ⁴⁰Ca charge radius (3.427 fm) and separation energies come from the same grid point and are
  kept only because he did not withdraw them by name; see the note below.
- Where the repository history holds several values for one quantity (⁴⁰Ca has six), only
  the value in the manuscript at the pinned commit is stored.

Derived answers: a separation energy or mirror difference that the manuscript does not
print is answered as the difference of two table energies when both are in the table
(for example S_n(¹³C) = 95.650 − 92.288 = 3.362 MeV), and not otherwise.

## What the scoreboard shows (2026-12-15)

Over a whole eval the closeness is low because most cases are abstentions (23 of 2548
nuclides). On the covered nuclides alone, against the two formula theories on the same
nuclides (rms residuals, from [`derivations/compare_on_covered.py`](derivations/compare_on_covered.py)):

| subset | this table | liquid-drop (5 fitted) | status-quo (11 fitted + 8) |
|---|---|---|---|
| binding energy, A ≤ 16 (15 nuclides, ³H–¹⁶O) | 1.22 MeV | 2.87 MeV | abstains |
| binding energy, A ≥ 17 (8 nuclides, ²⁰Ne–⁵⁶Ni) | 14.0 MeV | 1.86 MeV | 3.14 MeV |
| charge radius (22 nuclei, ²H–⁵⁶Fe) | 0.071 fm | 0.46 fm | abstains on 15 of them |
| separation energies (20 values) | 1.36 MeV | 2.10 MeV | abstains on 16 |
| mirror difference ³H–³He, ⁷Li–⁷Be | 0.005 and 0.143 MeV | 0.70 and 0.93 MeV | abstains |

So the committed numbers are closer than a five-term drop formula for the light nuclei
and for radii, and much further (14 MeV against 2 MeV) for the α-conjugate nuclei from
²⁰Ne to ⁵⁶Ni, with ⁴⁰Ca (+0.05 MeV) the exception. A table cannot say why. (The author's
answer of 2026-12-16: the exception was a grid-edge artefact, and he withdrew it; the table above
predates its removal.)

## What the author's replies of 2026-12-16 mean for this table

- ⁴⁰Ca's energy is withdrawn and removed (above).
- The ⁵⁶Fe mass-per-nucleon minimum is withdrawn too (#105); it was never stored.
- The Euler-angle grid is converged only for ¹⁶O; the cores from ²⁰Ne to ⁵⁶Ni move by 4 to 25.5 MeV
  on a finer grid (ledger NUC-01, L405). Those energies stay, because they are what the manuscript
  prints, but they are not converged results of the author's own functional.
- The committed Module 04 drifts from the manuscript for the Hoyle state (−87.530 against the printed
  −83.917 MeV) and ¹³C (S_n −1.474 against +3.362 MeV) (ledger NUC-10, L415). The table keeps the
  printed values.
- ⁶He: the author restores ⁶He → ⁴He + 2n at −0.564 MeV (unbound; measured +0.975) to his table of
  signs (#107; ledger NUC-02 L407, L485); the table's difference 27.680 − 28.243 = −0.563 MeV agrees.
- The author asks to be judged on Trefoil Nucleons V3.4 with Modules 00-06 (#133); this table is that
  monograph's printed output at `1e07bee`. When his promised V3.4 fixes land, it should be rebuilt.

## Knobs

56 stored numbers with three to five significant digits, plus their (Z, N) keys; the
harness counts them at 3.32 bits per digit. No parameters, no constants.
