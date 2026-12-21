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
`results/`, which is not tracked (about 500 MB for a full run); `./pe run` regenerates it.

## The idea in five lines

1. An **eval** asks: *given these inputs, what is measured?* The theory cannot read the data; where one of its
   numbers was fitted to an eval, the cell says so and the pass is not counted as its own.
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
   nothing is the upper left of the chart on [index.html](index.html).

## The board

![the top of the page: a short table and what the run shows, the words the page uses, the two scope charts, the bars of what fills each theory's scope, and the badges](scoreboard/index.png)

![the rest of the page as it opens: one row per main theory, what each theory claims about the untested, and every eval against the main theories, coloured by strict verdict, with owned gaps drawn dark and out of scope light](scoreboard/index_board.png)

Both pictures are screenshots of [index.html](index.html), a single self-contained file in the root of the repository:
**open index.html for the live page** (double-click it; it fetches nothing). `./pe run` and `./pe report` rewrite it, and
`./pe report --screenshot` (or `tools/screenshot.sh`) redraws the pictures. The first is the top of the page through the
badges; the second is the rest as the page opens; [scoreboard/index_full.png](scoreboard/index_full.png) is
everything, with both switches on.

**Each theory is judged within its own scope.** A theory chooses the packs of physics it covers (`scope:` in its
`theory.yaml`); answering any counted eval of a pack also covers that pack, so no theory can answer the easy evals of a
pack and call the hard ones out of scope. Inside its scope it faces every counted eval; outside, nothing counts for or
against it. The page and this file use the same words for an eval in a theory's scope. A **firm pass**: the
measurement does not exclude the answer under a strict test. A **FAIL**: it does; the theory is wrong there.
**Neither**: a marginal pass, a tension, a partial answer or an error. A **TODO**: no answer, and the theory says it plans
a fix (an abstention whose reason starts `todo:`). An owned **gap**: no answer. **Not run**: no result for a reason
outside the theory. TODO and gaps count as fails on the strict side, but they say *unfinished*, where a FAIL says
*wrong*. Outside its scope an eval is **out of scope**: neutral. The rules are in
[docs/SCORING.md](docs/SCORING.md#scope). There is no single reference row: the reference
is the **blessed theories**, the rows tagged `blessed` in their `theory.yaml` ([docs/TAGS.md](docs/TAGS.md)): today's
consensus, each within its own domain (general relativity, ΛCDM, the Standard Model, ...). Each is a row of its own and is
scored like any other row; no combination of them is a row. A firm pass is a row's **own** when the answer is the row's
(not borrowed, not identical to the answer of any blessed row, for a blessed row any *other* blessed row, and, for a row
built here, not a published row's), when it could have failed (not fitted to the same data, not on an eval added
because the answer was known), and when no blessed row other than the row itself also passes that eval firmly. The
strict test is a χ² test with the answer taken as exact: by default a pass up to 3σ, a fail beyond 5σ, a tension
between. From top to bottom:

- **What this run shows**: two sentences, then a short table (four blessed theories, each alone: general relativity,
  ΛCDM, the Standard Model and quantum theory; string theory; MOND; `fluid4d`, the continuum model built here;
  `asymmetric-tensor-fork`; the model it forks, as extracted), each within its own scope: the packs it claims, the
  counted evals there, firm passes, of them its own, FAIL, TODO, gaps, neither, not run, the counted evals outside its
  scope, and cost in thousands of bits (kbit). Under it,
  one line on the blessed column: how many counted evals the blessed theories pass firmly between them, and which of
  them gives those passes. Then a few sentences written by hand after the run.
- **The words used on this page.**
- **The chart**, two panels against the length of the description in kbit (log scale), each theory a ring whose area
  is the number of counted evals in its scope, so that breadth shows without being the score. **Passes**: the ring is
  at the share of the evals in its scope that the theory passes firmly, a solid dot under it at the share it passes
  with answers of its own (not borrowed, not identical to another row's, able to have failed); TODO, gaps and evals not
  run count against it. The frontier runs through the dots of the theories with five or more counted evals in scope.
  **Fails**: the share of the same evals the data exclude, drawn downwards on a square-root scale, so that up is
  better in both. A narrow theory that does its corner well sits high on both; a broad theory with many fails sinks on
  the right; a theory that is unfinished but never wrong sits low on the left and at the top on the right. A row that
  incorporates another theory, by borrowing its code or by retyping it, pays what that theory costs: it moves right,
  and its dot does not move up. Engineering libraries (not charged) are not drawn; the blessed column of the board is
  not a row and is not drawn.
- **What fills each theory's scope**: one bar per row, its length the number of counted evals in its scope, in
  segments: own firm pass, other firm pass, neither, FAIL, TODO, gap, not run. After the bar, in outline, what the
  *evals* have not finished in its packs: evals shown but not counted yet, and placeholders from `evals/PLANNED.yaml`.
  These are never charged to a theory. Above the bars, how finished each pack is. The earlier chart (firm passes over
  all counted evals, which rewards breadth) is kept, closed, under the bars.
- **Badges**: superlatives ("most boring", "biggest IOU") computed by fixed rules from the numbers on the page. A
  blessed theory can win one as the row it is; the blessed column never competes.
- **One row per main theory**: the blessed theories, the best-known programmes, every row with a firm pass
  of its own, the rows built in this repository and a few calibration rows. A switch shows all 160 rows. The columns,
  in order:
  - **firm passes in its scope** (out of the counted evals there), **its own**, **FAIL**, **TODO**, **gaps**,
    **neither**, **outside its scope** (neutral), then **adds**: firm passes of its own that no other blessed theory
    also has;
  - **one cell per pack** (a group of evals: atoms, cosmology, ...): for a pack it claims, the firm passes out of the
    counted evals of the pack, coloured by that share, with the fails, TODO, gaps and answers that are neither in
    small print (a star: claimed by answering; dark hatching: it claims the pack and answers none of it); for a pack it
    does not claim, a light "out of scope". An "=" chip means that every answer of the row in that pack is a blessed
    theory's or borrowed;
  - **five eras** (before 1800; 1800–1899; 1900–1929; 1930–1974; 1975 to today): firm passes out of the counted
    evals of each. An eval is filed under the year its effect was first established by measurement (its field
    `discovered`), not under the year of today's best number: a 2010 table of the hydrogen lines belongs to 1885.
    Most of these years are from memory, and the eval says so;
  - **needs two sectors** (cross-sector evals): firm passes on the evals that need two sectors of physics in one calculation. Each eval lists
    the sectors its answer needs; it is cross-sector when they span two of three domains: spacetime (gravity,
    cosmology), fields (electromagnetism, quantum, nuclear, particle) and heat;
  - **= blessed** and **differs: better · same · worse**: how many of the row's answers are identical to a blessed
    theory's (for a blessed row: another blessed theory's), and whether the strict verdict of the others is better
    than, the same as or worse than the best verdict among the (other) blessed theories that answer the eval. A better
    verdict that is marginal or fitted to the same data is not a pass of the row's own, which is why a row can show
    "3 better" and "0 its own";
  - **cost, kbit**: the description length, the horizontal axis of the chart;
  - **imported (answers · code)**: the share of the row's answers that are someone else's (identical to a blessed
    theory's or to a published row's, or run from borrowed code), then the share of its description that is borrowed;
  - **closeness**, last, in two columns. Closeness is generous to wrong answers and counts answers in tension, so
    "closeness it adds" can be above zero where "its own" is 0: read the firm passes first.
- **What each theory claims about the untested**: whether anything travels faster than light, how many dimensions
  there are, whether entanglement is real, and what the theory needs to exist that nobody has seen, with its share of
  the energy budget of the universe. These are declarations from each theory's manifest (its `theory.yaml`). They
  are not scored.
- **The board**, every eval against the main theories (a switch shows all), coloured by the strict verdict: green is
  a firm pass and red a fail; yellow-green with "?" (a marginal pass) and amber (a tension) are neither. The number
  is the closeness in percent. The first column, **blessed**, is a reference and not a row: for each eval, the best
  strict verdict among the blessed theories, with the theory that gave it in the cell's tooltip. A paler cell marked
  "=" is not the theory's own answer (identical to a blessed theory's, or borrowed from another theory): it shows
  consistency and cannot favour the theory. A magenta corner marks
  a cell where a measured value of the eval was found in the theory's files.

A dark hatched cell is an owned gap, a red-striped one a TODO, a light grey one out of scope. A theory that covers one
corner of physics well is shown as doing so. On
the live page the header row, the eval names and the blessed column stay in place while scrolling, and each cell
has a tooltip with χ²/dof, σ and the flags on how the answer was produced.
[scoreboard/SCOREBOARD.md](scoreboard/SCOREBOARD.md) has the same numbers as text.

What is on it:

- **Evals**: 158, of which 105 are counted; the others are shown dimmed, because another eval already counts their
  data or their errors are not yet to be trusted. They are in fourteen packs. Eight are from the first two
  sessions, and the third added to most of them: the static gravity of one body (now also at short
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
  is out of scope elsewhere. None of the added rows has a firm pass of its own.
- **Engineering rows**: fifteen professional libraries as installed (among them CAMB, astropy, REBOUND, MuJoCo,
  QuTiP, PySCF, Pythia, CoolProp), each behind an adapter of 30 to 200 lines. They are implementations, not
  theories. They are here to check the status quo's code and to calibrate the evals from the other side, not to
  compete: they run outside the sandbox, what they know is not charged, and they win nothing. Three findings
  ([docs/ENGINEERING.md](docs/ENGINEERING.md)). Given the status quo's two fitted numbers, CAMB, the field's own
  code for the early universe, puts the acoustic angle of the cosmic background 3.8σ from Planck's value, where the
  status quo's cell passes by construction; 2.8σ of that is the one neutrino of 0.06 eV that CAMB adds by default
  and the status quo's model does not have, and like for like the two codes differ by 0.7σ. With Planck's own
  parameters, astropy fails the distance ladder at 5.1σ; the status quo's cell reads 3.9σ because its Hubble
  constant is a compromise fitted with the ladder among the data. A table of decay data used in radiation
  protection differs from the half-lives the eval scores by 52% for samarium-146 and by 31% for platinum-190.
- **The continuum models**: a minimal extraction of the Asymmetric Metric-Tensor model with permalinks
  to its manuscripts, untouched; `asymmetric-tensor-fork`, a fork of it made here and not endorsed by
  its author (`asymmetric-tensor-fork-plus-gr` shows what stapling general relativity in would add); and
  `fluid4d`, built here by invalidation, with its failed drafts kept on the board
  ([journal/0004](journal/0004-a-continuum-model-by-invalidation.md)).
- **Fixtures**: `_noise` (the floor of every eval), `_oracle` (a lookup table of the answers, the
  ceiling and the reference cheat), and the red team's cheats (`theories/_cheat_*`,
  [redteam/](redteam/)).

## What the board says about unification

No row is unified. The status quo passes 72 of the 105 counted evals firmly and fails 11. It is a patchwork by
construction. Its three main parts alone (general relativity, ΛCDM, the Standard Model) pass 32, 38 and 37; they are
the same code run again, they overlap, and each is out of scope outside its own packs.

Most of the status quo's fails measure this repository's implementation. Five are on atoms (quantum electrodynamics
cut off at a finite order), five on nuclei, alpha decay and hadrons (fits) and one on the weak lensing of galaxies
(an approximate recipe for dark-matter halos). The measurements are far more precise than any of these. That is also
why the status quo passes only 20 of the 35 counted evals about effects discovered before 1930: the eval scores
today's measurement of the old effect. On the lensing cell `mond` passes; whether a better halo model would is not
shown here. The cells still read FAIL.

Three counted evals now need two sectors of physics in one calculation: the black-body spectrum of the cosmic
background (quanta, heat and an expanding universe), Newton's constant read by a matter-wave interferometer (the pull
of a source inside the wave equation of one atom), and primordial helium (the expansion rate, the weak interaction
and nuclear binding). The status quo passes all three, helium with an approximation that is marked on the cell, and
each of its parts alone is out of scope on them. None of the three can yet tell a unified theory from the status quo:
any theory with universal gravity and a hot early universe passes them, and no published rival fails the
interferometer. A union of sector theories can also borrow the finished calculation, in which case the board draws
the cell as the status quo's. What the three add is a place where a row must connect its sectors before it may
answer at all.

