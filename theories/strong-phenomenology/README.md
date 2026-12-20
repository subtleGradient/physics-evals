# strong-phenomenology

> **Turn 5.** `theories/status-quo` is retired. This row no longer borrows from it: the modules it answered with are
> copied into its own `modules/` and `observables.d/` (trimmed to the answers this row gives where a module served
> several rows), its fit scripts into `derivations/`, and the row is charged for them. `observables.d/out_of_scope.yaml`
> is now kept by hand. What follows, written when the row was a generated part of the status quo, is kept as history;
> the current scope and tags are in `theory.yaml` and [docs/BLESSED.md](../../docs/BLESSED.md).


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

## Out of scope, by pack

This table covers the packs of the first two sessions. For the packs added since (quantum, electromagnetism,
mechanics, radiation, matter, cross) the reasons are in [docs/BLESSED.md](../../docs/BLESSED.md) (formerly docs/PARTS.md), generated from the
same table as `observables.d/out_of_scope.yaml`.

| pack | | reason |
|---|---|---|
| nuclear | answered | fits; `np-total-cross-section` is answered below 20 MeV only |
| particle | `total-cross-section-pp` only | the other cells are Standard-Model calculations and belong to [standard-model](../standard-model/) |
| gravity, dynamics, lorentz, cosmology, galaxies, atomic | out of scope | fitted models of nuclei and hadron scattering say nothing else |

## What fails

Most of the nuclear pack fails strictly: the mass formula is good to about 1 MeV and the masses are
measured to a few keV. The closeness is what a fit with about twenty coefficients buys.

## Added in session 3

Three more modules of the status quo are fits or rules of thumb about hadrons and nuclei and are borrowed here: straight Regge trajectories (`modules/regge.py`, postulated, not derived from QCD), alpha-decay half-lives by barrier penetration with one fitted radius (`modules/alpha_decay.py`), and the neutron skin, which the status quo declines (`modules/neutron_skin.py`). The table of modules and reasons for every part is [docs/BLESSED.md](../../docs/BLESSED.md) (formerly docs/PARTS.md).

| eval | strict verdict (2026-12-15, about 20:05 PST, no probes) |
|---|---|
| nuclear/neutron-skin (not counted) | declined by the status quo itself: no neutron density in the nuclear module (charge-radius formula only);… |
| particle/regge-trajectories | FAIL, 17.4 sigma |
| radiation/alpha-decay-half-lives | FAIL, 176868.7 sigma [in-sample, approximate] |

The tables further down are from the run with probes made before these packs existed; the next full run replaces them.

## Last run

Run with probes, all evals, in the sandbox (`./pe run -t strong-phenomenology -q`). Closeness is over the counted evals of a pack, an
unanswered eval counting as zero; a firm pass is a strict PASS that is not flagged as marginal.

| pack | closeness | firm passes / counted evals | strict verdicts, every eval of the pack | status quo, closeness |
|---|---|---|---|---|
| atomic | 0.0% | 0 / 5 | 9 unanswered | 76.3% |
| cosmology | 0.0% | 0 / 8 | 16 unanswered | 96.4% |
| dynamics | 0.0% | 0 / 7 | 8 unanswered | 99.9% |
| galaxies | 0.0% | 0 / 3 | 6 unanswered | 86.8% |
| gravity | 0.0% | 0 / 6 | 6 unanswered | 99.9% |
| lorentz | 0.0% | 0 / 6 | 6 unanswered | 99.8% |
| nuclear | 61.1% | 0 / 5 | 1 PARTIAL, 5 FAIL, 2 unanswered | 61.1% |
| particle | 49.3% | 1 / 8 | 1 PASS, 7 unanswered | 96.5% |

Mean closeness over the 8 packs: **13.8%** (status quo: 89.6%). Firm passes on counted evals: 1, of which 0 are not borrowed. Numbers carried: 827 knob bits, 39 declared parameters.
