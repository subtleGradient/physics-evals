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
    ./pe run -t newton -e 'galaxies/*' --no-probes --no-board
    ./pe scan                      # numbers a theory carries that equal a number it is scored on

The committed [index.html](index.html) and [scoreboard/](scoreboard/) are the last full run. Per-case results go to
`results/`, which is not tracked (some hundreds of megabytes for a full run); `./pe run` regenerates it.

## The idea in five lines

1. An **eval** asks: *given these inputs, what is measured?* The theory never sees the answer.
2. A **theory** is any executable that speaks JSON lines over stdin/stdout, run in a sandbox
   that cannot read the data.
3. Scores are **graded** (closeness, 0–100%) and **strict** (χ² verdict), side by side.
4. The harness **measures how answers are produced**: numbers carried in the source,
   numbers fitted at run time, response to perturbed inputs, constants consumed.
5. Two axes, not one number: **how much a theory reproduces with its own answers**, and **how long
   its description is**. The description length is the compressed size, in bits, of everything a
   theory's entry on the board (its row) runs, borrowed code included. The row is run from a copy
   that holds exactly the text it is charged for, so what is not charged is not there to be used.
   Noise is low on both axes; a lookup table is high on both; the zone between memorizing and saying
   nothing is the upper left of the chart at the top of [index.html](index.html).

## The board

![the top of the page: the words it uses, what the run shows, one chart of firm passes against description length, and the badges](scoreboard/index.png)

![the rest of the page as it opens: one row per main theory, what each theory claims about the untested, and every eval against the main theories, coloured by strict verdict, with out of scope drawn dark](scoreboard/index_board.png)

Both pictures are screenshots of [index.html](index.html), a single self-contained file in the root of the repository:
**open index.html for the live page** (double-click it; it fetches nothing). `./pe run` and `./pe report` rewrite it, and
`./pe report --screenshot` (or `tools/screenshot.sh`) redraws the pictures. The first is the top of the page through the
badges; the second is the rest as the page opens; [scoreboard/index_full.png](scoreboard/index_full.png) is
everything, with both switches on. From top to bottom:

- **The words the page uses**, then **what this run shows**: a few sentences written by hand after the run.
- **One chart**: firm passes (answers that the strict test does not exclude) against description length in
  thousands of bits (kbit). Up and to the left is better. A solid marker is what a row adds: firm passes of its own
  that could have failed and that the status quo (today's working theories, used together) lacks. The grey circle
  above it counts all its firm passes, including answers borrowed from or identical to another theory's, which show
  consistency and are not a result of the row. A row that incorporates another theory, by borrowing its code or by
  retyping it, pays what that theory costs: it moves right, and its solid marker does not move up.
- **Badges**: superlatives ("most boring", "biggest IOU") computed by fixed rules from the numbers on the page. They
  rank on what a row adds.
- **One row per main theory**: the status quo and its parts, the best-known programmes, every row with a firm pass
  of its own, the rows built in this repository and a few calibration rows. A switch shows all <<rows_total>>. Each
  row has one heat-coloured cell per pack (a group of evals: atoms, cosmology, ...), with the firm passes out of the
  counted evals of the pack, and these columns:
  - **five eras** (before 1800; 1800–1899; 1900–1929; 1930–1974; 1975 to today): firm passes out of the counted
    evals of each. An eval is filed under the year its effect was first established by measurement (its field
    `discovered`), not under the year of today's best number: a 2010 table of the hydrogen lines belongs to 1885.
  - **cross-sector**: firm passes on the evals that need two sectors of physics in one calculation. Each eval lists
    the sectors its answer needs; it is cross-sector when they span two of three domains: spacetime (gravity,
    cosmology), fields (electromagnetism, quantum, nuclear, particle) and heat.
  - **imported (answers · code)**: the share of the row's answers that are someone else's (identical to the status
    quo's or to a published row's, or run from borrowed code), then the share of its description that is borrowed.
  - **description kbit**: the horizontal axis of the chart.
- **What each theory claims about the untested**: whether anything travels faster than light, how many dimensions
  there are, whether entanglement is real, and what the theory needs to exist that nobody has seen, with its share of
  the energy budget of the universe. These are declarations from each theory's manifest (its `theory.yaml`). They
  are not scored.
- **The board**, every eval against the main theories (a switch shows all), coloured by the strict verdict: green is
  a firm PASS, yellow-green with "?" a marginal pass, amber a tension, red a FAIL. The number is the closeness in
  percent. A paler cell marked "=" is not the theory's own answer (identical to the status quo's, or borrowed from
  another theory): it shows consistency and cannot favour the theory. A magenta corner marks a cell where a measured
  value of the eval was found in the theory's files.