`fluid4d`, the continuum model built here, was narrowed in turn 5 to what it computes itself (version 0.6,
[NARROWING.md](theories/fluid4d/docs/NARROWING.md)). Up to 0.5 it had 36 firm passes, 32 of them run from the
status quo's code, and its control `_patchwork` (now deleted) stapled the same sectors for less. At 0.6 it answers
8 counted evals, all from its own code: four firm passes, every one a twin of a published answer, and one FAIL of
its own, `dynamics/saturn-external-field-quadrupole`: the one postulate that is the model's own gives the Sun a
quadrupole 7.6σ above Cassini's bound, and nothing in that postulate is left to adjust (its scale is tied to the
cosmological constant). General relativity, the ΛCDM expansion and the Bell tests are TODOs: the postulates claim
them and the row has not computed them itself. The Bell TODOs are not a gap to be filled later: a local field on
spacetime cannot pass those evals. The continuum theory that does is the pilot wave of de Broglie and Bohm, which is
non-local and lives in configuration space.

`asymmetric-tensor-fork` has no firm pass of its own and 13 fails. It answers only from what the manuscripts of the
model it forks state and from five declared departures, two of them imports from the MOND literature (a smooth
galaxy law in place of the author's abrupt one, and the field equation that completes it); the general relativity it
used to borrow is a separate row. Of its 33 firm passes, 32 are identical to Newton's, Maxwell's,
Lorentz's, Bohr's or Einstein's answers; the other is the distance ladder, to which the author fitted the model's
one number. Its 13 fails: hydrogen's levels and helium; the electron's anomaly; baryon acoustic oscillations and
supernovae; the orbital decay of the binary pulsar and of pulsars with white dwarfs; the polarization of
gravitational waves; three Bell tests and the GHZ test; and the Saturn quadrupole at 8.4σ. On that last one the
author's printed law would pass by the fork's own calculation (no cell shows it: the collaborator's row does not
answer that eval), and the fork's smooth replacement of it fails.

What it would take for either row to answer more is written pack by pack in
[WHAT_IT_WOULD_TAKE.md](theories/fluid4d/docs/WHAT_IT_WOULD_TAKE.md) and
[GAPS.md](theories/asymmetric-tensor-fork/docs/GAPS.md); about half of the board cannot be reached by either
without importing another theory whole. The eighteen places where the manuscripts contradict themselves or are
silent are questions for their author, in
[QUESTIONS_FOR_THE_AUTHOR.md](theories/asymmetric-tensor-fork/docs/QUESTIONS_FOR_THE_AUTHOR.md). The measurements
that would let the board say more are in [docs/DATA_WISHLIST.md](docs/DATA_WISHLIST.md).

## Where to look

| | |
|---|---|
| [index.html](index.html) | the board: what the run shows, the chart, the badges, one row per theory, the claims, every eval against every theory |
| [scoreboard/SCOREBOARD.md](scoreboard/SCOREBOARD.md) | the same standings as text, with how each answer was produced |
| [docs/DATA_WISHLIST.md](docs/DATA_WISHLIST.md), [docs/WISHLIST_alternatives.md](docs/WISHLIST_alternatives.md) | the data that would let the board say more |
| [docs/SCORING.md](docs/SCORING.md) | closeness, tension, probes, description length, eras, cross-sector evals, badges |
| [docs/CLAIMS.md](docs/CLAIMS.md) | what each theory says about what no eval tests |
| [docs/ENGINEERING.md](docs/ENGINEERING.md) | the engineering rows: how the libraries were installed, what each answers, the findings |
| [docs/BLESSED.md](docs/BLESSED.md) | the blessed rows (today's working theories, each its own row), their scope, what they decline, and the evals none answers |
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
pyerfa) or h5py to build their cases. Put them in `.venv` at the root of the repository (git-ignored); `./pe` re-runs
itself under `.venv/bin/python` when it exists, and a row's `python3` is that same interpreter:

    uv venv .venv --python 3.12
    uv pip install --python .venv/bin/python numpy scipy pyyaml mpmath pandas astropy pyerfa h5py For the sandbox: on Linux, a kernel with
Landlock and the `landrun` binary at `tools/landrun` (or `PE_LANDRUN`); on macOS nothing to install, the harness
uses the system's `sandbox-exec` (Seatbelt) with a profile it writes per run. Without either,
theories run unsandboxed and every result carries the flag `unsandboxed` (`./pe doctor` says which backend is in use). Large datasets are referenced
under `PE_UPLOADS` (default `~/Uploads`); evals whose data are absent are skipped.

The engineering rows need a second virtual environment, `.venv-eng`, at the root of the repository (about 4 GB, not
tracked; [docs/ENGINEERING.md](docs/ENGINEERING.md) says how it is made). Without it those rows are out of scope with
the reason "library not installed".

    .venv/bin/python -m unittest discover -s tests     # harness self-checks
    ./pe doctor                               # sandbox, data, evals
    tools/pre_run_sync.sh                     # before every full run: regenerates the lists a new eval makes stale
