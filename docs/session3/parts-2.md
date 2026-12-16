# parts-2: the parts of the status quo brought up to session 3

Helper `parts-2`, 2026-12-15, 19:58 to about 20:30 PST. The table of modules, parts and reasons is
[docs/PARTS.md](../PARTS.md) (generated). This file holds what does not fit in a table.

## What was done

- **One generator again.** `derivations/sync_from_status_quo.py` had drifted into three different copies
  (the four original parts and `_patchwork`; thermodynamics; quantum-theory), and three parts
  (quantum-hydrodynamics, stellar-structure, maxwell-electrodynamics) were written by hand. There is now one
  file, identical in the ten directories. `--all` writes every part, `docs/PARTS.md` and the copies of
  itself; `--all --check` fails if anything is stale (about 5 s). A module of the status quo that no part takes
  is listed in `docs/PARTS.md` as "not yet assigned". Reasons can now be given per observable as well as per
  pack, and a part has a default reason, so an eval in a pack that did not exist when the table was written is
  declined with a sentence instead of "not implemented". `_patchwork`'s cut is unchanged and its generated
  files did not change.
- **Every module of the status quo present at 20:09 PST is assigned** (38 modules with observables, 4 helper
  files). No new directory was needed.
- **Claims blocks** on the seven parts that had none. All are "our reading" and say so.
- **Runs**, one part at a time, `--no-probes --no-board -j 1`, on the packs each part answers.

## Strict verdicts of the last run (no probes; only the packs named; not "firm" passes, which need probes)

| part | packs run | counted PASS | counted TENSION or PARTIAL | counted FAIL | uncounted PASS / TENSION or PARTIAL / FAIL |
|---|---|---|---|---|---|
| `general-relativity` | gravity, dynamics, lorentz, mechanics, electromagnetism | 22 | 0 | 0 | 1 / 0 / 0 |
| `lambda-cdm` | the same and cosmology, galaxies | 31 | 2 | 1 | 11 / 0 / 3 |
| `standard-model` | atomic, particle, lorentz, electromagnetism, quantum, radiation | 34 | 0 | 7 | 5 / 1 / 6 |
| `strong-phenomenology` | nuclear, particle, radiation | 1 | 1 | 4 | 0 / 0 / 3 |
| `quantum-theory` | quantum | 4 | 0 | 0 | 1 / 0 / 0 |
| `maxwell-electrodynamics` | electromagnetism, lorentz, quantum | 9 | 0 | 2 | 2 / 0 / 0 |
| `thermodynamics` | matter, mechanics, electromagnetism | 1 | 0 | 0 | 4 / 1 / 0 |
| `quantum-hydrodynamics` | matter | 0 | 0 | 0 | 1 / 0 / 0 |
| `stellar-structure` | cross | 0 | 0 | 0 | its one eval is skipped: no data |

general-relativity's two answers of its own (cmb-temperature, slacs-light-vs-matter) are in packs not run here.
A check after the runs: of the 147 answered cells then in `results/` for these nine rows, 145 carried answers identical
to the ones stored for `status-quo`; the other two are the declared classical answers of maxwell-electrodynamics.

## Decisions, with the doubt in each

1. **standard-model contains the Bell tests and classical electrodynamics.** A quantum field theory is a quantum
   theory, and Maxwell's equations are the classical limit of QED, so the row borrows `quantum_foundations` and
   `history_em` as lambda-cdm borrows general relativity's modules. Consequence: its strict passes on counted
   evals go from 8 (firm, last full run) to 34 (strict, this run). None is new evidence; the number says
   how much of the new board is quantum field theory in flat spacetime. The smaller rows `quantum-theory` and
   `maxwell-electrodynamics` stay, because they show how little is needed for those cells.
2. **The black body sits in thermodynamics, widened to "thermodynamics and statistical mechanics".** The
   calculation needs three things: the modes of the field (Maxwell), the quantum of each mode (Planck) and
   Boltzmann's weights. No one-sector part has all three. I gave it to the row whose step is the one that fails
   classically, and the row's summary and README say what it takes from outside. The other defensible choices:
   standard-model (thermal field theory), or no part at all, leaving it as a cell only the union earns. The eval
   is not counted, so no count depends on this.
3. **maxwell-electrodynamics is restated and fails two evals on purpose.** It was written at 19:36 PST by another
   helper as "Maxwell's equations alone, as in the Treatise of 1873" with three answers. It is now classical
   electrodynamics as it stands in the status quo (Lorentz force, special relativity as the symmetry, no ether)
   and answers twelve observables. On the Compton shift and the photoelectric effect it gives the classical-wave
   answers, borrowed from the historical row `classical-wave-light` and declared: FAIL at 15.5 and 254 sigma.
   Doubt: the photoelectric answer (no change of stopping potential with frequency) is that row's reading of the
   classical expectation, not a printed prediction (`stated: false`, drawn as implied). On the Bell tests the
   row declines instead of borrowing the local-realist bound, because that needs a model of the detector that
   Maxwell's equations do not contain. On Barnett's rotation and on Stern and Gerlach's beams it also declines:
   the answer of circulating classical charges (a gyromagnetic factor of one, a continuous band) needs a model
   of the atom that the field equations do not supply, and the historical row `classical-orbital-magnetism`
   holds it. Someone could argue that all three should be borrowed and fail like the first two. harness/html.py treats a part as saying "nothing the status quo does
   not"; for these two failing cells that is no longer literally true. No score depends on it.