A dark hatched cell is **out of scope**: the theory gives no answer there, and the cell scores zero. A theory that covers one
corner of physics is shown as covering one corner. On the live page the header row, the eval names and the status quo's
column stay in place while scrolling, and each cell has a tooltip with χ²/dof, σ and the flags on how the answer was
produced. [scoreboard/SCOREBOARD.md](scoreboard/SCOREBOARD.md) has the same numbers as text.

What is on it:

- **Evals**: <<evals_total>>, of which <<evals_counted>> are counted; the others are shown dimmed, because another eval
  already counts their data or their errors are not yet to be trusted. They are in fourteen packs. Eight are from the
  first two sessions, and the third added to most of them: the static gravity of one body (now also at short
  range); gravity that moves (pulsars with white-dwarf companions; the distortion of the Sun's field by the
  Galaxy's, its quadrupole, which the Cassini probe bounds); the null tests that kill medium theories (dispersion of
  light at TeV energies, drift of the fine-structure constant); cosmology (the time dilation of supernovae, the
  spectrum of the cosmic background); galaxies (discs at redshift 0.6 to 2.6); atoms (sodium, mercury, Franck and
  Hertz, muonic hydrogen); nuclei; particles (jets and colour factors, muon decay, proton decay, the neutrality of
  matter). Five packs are new:
  - **quantum**: Bell and GHZ tests (correlations between distant measurements, scored from the experiments'
    counts) and a search for the radiation that spontaneous-collapse models predict;
  - **electromagnetism**: classic experiments from 1729 to 1923, scored on the numbers their authors printed, typed
    from the original paper where a copy is on the machine (aberration, Fizeau's drag, cathode rays, the
    photoelectric effect, Stern and Gerlach, Compton), with the quantum Hall effect and the triboelectric series;
  - **mechanics**: Kepler's third law, the Moon test and the speed of sound from Newton's *Principia*, and
    Cavendish's weighing of the Earth;
  - **radiation**: the Compton edge and pair-escape peaks measured here from raw gamma-ray spectra, K-alpha X-ray
    lines, alpha-decay half-lives;
  - **cross**: questions that need two sectors of physics in one calculation (the gravitational constant read by an
    atom interferometer, primordial helium, and a slot for white dwarfs that waits for data).

  The fourteenth pack, ordinary matter (water, a glass, a superfluid, refractive indices), is a preview: shown, not
  counted.
- **The status quo and its parts.** `status-quo` is a patchwork: general relativity, ΛCDM, the Standard
  Model, fits for the strong interaction. Each part is also a row of its own (`general-relativity`, `lambda-cdm`,
  `standard-model`, `quantum-theory`, `maxwell-electrodynamics`, `strong-phenomenology`, `thermodynamics` and
  smaller ones), so that the page shows which part earns which cells and where each is out of scope.
- **Historical rivals** that calibrate the suite: Newton, a rigid ether, Nordström's scalar gravity,
  Einstein–de Sitter, tired light, Bohr, the quark model without colour, minimal SU(5), the Standard
  Model with massless neutrinos. The third session gave the classic evals, wherever one exists, a famous wrong theory
  with a definite different answer that the eval has to fail: Descartes' vortices, Newton's isothermal sound, an
  ether carried along by the Earth, the radiation laws of Wien and of Rayleigh and Jeans, light as a classical wave,
  local hidden variables.
- **Published alternatives**: MOND, TeVeS, Verlinde's emergent gravity, superfluid dark matter,
  Einstein-aether, Brans–Dicke, a Chaplygin gas, R_h = ct, a polarizable vacuum, conformal gravity,
  w0wa dark energy, Starobinsky inflation, string theory, loop quantum gravity, asymptotic safety,
  supersymmetry, the Koide relation, the multiple-point principle, tri-bimaximal mixing. The third session added
  outsider theories and research programmes: quantized inertia, the spectral standard model, the Dirac-Milne
  universe, the hydrino, E8, two collapse models (Diósi-Penrose and CSL), the pilot wave, the Wolfram model,
  Geometric Unity, timescape, MOG, AeST, a static plasma universe, Einstein-Cartan and teleparallel gravity, causal
  sets, causal dynamical triangulations, a superfluid vacuum. Each is scored on what it predicts for these evals and
  is out of scope elsewhere. None of the added rows has a firm pass of its own that the status quo lacks.
