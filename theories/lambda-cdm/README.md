# lambda-cdm

> **Turn 5.** `theories/status-quo` is retired. This row no longer borrows from it: the modules it answered with are
> copied into its own `modules/` and `observables.d/` (trimmed to the answers this row gives where a module served
> several rows), its fit scripts into `derivations/`, and the row is charged for them. `observables.d/out_of_scope.yaml`
> is now kept by hand. What follows, written when the row was a generated part of the status quo, is kept as history;
> the current scope and tags are in `theory.yaml` and [docs/BLESSED.md](../../docs/BLESSED.md).
>
> The scope narrowed to the model's own concept: the row `extends: general-relativity` and no longer answers that row's
> isolated systems (the gravity, dynamics, lorentz and mechanics cells, and aberration and Fizeau's drag); it borrows from
> general-relativity only the two metric-only answers inside its own packs (time dilation at z, wide binaries). It now
> answers the two hot-big-bang evals with its own copies of the modules: `cosmology/cmb-spectrum-firas` and
> `cross/primordial-helium`; and still the cosmological constant's push on the planets (`dynamics/solar-system-extra-acceleration`).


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

This table covers the packs of the first two sessions. For the packs added since (quantum, electromagnetism,
mechanics, radiation, matter, cross) the reasons are in [docs/BLESSED.md](../../docs/BLESSED.md) (formerly docs/PARTS.md), generated from the
same table as `observables.d/out_of_scope.yaml`.

| pack | | reason |
|---|---|---|
| gravity, dynamics, lorentz | answered | general relativity; `solar-system-extra-acceleration` is the push of the fitted cosmological constant |
| cosmology | answered | the Friedmann equation with the fitted Omega_m and H0 |
| galaxies | answered, except `sparc-rar-binned` | NFW halos from the halo recipe; the model has no law g_obs(g_bar) and declines that one |
| atomic | out of scope | general relativity with a dark sector has no quantum theory of matter |
| nuclear | out of scope | the same |
| particle | out of scope | the same |

## What fails inside its own packs

The Cepheid distance ladder is in tension with the H0 that the CMB acoustic scale requires (the Hubble
tension, 3.9 sigma in this fit). The galaxy pack is the weak one, because the halo recipe is a
population average. Of the five galaxy evals the row answers, two pass (the outer rotation curve with a
halo fitted per galaxy to the inner curve, and the lensing-to-dynamical mass ratio, which needs no
halo); the rotation curves predicted without per-galaxy fitting are in tension; the Tully-Fisher
relation and the weak-lensing acceleration relation fail strictly.

## Added in session 3

What general-relativity gained (the Newtonian-limit answers of the mechanics pack, aberration and Fizeau's drag) is borrowed here too, since this row contains it. Two more modules of the status quo belong to this row: `modules/dark_energy.py`, which declines to predict the size of the cosmological constant (it is fitted), and `modules/relativistic_species.py`, which returns the number of neutrino species that the fitted cosmology carries as a parameter (a Standard-Model number, assumed by the Planck analysis; a consistency check of an input). The table of modules and reasons for every part is [docs/BLESSED.md](../../docs/BLESSED.md) (formerly docs/PARTS.md).

| eval | strict verdict (2026-12-15, about 20:05 PST, no probes) |
|---|---|
| mechanics/moon-test | PASS, 0.2 sigma |
| mechanics/principia-third-law | PASS, 0.2 sigma |
| electromagnetism/fizeau-drag-1886 | PASS, 0.7 sigma |
| electromagnetism/stellar-aberration-1729 | PASS, 1.1 sigma |
| cosmology/planck2018-radiation-density (not counted) | PASS, 0.3 sigma |

The tables further down are from the run with probes made before these packs existed; the next full run replaces them.

## Last run

Run with probes, all evals, in the sandbox (`./pe run -t lambda-cdm -q`). Closeness is over the counted evals of a pack, an
unanswered eval counting as zero; a firm pass is a strict PASS that is not flagged as marginal.

| pack | closeness | firm passes / counted evals | strict verdicts, every eval of the pack | status quo, closeness |
|---|---|---|---|---|
| atomic | 0.0% | 0 / 5 | 9 unanswered | 76.3% |
| cosmology | 96.4% | 5 / 8 | 15 PASS, 1 TENSION | 96.4% |
| dynamics | 99.9% | 7 / 7 | 8 PASS | 99.9% |
| galaxies | 86.8% | 1 / 3 | 2 PASS, 1 TENSION, 2 FAIL, 1 unanswered | 86.8% |
| gravity | 99.9% | 6 / 6 | 6 PASS | 99.9% |
| lorentz | 99.8% | 6 / 6 | 6 PASS | 99.8% |
| nuclear | 0.0% | 0 / 5 | 8 unanswered | 61.1% |
| particle | 0.0% | 0 / 8 | 8 unanswered | 96.5% |

Mean closeness over the 8 packs: **60.4%** (status quo: 89.6%). Firm passes on counted evals: 25, of which 0 are not borrowed. Numbers carried: 206 knob bits, 18 declared parameters.

Every pack it answers equals the status quo's to the digit, as it must: the code is the same.
