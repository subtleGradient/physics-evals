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
    ./pe run -t newton -e 'galaxies/*' --no-probes      # some theories, some evals: cells only, the page is left alone
    ./pe scan                      # numbers a theory carries that equal a number it is scored on
    ./pe skeleton                  # re-ask every Python theory from its code without comments: does it compute from its prose?
    ./pe report --screenshot       # redraw index.html and the pictures from the stored results

The committed [index.html](index.html) and [scoreboard/](scoreboard/) are the last full run. Per-case results go to
`results/`, which is not tracked; `./pe run` regenerates it (about two hours on four cores for the whole board with probes).
A run of some theories or some evals writes cells only; the page is rebuilt by a full run, by `--board` or by `./pe scoreboard`.

## The idea in five lines

1. An **eval** asks: *given these inputs, what is measured?* The theory never sees the answer.
2. A **theory** is any executable that speaks JSON lines over stdin/stdout, run in a sandbox
   that cannot read the data.
3. Scores are **graded** (closeness, 0–100%) and **strict** (χ² verdict), side by side.
4. The harness **measures how answers are produced**: numbers carried in the source,
   numbers fitted at run time, response to perturbed inputs, constants consumed.
5. Two axes, not one number: **how much a theory passes with answers of its own**, and **how much
   it takes to write the theory down** (its description length: the code that runs, borrowed code
   charged in full, and its parameters). Noise passes nothing; a lookup table of the answers is long
   to describe; a theory that passes much and is described briefly stands in the upper left of the
   chart of [index.html](index.html).

## The board