- **Engineering rows**: fifteen professional libraries as installed (among them CAMB, astropy, REBOUND, MuJoCo,
  QuTiP, PySCF, Pythia, CoolProp), each behind an adapter of 30 to 200 lines. They are implementations, not
  theories. They are here to check the status quo's code and to calibrate the evals from the other side, not to
  compete: they run outside the sandbox, what they know is not charged, and they win nothing. Three findings
  ([docs/ENGINEERING.md](docs/ENGINEERING.md)). Given the status quo's two fitted numbers, CAMB, the field's own
  code for the early universe, puts the acoustic angle of the cosmic background 3.8σ from Planck's value, where the
  status quo's cell passes by construction; 2.8σ of that is the one neutrino of 0.06 eV that CAMB adds by default
  and the status quo's model does not have, and like for like the two codes differ by 0.7σ. With Planck's own
  parameters (astropy) the distance ladder fails at 5.1σ; the status quo's cell reads 3.9σ because its Hubble
  constant is a compromise fitted with the ladder among the data. A table of decay data used in radiation
  protection differs from the half-lives the eval scores by 52% for samarium-146 and by 31% for platinum-190.
- **The continuum models**: a minimal extraction of the Asymmetric Metric-Tensor model with permalinks
  to its manuscripts, untouched; `asymmetric-tensor-fork`, a fork of it made here and not endorsed by
  its author (`asymmetric-tensor-fork-plus-gr` shows what stapling general relativity in would add); and
  `fluid4d`, built here by invalidation, with its failed drafts kept on the board
  ([journal/0004](journal/0004-a-continuum-model-by-invalidation.md)).
- **Fixtures**: `_noise` (the floor of every eval), `_oracle` (a lookup table of the answers, the
  ceiling and the reference cheat), `_patchwork` (other theories' answers stapled together with no
  idea behind them: where a union lands), and the red team's cheats (`theories/_cheat_*`,
  [redteam/](redteam/)).

## What the board says about unification

No row is unified. The status quo has the most firm passes, <<sq_firm>> of the <<evals_counted>> counted evals, and is
a patchwork by construction; each of its parts alone covers a corner. It passes the classics:
<<sq_firm_before_1930>> of the <<counted_before_1930>> counted evals whose effect was established before 1930.

Three counted evals now need two sectors in one calculation: the spectrum of the cosmic background (quanta, heat and
an expanding universe), the gravitational constant read by a matter-wave interferometer (the pull of a source inside
the wave equation of one atom), and primordial helium (the expansion rate, the weak interaction and nuclear binding).
The status quo passes all three, and each of its parts alone is out of scope on them. None of the three can tell a
unified theory from the status quo. The interferometer and helium are each one measurement, and any theory in which
gravity couples to everything alike and the early universe was hot can pass them; no published rival fails the
first. The black-body answer is two textbook results used together. And a union of sector theories can borrow the
finished calculation, in which case the board draws the cell as the status quo's. What the three add is a place
where a row must connect its sectors before it may answer at all.

Three Bell tests and a GHZ test fail every local model that answers them (a model in which nothing acts on a distant
measurement faster than light), the two rows built here included. For a fluid model of space this is a result and
not a gap: a local field on spacetime cannot pass those cells. The continuum theory that does is the pilot wave of
de Broglie and Bohm, which is non-local and lives in configuration space.

`fluid4d` 0.5 is smaller than 0.4: seven postulates instead of eleven, six declared parameters instead of
eighteen, nothing fitted at run time. It has no firm pass of its own. It has <<fluid4d_counted_fails>> counted
failures: three Bell tests, the GHZ test, and Cassini's bound on the Sun's quadrupole, which the one postulate that is
its own fails at 7.6σ with no free number. The fixture `_patchwork`, which staples the same published rows together
with no postulates, answers the same evals, fails the same tests and has the shorter description: the board does
not tell the two apart.

The fork now carries only the model's own answers: what follows from the manuscripts and from the fork's declared
departures. It has no firm pass of its own that the status quo lacks and <<fork_counted_fails>> counted failures. On
Cassini's bound the author's printed law passes, by the calculation in the fork's README, where the fork's
completion of it fails at 8.4σ.

