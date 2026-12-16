# physics-evals

Theory-agnostic, implementation-agnostic evals for physical theories.

TodoMVC gave every front-end framework the same small application to build and the
same tests to pass, so that frameworks could be compared. This repository does the
same for theories of physics: **one set of questions put to nature, any number of
theories answering them through the same narrow interface, and a scoreboard that
records not only how close each answer is but how it was produced.**

    ./pe list                      # evals and theories
    ./pe selftest                  # prove each eval is a test: noise fails, a lookup table is caught
    ./pe run                       # every theory against every eval -> scoreboard/SCOREBOARD.md
    ./pe run -t newton -e 'galaxies/*' --no-probes

The committed [scoreboard/](scoreboard/) is the last full run. Per-case results go to `results/`,
which is not tracked (about 100 MB for a full run); `./pe run` regenerates it.

## The idea in five lines

1. An **eval** asks: *given these inputs, what is measured?* The theory never sees the answer.
2. A **theory** is any executable that speaks JSON lines over stdin/stdout, run in a sandbox
   that cannot read the data.
3. Scores are **graded** (closeness, 0–100%) and **strict** (χ² verdict), side by side.
4. The harness **measures how answers are produced**: numbers carried in the source,
   numbers fitted at run time, response to perturbed inputs, constants consumed.
5. Two axes, not one number: **how much a theory reproduces with its own answers**, and **how
   much it had to be told** (numbers carried, numbers fitted). Noise is low on both; a lookup
   table is high on both; the zone between memorizing and saying nothing is the upper left of
   [scoreboard/economy.png](scoreboard/economy.png).

## The board

![the Pareto frontiers of firm passes and of closeness against bits told, and one row per theory with every pack](scoreboard/index.png)

![the full board: every eval against every theory, coloured by strict verdict, with out of scope drawn dark](scoreboard/index_board.png)

Both pictures are screenshots of [index.html](index.html), a single self-contained file in the root of the repository:
**open index.html for the live page** (double-click it; it fetches nothing). `./pe run` and `./pe report` rewrite it, and
`./pe report --screenshot` (or `tools/screenshot.sh`) redraws the pictures; the whole page in one picture is
[scoreboard/index_full.png](scoreboard/index_full.png). From top to bottom:

- **The Pareto frontiers.** What a theory scores against the bits it had to be told (numbers in its source, declared
  parameters, numbers fitted at run time). Up and to the left is better. The first panel counts firm passes of the strict
  test; the second is closeness, the share of the measured digits reproduced, an unanswered question counting as zero.
  A solid marker is what a theory says that the status quo does not; the hollow marker joined to it includes the answers
  that are identical to the status quo's, borrowed or re-derived. The dashed line runs through the solid markers.
- **One row per theory**, with one heat-coloured cell per pack and the firm passes out of the evals of the pack. The
  blue-grey columns count only the answers that differ from the status quo's, and the rows are ordered by them.
- **The full board**, every eval against every theory, coloured by the strict verdict: green is a firm PASS, yellow-green with
  "?" a marginal pass, amber a tension, red a FAIL. The number is the closeness in percent. A paler cell marked "=" is not the
  theory's own answer (identical to the status quo's, or borrowed from another theory): it shows consistency and cannot
  favour the theory. A magenta corner marks a cell where a measured value of the eval was found in the theory's files.

A dark hatched cell is **out of scope**: the theory gives no answer there, and the cell scores zero. A theory that covers one
corner of physics is shown as covering one corner. On the live page the header row, the eval names and the status quo's
column stay in place while scrolling, each cell has a tooltip with χ²/dof, σ and the flags on how the answer was produced,
and a switch reduces the columns to the headline theories.
[scoreboard/SCOREBOARD.md](scoreboard/SCOREBOARD.md) has the same numbers as text.

What is on it:

- **Evals** in eight packs: the static gravity of one body; gravity that moves (waves, binary
  pulsars, preferred frames); the null tests that kill medium theories (isotropy, time dilation,
  dispersion, free fall, polarization); cosmology (supernovae, BAO, the CMB acoustic scale, the
  distance ladder); galaxies (rotation curves, lensing); atoms; nuclei; particles.
- **Theories**: the status quo (general relativity, ΛCDM, the Standard Model, with every fitted
  number declared); the famous failures that calibrate the suite (Newton, a rigid ether, Nordström's
  scalar gravity, Einstein–de Sitter, tired light, Bohr, the quark model without colour); published
  rivals (MOND, Verlinde's emergent gravity, superfluid dark matter, Einstein-aether, Brans–Dicke,
  TeVeS, a Chaplygin gas, R_h = ct, a polarizable vacuum); a minimal extraction of the Asymmetric
  Metric-Tensor model with permalinks to its manuscripts; and `fluid4d`, a continuum model built in
  this repository by invalidation, with its two failed drafts kept on the board
  ([journal/0004](journal/0004-a-continuum-model-by-invalidation.md)).
- **Fixtures**: `_noise` (the floor of every eval), `_oracle` (a lookup table of the answers, the
  ceiling and the reference cheat), and the red team's cheats (`theories/_cheat_*`, [redteam/](redteam/)).

## Where to look

| | |
|---|---|
| [scoreboard/SCOREBOARD.md](scoreboard/SCOREBOARD.md) | current standings |
| [docs/SCORING.md](docs/SCORING.md) | closeness, tension, probes, net bits |
| [docs/PROTOCOL.md](docs/PROTOCOL.md) | the interface a theory implements |
| [docs/WRITING_AN_EVAL.md](docs/WRITING_AN_EVAL.md), [docs/WRITING_A_THEORY.md](docs/WRITING_A_THEORY.md) | how to add either |
| [docs/PROCESS.md](docs/PROCESS.md) | red–green–refactor and invalidation-driven development |
| [evals/OBSERVABLES.md](evals/OBSERVABLES.md) | the vocabulary shared by evals and theories |
| [journal/](journal/) | what was tried, in order |
| [redteam/](redteam/), [review/](review/) | attempts to game the harness; an independent review of fairness and of every typed number |

## Requirements

Python 3.12 with numpy, scipy and PyYAML; some evals also need mpmath, pandas, astropy (with
pyerfa) or h5py to build their cases. For the sandbox, a Linux kernel with
Landlock and the `landrun` binary at `tools/landrun` (or `PE_LANDRUN`); without it
theories run unsandboxed and every result is flagged. Large datasets are referenced
under `PE_UPLOADS` (default `~/Uploads`); evals whose data are absent are skipped.

    python3 -m unittest discover -s tests     # harness self-checks
    ./pe doctor                               # sandbox, data, evals
