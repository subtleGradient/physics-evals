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

![closeness and verdict of the status quo, the continuum models and the references on every counted eval](scoreboard/matrix_headline.png)

Colour is closeness (how much of each measurement a theory reproduces, 0 to 100%); the word is the
strict verdict, framed in dark red for FAIL and orange for tension because a close miss is still green;
grey is an abstention. A blue-grey cell marked "=" is an answer identical to the
status quo's (borrowed or re-derived): it shows consistency with the status quo and cannot favour
either theory. What an alternative adds, or loses, is in its coloured cells. The full board, every theory and every eval, with how each
answer was produced, is [scoreboard/SCOREBOARD.md](scoreboard/SCOREBOARD.md) and
[scoreboard/matrix.png](scoreboard/matrix.png).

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