What it would take for either row to answer more is written pack by pack in
[WHAT_IT_WOULD_TAKE.md](theories/fluid4d/docs/WHAT_IT_WOULD_TAKE.md) and
[GAPS.md](theories/asymmetric-tensor-fork/docs/GAPS.md); about half of the board cannot be reached by either
without importing another theory whole. The seventeen places where the manuscripts of the fork's original contradict
themselves or are silent are questions for their author, in
[QUESTIONS_FOR_THE_AUTHOR.md](theories/asymmetric-tensor-fork/docs/QUESTIONS_FOR_THE_AUTHOR.md). The measurements
that would let the board say more are in [docs/DATA_WISHLIST.md](docs/DATA_WISHLIST.md).

## Where to look

| | |
|---|---|
| [index.html](index.html) | the board: the chart, the badges, one row per theory, the claims, every eval against every theory |
| [scoreboard/SCOREBOARD.md](scoreboard/SCOREBOARD.md) | the same standings as text, with how each answer was produced |
| [docs/DATA_WISHLIST.md](docs/DATA_WISHLIST.md), [docs/WISHLIST_alternatives.md](docs/WISHLIST_alternatives.md) | the data that would let the board say more |
| [docs/SCORING.md](docs/SCORING.md) | closeness, tension, probes, description length, eras, cross-sector evals, badges |
| [docs/CLAIMS.md](docs/CLAIMS.md) | what each theory says about what no eval tests |
| [docs/ENGINEERING.md](docs/ENGINEERING.md) | the engineering rows: how the libraries were installed, what each answers, the findings |
| [docs/PARTS.md](docs/PARTS.md) | which module of the status quo belongs to which part |
| [docs/PROTOCOL.md](docs/PROTOCOL.md) | the interface a theory implements |
| [docs/WRITING_AN_EVAL.md](docs/WRITING_AN_EVAL.md), [docs/WRITING_A_THEORY.md](docs/WRITING_A_THEORY.md) | how to add either |
| [docs/PROCESS.md](docs/PROCESS.md) | red–green–refactor and invalidation-driven development |
| [evals/OBSERVABLES.md](evals/OBSERVABLES.md), [evals/ERAS.md](evals/ERAS.md) | the vocabulary shared by evals and theories; the years and sectors of every eval |
| [WHAT_IT_WOULD_TAKE.md](theories/fluid4d/docs/WHAT_IT_WOULD_TAKE.md), [GAPS.md](theories/asymmetric-tensor-fork/docs/GAPS.md), [QUESTIONS_FOR_THE_AUTHOR.md](theories/asymmetric-tensor-fork/docs/QUESTIONS_FOR_THE_AUTHOR.md) | what the two rows built here lack, and the questions only the author of the fork's original can answer |
| [journal/](journal/) | what was tried, in order; the third session is [0008](journal/0008-eras-engineering-and-a-charge-that-runs.md) |
| [redteam/](redteam/), [tests/test_gaming.py](tests/test_gaming.py) | attempts to game the harness; the reviewer's tricks against the description length, kept as tests |
| [review/](review/) | independent reviews: of fairness and of every typed number in the first round ([REPORT.md](review/REPORT.md)); of the second session ([REPORT-2.md](review/REPORT-2.md)); of the third session's evals and the two rows built here ([REPORT-3.md](review/REPORT-3.md)), and of its other rows and the new harness ([REPORT-3b.md](review/REPORT-3b.md)) |

## Requirements

Python 3.12 with numpy, scipy and PyYAML; some evals also need mpmath, pandas, astropy (with
pyerfa) or h5py to build their cases. For the sandbox, a Linux kernel with
Landlock and the `landrun` binary at `tools/landrun` (or `PE_LANDRUN`); without it
theories run unsandboxed and every result is flagged. Large datasets are referenced
under `PE_UPLOADS` (default `~/Uploads`); evals whose data are absent are skipped.

The engineering rows need a second virtual environment, `.venv-eng`, at the root of the repository (about 4 GB, not
tracked; [docs/ENGINEERING.md](docs/ENGINEERING.md) says how it is made). Without it those rows are out of scope with
the reason "library not installed".

    python3 -m unittest discover -s tests     # harness self-checks
    ./pe doctor                               # sandbox, data, evals
    tools/pre_run_sync.sh                     # before every full run: regenerates the lists a new eval makes stale