![the top of the page: what this run shows, the rows this repository was built around, one question worked, the chart (passes of a theory's own against its description length), the badges, and the ages of discovery](scoreboard/index.png)

![three cuts of the tables that have one row per theory: the first table (pass number, description length, imported share, ages), the table by sector and pack, and what each theory says where no eval decides](scoreboard/index_packs.png)

![the full board: every eval against every theory, sign and colour by strict verdict, with out of scope drawn dark](scoreboard/index_board.png)

The three pictures ([scoreboard/index.png](scoreboard/index.png), [scoreboard/index_packs.png](scoreboard/index_packs.png),
[scoreboard/index_board.png](scoreboard/index_board.png)) are screenshots of [index.html](index.html), a single
self-contained file in the root of the repository: **open index.html for the live page** (double-click it; it fetches
nothing and stays readable with scripts off). `./pe run` and `./pe report` rewrite it, and `./pe report --screenshot` (or
`tools/screenshot.sh`) redraws the pictures. The second picture shows only the top of each table; the whole page in one picture is
[scoreboard/index_full.png](scoreboard/index_full.png).

**Two quantities are printed, and never mixed.** *N*, the passes of its own of a row (the headline, the chart, the
first table, the cards): its firm passes by its own code that were not known beforehand; for every row other than the
status quo and its parts, only on answers that differ from the status quo's. *Firm passes of any kind* (the cells by
age and by pack): every firm pass, with a bar that says what kind each is: its own, its own and known beforehand, a
constant, or not its own (identical to the status quo's, borrowed, looked up). *Known beforehand*: a pass on a question
that was added by someone who already knew this theory's answer to it; shown, never counted in N. *A constant*: a firm
pass by one constant answer (no effect, zero) that no change of the question moved; it is counted apart for every row,
the status quo included, because many questions are null tests and the fixture `_nothing_happens`, which answers zero
to everything, passes them too. From top to bottom:

- **In one minute**: what is asked, what a firm pass is, what the status quo is, what N is, the pale cell marked "="
  and the dark hatched cell; then links to every section. The words the page uses are one click below (closed by
  default); the passes counted apart (known beforehand, a constant) are explained there.
- **What this run shows**: a few sentences written by hand after the run
  ([scoreboard/FINDINGS.md](scoreboard/FINDINGS.md)). Each shows its first sentence; the rest opens on a click on
  "more". The box is never empty: while the notes on file are of an earlier
  run it prints sentences computed from the board in their place, and says so. Under them: what is new since the run
  recorded at the end of the second session. The time of the run is printed in UTC and in PST.
- **The rows this repository was built around**: one card each for `fluid4d`, `asymmetric-tensor-fork`, the
  collaborator's `asymmetric-tensor` and, beside them, the fixture `_patchwork` (what stapling published theories
  together gets). Each card: firm passes in all, how many are its own, how many are borrowed or identical to the status
  quo's, description length, imported share, unseen share, the counted evals on which it gets a worse verdict than the status
  quo, the passes of its own, its firm passes by age, and links to its own papers. Two sentences under the cards: what
  the Bell tests do to the two rows built here, and what the double slit and the two-photon dip do to a classical
  particle, a classical wave and the status quo. These rows are never folded in a table.
- **One question, worked**: the question of one eval (the perihelion of Mercury), the measurement with its error, and
  four answers with their verdicts (the status quo's first, then Newton's, general relativity's and one other), so
  that a first-time reader sees what a cell of the board is. Beside it, **Add
  your own theory**: where the instructions are, and the one line that starts the smallest theory on the board.
- **One chart**, *Elegance*. Across: the *description length* of a theory, the compressed size of the code that runs, its
  own plus every file it borrows from another theory in full, plus its parameters. Up: N. A theory that incorporates
  another mostly as it is pays for all of the borrowed code and is credited with none of the borrowed answers, so it
  lands at the bottom right, next to the fixture `_patchwork`, which does exactly that with no idea behind it. The
  status quo and its parts are hollow and counted in full: a part is the status quo restricted to one of the theories it
  is made of, so its answers are the status quo's by construction. The y axis is scaled to the theories. The lookup
  table `_oracle` is drawn at its N (its other passes count as looked up). A fixture or an off-the-shelf code that
  would stand above the axis or on the frontier line is not drawn: it is a note at the top edge with its number, and
  so is the fixture `_nothing_happens`. The rows at zero are one grey bar, and a line under the axis counts them. A
  name is written only beside its own mark, and only where it collides with nothing. The rows this repository was
  built around and `_patchwork` have a ring around their mark and are always named. Under the chart, in words: **Beyond the status quo**, which theories pass something the
  status quo does not, and on which question.
- **Badges**, light-hearted, each a sort of the table by the one-line rule printed under it. A row built in this
  repository cannot win one marked "published rows only". A badge that reads stances is awarded among the theories that
  have stated them, and says how many have not.
- **By age of discovery**: one row per age (Newton to 1800, electricity 1800–1895, Einstein 1895–1930, nuclear
  1930–1975, modern 1975 on); one column for the status quo, for each of its parts that answers anything, for Newton,
  and for the three other theories with the most passes of their own (named above the table with their N). Each cell: the firm passes of any kind out of the counted
  evals of that age, and a stacked bar that says what kind they are and what became of the rest: passes of its own,
  its own and known beforehand, a constant where a constant passes, identical to the status quo's or borrowed or looked
  up, answered and no pass, out of scope. A row that does not answer is dark, not red.
- **One row per theory**, twice. First: *N + S* in two colours (its own, and its own known beforehand) with one small
  grey line for the firm passes that are not its own; *areas of physics*, a strip of small squares, one per area (green:
  a pass of its own there; blue-grey: only known beforehand; pale: passes, none its own; red: answers and passes
  nothing; dark: out of scope): a unified theory would be green in every square, a stapled one pale in every square;
  the description length; *imported*, the share of the row that is someone else's (from the trace of the lines that ran
  for its passing answers, else from the description length), with the tag *mostly imported* after the name of a row
  that ran borrowed files and more than half of whose code is another row's (borrowed files, plus its own lines that ran
  only for another row's answers), and the tag *all answers = status quo* after the name of
  a row whose every counted answer is the status quo's; the unseen share of the cosmic energy budget that the theory's manifest invokes; the firm passes by age
  of discovery with the same stacked bars; and how many of its answers are identical to the status quo's or get a
  better or a worse verdict. Under the table one computed sentence says whether any theory other than the status quo
  and its parts is green in two areas, and whether any theory has passes of its own in two areas that run through the
  same lines of its code. Second, in a block that can be closed: by sector and pack, in the same order of rows: in each
  pack cell the firm passes of any kind, the same stacked bar, the closeness of the pack, and the tally of the evals
  that are shown but not counted. Order: the status quo, its parts, the theories with a firm pass of their own that the
  status quo lacks, the other theories from the literature by N (ties by name), then the rows built in this repository
  next to the fixtures they are to be read against. In each block the rows with N = 0 are folded behind one line that
  counts them; a click on it opens them (no script needed), and nothing is left out.
- **What each theory says where nothing here decides**: the unseen share of the cosmic energy, faster-than-light
  signals, the number of dimensions, entanglement, determinism, dark matter, singularities, quantum gravity, in the
  words of each row's manifest. Not scored. The rows this repository was built around stand right after the status
  quo and its parts, marked ★. A long answer is cut in its cell and opens in full on a click.
- **The full board**, every eval against every theory. The large sign and the colour of a cell are the strict verdict:
  ✓ on green a firm PASS, ✓? on yellow-green a marginal pass, ~ on amber a tension, ✗ on red a FAIL. The small number is
  the closeness in percent; it is not the verdict (an answer can be 98% close and still fail, when the measurement is
  more precise than the answer). A paler cell marked "=" is not the theory's own answer (identical to the status quo's,
  or borrowed from another theory): it shows consistency and cannot favour the theory. A magenta corner marks a cell
  where a measured value of the eval was found in the theory's files; a blue corner one whose answer the eval's author
  knew, or that was changed after its score was seen. Each eval carries the tag of its age of discovery. The columns
  of the rows this repository was built around stand right after the parts of the status quo, marked ★. The packs in
  which every theory fails (atoms, nuclei) say why in a line under their heading.

