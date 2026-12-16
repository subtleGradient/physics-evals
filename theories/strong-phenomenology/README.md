# strong-phenomenology

The fitted models that [status-quo](../status-quo/) uses where the strong interaction cannot be
computed from QCD in practice, taken out as a row of their own.

## What it is

Not one theory and not the Standard Model. Four recipes, each with its coefficients fitted on dev
splits by the status quo's scripts (theories/status-quo/derivations/nuclear_fit.py, nuclear_nn_fit.py,
fit_total_cross_section.py) and declared here as copied:

- a macroscopic-microscopic nuclear mass formula (liquid drop plus shell corrections, with the magic
  numbers put in by hand), which also gives separation energies, shell gaps and mirror differences;
- a charge-radius formula;
- the effective-range expansion of the two S waves of neutron-proton scattering, up to 20 MeV;
- the PDG/COMPETE form of the total proton-proton cross section (log squared plus Regge powers).

The row exists so that the standard-model row does not take credit for fits, and so that the board
shows how much of the nuclear pack the consensus covers by fitting.

## What is borrowed

Everything: `nuclear.py`, `nuclear_nn.py` and, for the total cross section only, `particle.py` of
theories/status-quo. Borrowing `particle.py` for one observable charges this row for every literal in
that file; the knob count is an overestimate by that amount.

Since the third session the row also carries two stated abstentions of the status quo about this same nuclear
module, borrowed from `neutron_skin.py` and `radiation_lines.py`: a mass formula has no neutron density
(`nuclear/neutron-skin`) and computes no gamma lines (`nuclear/gamma-lines`). They add no score; the cells
now read with the status quo's reason instead of a generic one. The new packs (`quantum`,
`electromagnetism`, `mechanics`, `thermal`, `devices`, `matter`) are out of scope like the old ones.

## Out of scope, by pack

| pack | | reason |
|---|---|---|
| nuclear | answered | fits; `np-total-cross-section` is answered below 20 MeV only |
| particle | `total-cross-section-pp` only | the other cells are Standard-Model calculations and belong to [standard-model](../standard-model/) |
| gravity, dynamics, lorentz, cosmology, galaxies, atomic | out of scope | fitted models of nuclei and hadron scattering say nothing else |

## What fails

Most of the nuclear pack fails strictly: the mass formula is good to about 1 MeV and the masses are
measured to a few keV. The closeness is what a fit with about twenty coefficients buys.

## Last run

Session 3, all evals, in the sandbox, without probes (`./pe run -t strong-phenomenology --no-probes`); the table is printed by
`python3 theories/general-relativity/derivations/last_run_table.py strong-phenomenology` from the cells in `results/`, and the
board is the authority where the two differ. Closeness is over the counted evals of a pack, an unanswered eval
counting as zero. A pack with fewer than three counted evals is a preview and enters no mean. The last column
checks the claim of this row: every cell it answers has the chi-squared of the status quo's cell.

| pack | closeness | strict passes / counted evals | strict verdicts, every eval of the pack | status quo, closeness | answered cells equal to the status quo's |
|---|---|---|---|---|---|
| atomic | 0.0% | 0 / 6 | 13 unanswered | 66.8% | 0 of 0 |
| cosmology | 0.0% | 0 / 9 | 19 unanswered | 96.2% | 0 of 0 |
| cross | preview | 0 / 0 | 1 unanswered | preview | 0 of 0 |
| devices | preview | 0 / 0 | 4 unanswered | preview | 0 of 0 |
| dynamics | 0.0% | 0 / 7 | 11 unanswered | 99.8% | 0 of 0 |
| electromagnetism | 0.0% | 0 / 7 | 10 unanswered | 65.8% | 0 of 0 |
| galaxies | 0.0% | 0 / 3 | 10 unanswered | 86.8% | 0 of 0 |
| gravity | 0.0% | 0 / 6 | 7 unanswered | 99.9% | 0 of 0 |
| lorentz | 0.0% | 0 / 7 | 7 unanswered | 99.8% | 0 of 0 |
| matter | preview | 0 / 2 | 8 unanswered | preview | 0 of 0 |
| mechanics | 0.0% | 0 / 3 | 8 unanswered | 99.5% | 0 of 0 |
| nuclear | 59.9% | 0 / 7 | 1 PARTIAL, 5 FAIL, 5 unanswered | 60.0% | 6 of 6 |
| particle | 35.9% | 1 / 18 | 1 PASS, 22 unanswered | 89.7% | 1 of 1 |
| quantum | 0.0% | 0 / 9 | 23 unanswered | 98.2% | 0 of 0 |
| thermal | preview | 0 / 2 | 6 unanswered | preview | 0 of 0 |

Mean closeness over the 11 counted packs: **8.7%** (status quo: 87.5%). Strict passes on counted evals of counted packs: 1.