4. **general-relativity and lambda-cdm take four answers of the historical packs**: the Moon test and the third
   law (the Newtonian limit; the status quo's module says so in its own `from`), aberration and Fizeau's drag
   (special relativity). Doubt on Fizeau: the refractive index is matter, given as an input; the row uses only
   the addition of velocities.
5. **No part for classical mechanics.** `theories/newton` (historical, its own code) is that row and already
   answers the mechanics pack. It was not touched.
6. **strong-phenomenology takes alpha decay and Regge trajectories.** Alpha decay is quantum tunnelling through
   a Coulomb barrier, which is quantum mechanics, but the nuclear radius is fitted and the Q-values are inputs;
   I filed it with the fits. It fails strictly, as the status quo does (the status quo's own note: good to a factor of about 2.3 in
   the half-life).
7. **Glueball masses (a lookup of lattice QCD numbers) go to standard-model**, because lattice QCD is the
   Standard Model computed numerically by others. The status word `lookup` is carried over.
8. **The triboelectric answers stay with standard-model** as part of `tabletop.py`. The sign rule is an
   equilibrium argument with an adopted work function; thermodynamics could claim it. It fails (10.4 sigma,
   uncounted) wherever it sits.
9. **Franck-Hertz, the Rydberg frequency and the Lande factors go to standard-model**, not to the historical
   row `quantum-mechanics`, which has its own code and is not a part.
10. **Cavendish's density of the Earth** is declined by general-relativity because the constant of gravitation
    is an input. lambda-cdm and stellar-structure carry G among their constants, and the generator leaves the
    observable undeclared for a row that consumes a forbidden constant (the rule that was already there), so
    those two cells read "not implemented".

## What is honest to claim, and what is not

Honest: the page can now show, for every cell the status quo answers, which named theory inside it gives that
answer, and for every other cell a one-line reason. The parts are generated from one table and can be checked
for staleness in seconds.

Not honest: that any part's pass is evidence beyond the status quo's. Every answer is the status quo's code,
run with the same constants and parameters. The parts nest, so a count per part cannot be added up: the
Standard Model's count includes the cells of quantum-theory and most of maxwell-electrodynamics', and
lambda-cdm's includes general-relativity's. The assignment of a module to a part is a judgment by one
person in half an hour; items 2, 3, 6 and 8 above could be argued the other way.

## What a classical continuum model would have to say

The row `maxwell-electrodynamics` is the calibration for any model that treats light as a wave in a medium and
matter as classical. It gets the nineteenth-century cells and the special-relativistic ones, and it stops at
exactly five places: the black body (it needs a rule for sharing heat among modes that does not diverge), the
photoelectric effect and the Compton shift (energy and momentum exchanged in quanta h nu and h/lambda), spin
magnetism (Barnett's factor of two and the two beams of Stern and Gerlach), and the Bell and GHZ correlations
(which no local field with locally responding detectors reproduces). A continuum model that claims the
electromagnetism, quantum and radiation packs as its own has to produce those five from its postulates, not
import them; importing them is what the status quo does, and the board draws it as borrowed.

## Not built, and why

- No scored comparison "part against status quo, cell by cell" on the page: that is the harness's to draw.
- No probes were run; the lead's full run supplies firm passes.
- `modules/atomic_alkali.py` (sodium term values and doublets, frozen-core Hartree-Fock) was committed to the
  status quo at 20:07 PST, while this work was under way. It is assigned to standard-model and run: both sodium
  evals and atomic/valence-electron-ionization (added 20:10) FAIL strictly there, as for the status quo (no uncertainty is stated and the measurements are
  spectroscopic). Later modules will show up in `docs/PARTS.md` as "not yet assigned" until someone adds a line
  to CUT.
- Nothing was changed in `theories/status-quo`, `harness/`, `index.html` or `scoreboard/`.

## For the lead

- After any change to `theories/status-quo` or to the list of evals:
  `python3 theories/general-relativity/derivations/sync_from_status_quo.py --all`, then commit the part
  directories, `theories/_patchwork/derivations/sync_from_status_quo.py` and `docs/PARTS.md`.
- `scoreboard/FINDINGS.md` says "Alone, general relativity has 20, Lambda-CDM 25 and the Standard Model 8".
  Those numbers will move in the next full run, the Standard Model's by a lot (item 1), and the sentence needs
  the nesting said next to it.
- The HEADLINE list in harness/html.py names three parts; `maxwell-electrodynamics` and `quantum-theory` may
  deserve a place there, since their out-of-scope and failing cells carry the argument of the new packs.

## Data that would help

- Measured white-dwarf masses and radii with errors (the slot `cross/white-dwarf-mass-radius` has been waiting
  since session 2): it is the one eval where a part needs three sectors in one calculation.
- A measured black-body spectrum with errors (the FIRAS monopole table, or a laboratory cavity): the present
  black-body eval scores two constants; a spectrum would separate Planck's law from Wien's and Rayleigh-Jeans'
  point by point and would be a counted three-sector eval.
- A table of specific heats of gases or solids against temperature (the freezing-out of vibration and rotation):
  it is where statistical mechanics needs the quantum, and it would give the thermodynamics part a counted cell
  that classical equipartition fails.