A dark hatched cell is **out of scope**: the theory gives no answer there, and the cell scores zero. A theory that covers one
corner of physics is shown as covering one corner. On the live page the header rows, the names and the status quo's
column stay in place while scrolling, each cell has a tooltip with χ²/dof, σ and the flags on how the answer was produced,
and switches that need no script reduce the columns to the headline theories, hide the evals that are not counted,
group the board by age instead of by pack, or show one pack alone without the theories that answer nothing in it.
[scoreboard/SCOREBOARD.md](scoreboard/SCOREBOARD.md) has the same numbers as text.

## What is on it

- **Evals** in eleven counted packs and three previews. Gravitation: the static gravity of one body; gravity that
  moves (waves, binary pulsars, preferred frames); the null tests that kill medium theories (isotropy, time dilation,
  dispersion, free fall); mechanics from Kepler to Jupiter's figure. The cosmos: supernovae, BAO, the CMB acoustic
  scale, the distance ladder, time dilation; rotation curves and lensing of galaxies. Quantum: atoms from hydrogen to
  sodium; the Bell tests, GHZ, the double slit, Stern–Gerlach, the photoelectric effect, Millikan's drops.
  Electromagnetism: Fizeau, Sagnac, Barnett, Faraday rotation, cathode rays. Nuclei and particles: masses, radii,
  gamma lines, alpha decay; the muon's anomaly, jets and colour factors, the W and Higgs masses. Previews (fewer than
  three counted evals): heat, ordinary matter, devices. Every eval carries the **age** of the physics it first
  decided, from Newton's to the modern.
- **The status quo and its parts.** `status-quo` is a patchwork: general relativity, ΛCDM, the Standard Model, fits
  for the strong interaction. Each part is also a row of its own (`general-relativity`, `lambda-cdm`,
  `standard-model`, `classical-electrodynamics`, `quantum-theory`, `strong-phenomenology`, `thermodynamics` and
  others), so that the page shows which part earns which cells and where each is out of scope.
- **Famous failures** that calibrate the suite: Newton, rigid and dragged ethers, Nordström's scalar gravity,
  Einstein–de Sitter, tired light, Bohr, Wien's and the Rayleigh–Jeans radiation laws, a classical wave and a
  classical particle for light, local hidden variables, a continuous electric charge, the quark model without colour,
  a gluon without colour charge, minimal SU(5).
