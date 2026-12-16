# physics-evals

Theory-agnostic, implementation-agnostic evals for physical theories.

TodoMVC gave every front-end framework the same small application to build and the
same tests to pass, so that frameworks could be compared. This repository does the
same for theories of physics: **one set of questions put to nature, any number of
theories answering them through the same narrow interface, and a scoreboard that
records not only how close each answer is but how it was produced.**

**Open [index.html](index.html)** (double-click it; one self-contained file) for the current board.

    ./pe list                      # evals and theories
    ./pe selftest                  # prove each eval is a test: noise fails, a lookup table is caught
    ./pe run                       # every theory against every eval -> index.html, scoreboard/SCOREBOARD.md
    ./pe run -t newton -e 'galaxies/*' --no-probes
    ./pe scan                      # numbers a theory carries that equal a number it is scored on

The committed [index.html](index.html) and [scoreboard/](scoreboard/) are the last full run. Per-case results go to
`results/`, which is not tracked (about 190 MB for a full run); `./pe run` regenerates it.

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
   the Pareto panels at the top of [index.html](index.html).

## The board

![what the run shows, the two charts (firm passes by a theory's own code against its description length; own firm passes the status quo lacks), the badges, and one row per theory](scoreboard/index.png)

![one row per theory by sector and pack, and what each theory says where no eval decides](scoreboard/index_packs.png)

![the full board: every eval against every theory, coloured by strict verdict, with out of scope drawn dark](scoreboard/index_board.png)

The pictures are screenshots of [index.html](index.html), a single self-contained file in the root of the repository:
**open index.html for the live page** (double-click it; it fetches nothing). `./pe run` and `./pe report` rewrite it, and
`./pe report --screenshot` (or `tools/screenshot.sh`) redraws the pictures; the whole page in one picture is
[scoreboard/index_full.png](scoreboard/index_full.png). From top to bottom:

- **In one minute**: what is asked, what a firm pass is, what the status quo is, and the three marks that are easy to
  miss. The words the page uses are one click below it (closed by default). Then **what this run shows**: a few sentences
  written by hand after the run ([scoreboard/FINDINGS.md](scoreboard/FINDINGS.md)); the box stays empty rather than show
  the notes of an earlier run.
- **Two charts.** Across, in both: the *description length* of a theory, the compressed size of the code that runs, its own
  plus every file it borrows from another theory in full, plus its parameters. Up, on the left (*Elegance*): the firm
  passes by the theory's own code on answers that are not identical to the status quo's (typing the status quo's formula
  again is a theory's own code and not its own result; those passes are a faint whisker above the point). Up, on the right
  (*Beyond the status quo*): the own firm passes that the status quo lacks. A theory that incorporates another mostly as
  it is pays for all of the borrowed code and is credited with none of the borrowed answers, so it lands at the bottom
  right, next to the fixture `_patchwork`, which does exactly that with no idea behind it. The status quo and its parts
  are hollow and counted in full (their answers are the status quo's by definition); the frontier runs through every
  theory, the parts included; the fixtures are reference marks.
- **Firm passes are printed as N (+S selected)** everywhere. S are passes on evals whose author knew that answer when
  adding the eval; they are kept out of N, out of the charts and out of the order of the rows.
- **Badges**, light-hearted, each a sort of the table by the rule printed under it. A row built in this repository cannot
  win one that reads as praise; a badge that sorts on stances or on what a theory invokes is not awarded until every
  theory has stated them.
- **One row per theory**, twice. First: firm passes by its own code and in all, the description length with the share that
  is borrowed, the lines shared between sectors and the imported share (a description of the implementation, reported by
  the SDK inside the theory's own process; not a measure of the idea), the unseen share of the cosmic energy budget that
  the theory's manifest invokes, and the firm passes by age of discovery (Newton's, the electric age, Einstein's, the
  nuclear age, the modern). Second: closeness by sector and pack, the headline being the mean over sectors so that each
  area of physics has one vote; each pack cell also carries the tally of the evals that are shown but not counted.
  Order: the status quo, its parts, the theories with a firm pass of their own that the status quo lacks, the other
  theories from the literature by the firm passes of their own code on answers not identical to the status quo's (ties
  by name), then the rows built in this repository next to the fixtures they are to be read against. The closeness over
  sectors is never printed without the part of it that is the row's own.
- **What each theory says where nothing here decides**: faster-than-light signals, the number of dimensions, entanglement,
  determinism, dark matter, singularities, quantum gravity, in the words of each row's manifest. Not scored.
- **The full board**, every eval against every theory, coloured by the strict verdict: green is a firm PASS, yellow-green with
  "?" a marginal pass, amber a tension, red a FAIL. The number is the closeness in percent. A paler cell marked "=" is not the
  theory's own answer (identical to the status quo's, or borrowed from another theory): it shows consistency and cannot
  favour the theory. A magenta corner marks a cell where a measured value of the eval was found in the theory's files; a
  blue corner one whose answer the eval's author knew, or that was changed after its score was seen. Each eval carries the
  tag of its age of discovery.

A dark hatched cell is **out of scope**: the theory gives no answer there, and the cell scores zero. A theory that covers one
corner of physics is shown as covering one corner. On the live page the header rows, the names and the status quo's
column stay in place while scrolling, each cell has a tooltip with χ²/dof, σ and the flags on how the answer was produced,
and three switches, which need no script, reduce the columns to the headline theories, hide the evals that are not
counted, and group the board by era instead of by pack.
[scoreboard/SCOREBOARD.md](scoreboard/SCOREBOARD.md) has the same numbers as text.

What is on it:

- **Evals** in eight counted packs: the static gravity of one body; gravity that moves (waves, binary
  pulsars, preferred frames); the null tests that kill medium theories (isotropy, time dilation,
  dispersion, free fall, polarization); cosmology (supernovae, BAO, the CMB acoustic scale, the
  distance ladder); galaxies (rotation curves, lensing); atoms; nuclei; particles. A ninth pack,
  ordinary matter (thermodynamic identities, a glass, a superfluid), is a preview where noted.
- **The status quo and its parts.** `status-quo` is a patchwork: general relativity, ΛCDM, the Standard
  Model, fits for the strong interaction. Each part is also a row of its own (`general-relativity`,
  `lambda-cdm`, `standard-model`, `strong-phenomenology`, `thermodynamics`, `quantum-hydrodynamics`), so
  that the page shows which part earns which cells and where each is out of scope.
- **Famous failures** that calibrate the suite: Newton, a rigid ether, Nordström's scalar gravity,
  Einstein–de Sitter, tired light, Bohr, the quark model without colour, minimal SU(5), the Standard
  Model with massless neutrinos.
- **Published alternatives**: MOND, TeVeS, Verlinde's emergent gravity, superfluid dark matter,
  Einstein-aether, Brans–Dicke, a Chaplygin gas, R_h = ct, a polarizable vacuum, conformal gravity,
  w0wa dark energy, Starobinsky inflation, string theory, loop quantum gravity, asymptotic safety,
  supersymmetry, the Koide relation, the multiple-point principle, tri-bimaximal mixing. Each is scored on what it predicts for
  these evals and is out of scope elsewhere.
- **The continuum models**: a minimal extraction of the Asymmetric Metric-Tensor model with permalinks
  to its manuscripts, untouched; `asymmetric-tensor-fork`, a fork of it made here and not endorsed by
  its author; and `fluid4d`, built here by invalidation, with its failed drafts kept on the board
  ([journal/0004](journal/0004-a-continuum-model-by-invalidation.md)).
- **Fixtures**: `_noise` (the floor of every eval), `_oracle` (a lookup table of the answers, the
  ceiling and the reference cheat), `_patchwork` (other theories' answers stapled together with no
  idea behind them: where a union lands), and the red team's cheats (`theories/_cheat_*`,
  [redteam/](redteam/)).

## What the board says about unification

No row is unified. The status quo reproduces the most and is a patchwork by construction; each of
its parts alone covers a corner. The two continuum models that answer the most (`fluid4d` and the
fork) do so by borrowing or re-deriving published theories sector by sector, and the fixture
`_patchwork`, which does only that, lands where they land. What they add is one relation each, a
variant of the long-known coincidence between the galactic acceleration scale and cH₀/2π, which
saves one fitted number and fits no better than fitting it. No eval on the board needs two sectors in
one calculation, so the board cannot yet tell a unified theory from a stapled one; the measurements
that could are the first section of [docs/DATA_WISHLIST.md](docs/DATA_WISHLIST.md)
([journal/0007](journal/0007-out-of-scope-a-fork-and-what-unified-means.md)). The first slot for one
exists, without data: `cross/white-dwarf-mass-radius` (degenerate electrons and gravity in one
integration). The harness skips it until measured masses and radii are supplied; of the rows on the
board only the status quo has a calculation for it.

## Where to look

| | |
|---|---|
| [index.html](index.html) | the board: Pareto frontiers, one row per theory, every eval against every theory |
| [scoreboard/SCOREBOARD.md](scoreboard/SCOREBOARD.md) | the same standings as text, with how each answer was produced |
| [docs/DATA_WISHLIST.md](docs/DATA_WISHLIST.md), [docs/WISHLIST_alternatives.md](docs/WISHLIST_alternatives.md) | the data that would let the board say more |
| [docs/SCORING.md](docs/SCORING.md) | closeness, tension, probes, net bits |
| [docs/PROTOCOL.md](docs/PROTOCOL.md) | the interface a theory implements |
| [docs/WRITING_AN_EVAL.md](docs/WRITING_AN_EVAL.md), [docs/WRITING_A_THEORY.md](docs/WRITING_A_THEORY.md) | how to add either |
| [docs/PROCESS.md](docs/PROCESS.md) | red–green–refactor and invalidation-driven development |
| [evals/OBSERVABLES.md](evals/OBSERVABLES.md) | the vocabulary shared by evals and theories |
| [journal/](journal/) | what was tried, in order |
| [redteam/](redteam/), [review/](review/) | attempts to game the harness; two independent reviews: the first of fairness and of every number typed in its round ([REPORT.md](review/REPORT.md)); the second of the rows and evals added in the second session, with the typed numbers it re-read listed there ([REPORT-2.md](review/REPORT-2.md)) |

## Requirements

Python 3.12 with numpy, scipy and PyYAML; some evals also need mpmath, pandas, astropy (with
pyerfa) or h5py to build their cases. For the sandbox, a Linux kernel with
Landlock and the `landrun` binary at `tools/landrun` (or `PE_LANDRUN`); without it
theories run unsandboxed and every result is flagged. Large datasets are referenced
under `PE_UPLOADS` (default `~/Uploads`); evals whose data are absent are skipped.

    python3 -m unittest discover -s tests     # harness self-checks
    ./pe doctor                               # sandbox, data, evals
