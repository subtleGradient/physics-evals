# lambda-cdm

Flat Lambda-CDM by itself, as one part of the patchwork that [status-quo](../status-quo/) is.

## What the theory is

General relativity with two additions to the matter that is seen: cold dark matter and a
cosmological constant, in a spatially flat universe. It is general relativity with its inputs
supplied, so it answers everything [general-relativity](../general-relativity/) answers, and the
cosmology and galaxy packs as well.

Its numbers are fitted, and they are declared here exactly as the status quo declares them
(copied by `derivations/sync_from_status_quo.py`, which fails with `--check` if the copy is stale):

- Omega_m and H0, fitted jointly to the counted cosmology evals; n_s, fitted to the number that
  `cosmology/planck2018-primordial` quotes (that cell is flagged as a restatement);
- N_eff = 3.046, a Standard-Model calculation that this row takes as a postulate;
- the baryon density and the redshifts of last scattering and of the drag epoch, which the evals supply;
- ten numbers of the halo recipe (stellar-to-halo mass relation and concentration), fitted by their
  authors to simulations and abundance matching, and two prior widths chosen on a dev split.

Of the six fitted parameters of base Lambda-CDM, two (the amplitude of the fluctuations and the
optical depth) are asked for by no eval here and do not appear.

## What is borrowed

Everything. The modules `gravity.py`, `dynamics.py`, `lorentz.py`, `cosmology.py` and `galaxies.py` of
theories/status-quo are borrowed and declared, so every cell of this row is drawn as identical to the
status quo's. The row adds no evidence; it shows which part of the patchwork earns which cells.

## Out of scope, by pack

| pack | | reason |
|---|---|---|
| gravity, dynamics, lorentz | answered | general relativity; `solar-system-extra-acceleration` is the push of the fitted cosmological constant |
| cosmology | answered | the Friedmann equation with the fitted Omega_m and H0 |
| galaxies | answered, except `sparc-rar-binned` | NFW halos from the halo recipe; the model has no law g_obs(g_bar) and declines that one |
| atomic | out of scope | general relativity with a dark sector has no quantum theory of matter |
| nuclear | out of scope | the same |
| particle | out of scope | the same |
| mechanics (session 3) | answered, except two | as general-relativity: the flattening of Jupiter and pipe flow need a property of matter |
| electromagnetism, quantum, thermal, devices, matter, cross (session 3) | out of scope, except `electromagnetism/michelson-morley` | no theory of charges, heat or quanta |

## What fails inside its own packs

The Cepheid distance ladder is in tension with the H0 that the CMB acoustic scale requires (the Hubble
tension, 3.9 sigma in this fit). The galaxy pack is the weak one, because the halo recipe is a
population average. Of the five galaxy evals the row answers, two pass (the outer rotation curve with a
halo fitted per galaxy to the inner curve, and the lensing-to-dynamical mass ratio, which needs no
halo); the rotation curves predicted without per-galaxy fitting are in tension; the Tully-Fisher
relation and the weak-lensing acceleration relation fail strictly.

## Added in the third session

Everything [general-relativity](../general-relativity/README.md) gained (Newtonian mechanics of gravitating
bodies from `classic_mechanics.py`, `eras_mechanics.py` and `libs_mechanics.py`; the four statements of
`modified_gravity_tests.py`; time dilation and the Tolman dimming from `outsider_tests.py`), and the status
quo's stated abstention on `cosmology/cosmological-constant-magnitude` from `unification_tests.py`: the
density of dark energy is this model's fitted parameter, not a prediction. Not taken: the flattening of
Jupiter (`eras2_mechanics.py`, needs an equation of state), pipe flow, and everything about charges, light in
media, heat, circuits and quanta; the five new packs other than `mechanics` are out of scope with a stated
reason, except `electromagnetism/michelson-morley`.

## Last run

Session 3, all evals, in the sandbox, without probes (`./pe run -t lambda-cdm --no-probes`); the table is printed by
`python3 theories/general-relativity/derivations/last_run_table.py lambda-cdm` from the cells in `results/`, and the
board is the authority where the two differ. Closeness is over the counted evals of a pack, an unanswered eval
counting as zero. A pack with fewer than three counted evals is a preview and enters no mean. The last column
checks the claim of this row: every cell it answers has the chi-squared of the status quo's cell.

| pack | closeness | strict passes / counted evals | strict verdicts, every eval of the pack | status quo, closeness | answered cells equal to the status quo's |
|---|---|---|---|---|---|
| atomic | 0.0% | 0 / 6 | 13 unanswered | 66.8% | 0 of 0 |
| cosmology | 96.2% | 8 / 9 | 16 PASS, 1 TENSION, 1 FAIL, 1 unanswered | 96.2% | 18 of 18 |
| cross | preview | 0 / 0 | 1 unanswered | preview | 0 of 0 |
| devices | preview | 0 / 0 | 4 unanswered | preview | 0 of 0 |
| dynamics | 99.8% | 7 / 7 | 11 PASS | 99.8% | 11 of 11 |
| electromagnetism | 0.0% | 0 / 7 | 1 PASS, 9 unanswered | 65.8% | 1 of 1 |
| galaxies | 86.8% | 1 / 3 | 2 PASS, 1 TENSION, 5 FAIL, 2 unanswered | 86.8% | 8 of 8 |
| gravity | 99.9% | 6 / 6 | 7 PASS | 99.9% | 7 of 7 |
| lorentz | 99.8% | 7 / 7 | 7 PASS | 99.8% | 7 of 7 |
| matter | preview | 0 / 2 | 8 unanswered | preview | 0 of 0 |
| mechanics | 97.0% | 2 / 3 | 4 PASS, 2 FAIL, 2 unanswered | 99.5% | 6 of 6 |
| nuclear | 0.0% | 0 / 7 | 11 unanswered | 60.0% | 0 of 0 |
| particle | 0.0% | 0 / 18 | 23 unanswered | 89.7% | 0 of 0 |
| quantum | 0.0% | 0 / 9 | 23 unanswered | 98.2% | 0 of 0 |
| thermal | preview | 0 / 2 | 6 unanswered | preview | 0 of 0 |

Mean closeness over the 11 counted packs: **52.7%** (status quo: 87.5%). Strict passes on counted evals of counted packs: 31.

Every cell it answers equals the status quo's, as it must: the code is the same. Where a pack's closeness is
below the status quo's (mechanics, electromagnetism, quantum and the rest) the difference is the cells this
row declines.