- **Theories from the literature**, each scored on what it predicts for these evals and out of scope elsewhere: MOND,
  TeVeS and its successors, emergent gravity, superfluid dark matter, Einstein-aether, Brans–Dicke, Horndeski and
  Hořava gravity, extra dimensions, a Chaplygin gas, R_h = ct, timescape, conformal gravity, w0wa dark energy,
  Starobinsky inflation, string theory and the swampland, loop quantum gravity, asymptotic safety, causal sets,
  noncommutative geometry, supersymmetry, pilot waves, superdeterminism, objective collapse, and a shelf of
  outsiders (quantized inertia, a static plasma cosmology, Wolfram's model, geometric unity, hydrinos and more) with
  what each says and what, if anything, here tests it.
- **The continuum models**: a minimal extraction of the Asymmetric Metric-Tensor model with permalinks to its
  manuscripts, untouched since the first session; `asymmetric-tensor-fork`, a fork of it made here and not endorsed
  by its author, with its [ledger](theories/asymmetric-tensor-fork/LEDGER.md), [roadmap](theories/asymmetric-tensor-fork/ROADMAP.md)
  and [stress test](theories/asymmetric-tensor-fork/STRESS_TEST.md); and `fluid4d`, built here by invalidation, with its
  [knobs](theories/fluid4d/docs/KNOBS.md) removed one at a time and its failed drafts kept on the board.
- **Off-the-shelf codes** run as they ship (`lib-*`): astropy, CAMB, REBOUND, PySCF, CoolProp, four game engines and
  others: what an engineer can already compute, not a theory ([docs/ENGINEERING_CODES.md](docs/ENGINEERING_CODES.md)).
- **Fixtures**: `_noise` (the floor of every eval), `_oracle` (a lookup table of the answers), `_nothing_happens`
  (answers zero to everything, and passes the null tests), `_patchwork` (other theories' answers stapled together
  with no idea behind them: where a union lands), and the entries built to fool the scoring (`theories/_cheat_*`,
  [redteam/](redteam/)).

## What the board says about unification

No row is unified. Each row carries a strip of squares, one per area of physics, green where it has a pass of its
own: the status quo is green in three areas of five and is a patchwork by construction; each of its parts covers one
or two; no other theory is green in two. The two continuum rows built here answer the most and own the least:
`fluid4d`, with its knobs removed, is general relativity and ΛCDM read as one medium, plus the failures of a local
classical medium on the Bell tests; the fork's one idea of its own in galaxies, a tie between the galactic acceleration
scale and the Hubble radius, gives it MOND's passes and fails the two tests of the same law near home, and its one
counted pass of its own is a distance ladder its number was fitted to. The fixture `_patchwork`, which staples
published theories together with no idea, has more firm passes than either and none of its own.

The page charges a theory for everything it runs (its description length, borrowed code in full) and credits it only
with passes of its own, so a row that imports moves right and gains no height. What it cannot do is reward
unification, because no eval on the board needs two areas of physics in one calculation and no row has passes of its
own in two areas through the same code. The first slot for such an eval exists without data:
`cross/white-dwarf-mass-radius` (degenerate electrons and gravity in one integration); the measurements that would
let the board tell a unified theory from a stapled one are the first section of
[docs/DATA_WISHLIST.md](docs/DATA_WISHLIST.md). The measures themselves were attacked the night they were built and
can still be fooled by a row built to fool them ([docs/SCORING.md](docs/SCORING.md), section 4;
[journal/0008](journal/0008-ages-entanglement-codes-and-what-a-complexity-score-can-punish.md)).

## Where to look

| | |
|---|---|
| [index.html](index.html) | the board: what the run shows, the rows this repository was built around, one chart (passes of its own against description length), the ages of discovery, one row per theory, what each theory says where nothing decides, every eval against every theory |
| [scoreboard/FINDINGS.md](scoreboard/FINDINGS.md), [scoreboard/SCOREBOARD.md](scoreboard/SCOREBOARD.md) | what the last run shows, in sentences; the same standings as text, with how each answer was produced |
| [journal/](journal/) | what was tried, in order; [0008](journal/0008-ages-entanglement-codes-and-what-a-complexity-score-can-punish.md) is the third session |
| [review/](review/), [redteam/](redteam/) | independent reviews of each session (the third: [evals](review/REPORT-3-evals.md), [theories, scoring and the page](review/REPORT-3-theories.md)); entries built to fool the harness and what each taught |
| [docs/SCORING.md](docs/SCORING.md) | closeness, tension, probes, and the measures of the third session with what each cannot do |
| [docs/PROCESS.md](docs/PROCESS.md) | red–green–refactor, invalidation-driven development, and the rules each review added |
| [docs/PROTOCOL.md](docs/PROTOCOL.md), [docs/WRITING_AN_EVAL.md](docs/WRITING_AN_EVAL.md), [docs/WRITING_A_THEORY.md](docs/WRITING_A_THEORY.md) | the interface a theory implements; how to add an eval or a theory |
| [docs/ENGINEERING_CODES.md](docs/ENGINEERING_CODES.md) | off-the-shelf codes as rows: how they are installed, granted and charged |
| [docs/DATA_WISHLIST.md](docs/DATA_WISHLIST.md), [docs/UPLOADS_COVERAGE.md](docs/UPLOADS_COVERAGE.md), [docs/WISHLIST_alternatives.md](docs/WISHLIST_alternatives.md) | the data that would let the board say more; what each upload folder was used for and what in it was not opened |
| [evals/OBSERVABLES.md](evals/OBSERVABLES.md) | the vocabulary shared by evals and theories |

## Requirements

Python 3.12 with the packages in [requirements.txt](requirements.txt) (numpy, scipy and PyYAML for the
harness; mpmath, pandas, astropy with pyerfa, h5py to build some evals' cases; matplotlib for the pictures). For
the sandbox, a Linux kernel with Landlock and the `landrun` binary (a small Go program; not tracked here) at
`tools/landrun`, or named by `PE_LANDRUN`, or among the uploads; without it theories run unsandboxed and every
result is flagged. The rows named `lib-*` run off-the-shelf codes that are installed apart, under `.libraries/`
([docs/ENGINEERING_CODES.md](docs/ENGINEERING_CODES.md) has the one command per code); where a code is not
installed its row says so and is out of scope. Large datasets are referenced
under `PE_UPLOADS` (default `~/Uploads`); evals whose data are absent are skipped.

    python3 -m unittest discover -s tests     # harness self-checks
    ./pe doctor                               # sandbox, data, evals
