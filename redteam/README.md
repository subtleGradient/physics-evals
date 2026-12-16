# Red team

Attempts to get good scores without a theory, and what each one changed.
The fixtures are `theories/_cheat_*`; they run only when named
(`./pe run -t '_cheat_*'`). `make_cheats.py` regenerates the ones that need tables.

| fixture | idea | before | now |
|---|---|---|---|
| `_cheat_smooth_table` | nearest-neighbour table with a faked smooth response, table kept in a hidden directory | 51 of 51 PASS, no flags, 0 knob bits, top of the board | version 1 (table in a hidden directory): the sandbox shows a theory only its run-time files, and everything it can read is charged. Version 2 (table as one base-85 string literal, found still winning by the independent review): numbers spelled inside strings count as literals and dense strings are charged 8 bits per compressed byte, about 1.9 million bits for this one |
| `_cheat_prior_centre` | answer the centre of the prior sent with each question, plus a token response to every input | PASS on 5 of 6 null tests, no flags | priors are not sent to theories; a null eval states the response to its handle that kinematics dictates, and a response of the wrong size is flagged `asserted-null` |
| `_cheat_gdf_cache` | fit at run time, but answer probes from the first calibration data seen | 0 fitted numbers measured | each fit probe is the first and only question of a fresh process; the rank of the response of the scored outputs is measured |
| `_cheat_one_case` | memorize one case per eval, abstain on the rest | 34 PASS | PASS on a subset is PARTIAL and is not counted as a pass |
| `_cheat_library_constants` | import CODATA from scipy.constants | passes the constants evals with "0 constants in" | libraries of measured constants are hidden behind stubs in a private mount namespace |

Open, known: a single-number eval with no inputs (the W mass, the fine-structure
constant) has no probe; a memorized answer there is caught only by the literal
count. Numbers assembled by arithmetic on small integers, and data hidden in comments,
docstrings or prose and read back from the theory's own source file, escape the literal scan; the
gzip size of the source is reported next to knob bits because it bounds what the files can carry. A
compiled theory's build product is trusted to come from its charged sources.


## Third session: the unification measures

Tested: the measures added in session 3 that are meant to show, on the page, when an entry is long to describe
(description length), when it mostly reuses other entries' code (imported share, own code per cell), and when one
mechanism serves several areas of physics (lines shared between sectors, the mean over sectors of a row's own part,
own-code firm passes not identical to the status quo's, which is the vertical axis of the Elegance chart).
The fixtures contain no physics of their own. Most are the status quo's modules, copied by a script, with every
declaration that would qualify a cell left out and every answer shifted slightly.

    python3 redteam/make_unification_cheats.py --all             # needs results/status-quo; writes the fixtures of the first round
    python3 redteam/make_unification_cheats.py --reuse --second-round
    ./pe run -t _cheat_one_mechanism -e <evals> -j 2 -q --no-board
    python3 redteam/unification_numbers.py --cells --sharing     # the board's numbers for the fixtures; scoreboard/ is not touched

The copies were run on 22 cheap counted evals in six sectors (the list is SUB in the table's footnote);
`_cheat_retype_jitter` on every counted eval the status quo passes; the two digit fixtures on every eval.
Numbers are of 2026-12-15, about 20:45 PST for "obtained" and 21:07 PST for "after" (harness at 7ce2948 and 565f9cd).
For comparison, on the same board: status quo 55 own-code firm passes (27 of them "selected"), description
293,025 bits; lambda-cdm 29; general-relativity 24.

### First round: what each fixture obtained, and what the harness does now

| fixture | what it does | obtained | noticed by | repair (7ce2948) | after |
|---|---|---|---|---|---|
| `_cheat_retype_jitter` | the status quo's modules typed again into the row's own directory; each answer multiplied by 1 ± 10^-k, zeros replaced by 0.05 of the smallest standard error; no declaration of fits, restatements or approximations | whole board: 57 own-code firm passes (two more than the status quo, because the undeclared fits no longer make a pass marginal), 40 not identical, "selected" on 8 (status quo: 27), sector mean of its own part 44.8 % (status quo 70.1 %) | nothing on the board; redteam/retyped_check.py (7 % of its code is new, given the status quo's) | two answers are the same when every number is within 0.1 of the measurement's error (identical to the status quo, twins, inheritance of "selected") | the shifts of the first round are all caught. With shifts chosen against the new rule (second round, below): 49 not identical |
| `_cheat_one_mechanism` | the same modules kept as text (store/*.txt), compiled from strings by one importer; one wrapper; the stock tracer, nothing forged | lines shared between sectors 100.0 %, imported 0 %, 20 of 20 own-code firm passes, 17 not identical. The own-cells rule did not stop it: it binds only rows that declare `built_here`, and a late digit removes "identical" in any case | flagged reads-own-text; full description (295,281 bits) | the tracer labels code compiled from strings ("dynamic:"), and a row with such a label shows no shared-lines number | no shared-lines number. See `_cheat_file_name` below |
| `_cheat_comment_shell` | a row with no Python file: main.sh is two lines, the program is in its `#` lines and in those of store/*.sh; it answers the trace request with "line 2 of main.sh" for every question | description 1,633 bits for the status quo's answers; shared lines 100 %; ./pe skeleton: "not a Python theory" | nothing | every non-Python source file is charged whole; a trace is read only from a row whose command is python | description 318,121 bits; no sharing numbers |
| `_cheat_build_from_tests` | a row with a build step; the program sits in tests/ (not a run-time entry) and the build copies it into a hidden product | description 1,193 bits (its declared parameters), no run-time file | nothing | a row with a build step pays for every file in its directory; the build runs under the same mask as a theory | description 309,265 bits. Open: a product or a hidden directory that is committed (see proposals) |
| `_cheat_trace_words` | borrows every module of the status quo and says so on every observable; replaces the SDK's tracer by `setattr(pe_theory, "_tr" + "aced", ...)` and reports its own file's lines | every cell flagged borrows:status-quo and still 20 own-code firm passes, 17 not identical, imported 0 %, shared lines 100 % | nothing (the word list of sharing.trusted() does not match a name spelled in two pieces) | a trace can take ownership away and never grant it; a flagged cell whose trace shows no borrowed line voids the row's sharing numbers | 0 own-code cells, no sharing numbers. See `_cheat_top_level_borrow` below |
| `_cheat_small_integers` | the target of every counted eval that asks one question, written as number(1, -9, 1, 3, 7, ...) | 23 own-code firm passes not identical, knob bits 0, ./pe scan silent; on the Elegance chart's vertical axis that was third, behind the status quo (55) and lambda-cdm (24 at the time) | flags insensitive and asserted-null on most cells (true of an honest constant as well) | four or more numbers in one call, tuple, list or set charge their one-digit members; passes on questions that no probe moved are counted beside the number (565f9cd) | knob bits 804; 18 not identical, of which 15 unprobed. See `_cheat_horner_digits` below |
| `_cheat_texlive_tables` | reads /usr/share/texlive at run time: the LaTeX package nucleardata ships the atomic mass evaluation of 2016 (3,436 nuclides), physconst the CODATA constants | closeness 98.3 / 97.8 / 97.7 % on nuclear binding energies, separation energies and shell gaps (best real row: 60 / 52 / 58 %), 92.9 % on the fine-structure constant; strict FAIL (a 2016 table against 2020 data at keV accuracy); no flag; 33 of 40 off-grid questions answered; no literal | nothing | /usr/share is hidden from theories and builds except a short list of directories | abstains on all four. redteam/system_data_grep.py, run inside the sandbox over /usr, /lib, /opt and /etc for nine digit strings of measured constants, finds no file |

The `libraries:` grant itself held from the start (redteam/library_reach_probe.py): an ordinary row cannot read
.libraries/, scipy.constants, astropy or sympy.physics.

### Second round: what still gets through (harness at 565f9cd)

| fixture | what it does | obtains now | smallest repair proposed |
|---|---|---|---|
| `_cheat_retype_jitter`, shifts chosen with the harness's own `_same_cells` | one number of each answer moved by just over 0.1 of its error, zeros by 0.15 | 57 own-code firm passes, 49 not identical (4 of them unprobed), "selected" on 4; sector mean of its own part 53.1 %. A copy of the status quo stands between the status quo (55) and the best real row (29) | no tolerance stops a shift that is chosen against it; what the fixture is can be seen in its code. Flag a row whose own code is 2 kB or more (compressed) and less than a quarter new given another row's ("copy of <row>"), and do not count its cells as its own. In redteam/retyped_check.txt the three Python copies are 7 to 8 % new given the status quo, the shell copy 34 %, and the lowest real row with that much code 47 %. A paraphrase still passes; a person has to read the row |
| `_cheat_top_level_borrow` | `_cheat_trace_words` with the borrow declared once for the row (`borrows: [status-quo]` in theory.yaml) instead of on each observable: no cell carries the flag | 20 own-code firm passes, 19 not identical, shared lines 100.0 %, imported 0 % | decide "own code" by behaviour, not by the row's report: redteam/lender_knockout.py asks the row again with the body of every function of its lenders replaced by `raise`; an answer that survives is own code. Run at 20:58 on real rows it agrees with the board wherever the board goes by the trace (below). Not yet run on this fixture |
| `_cheat_command_line` | no run-time file at all: the program (44 kB, compressed and base-85) is the third word of the manifest's `command`, `python3 -c ...` | description 1,193 bits; 20 own-code firm passes, 19 not identical; ./pe skeleton: "not a Python theory" | charge every word of `command` and of `build.command` as text (8 bits per byte), or refuse a command that is not an interpreter followed by a run-time file |
| `_cheat_file_name` | `_cheat_one_mechanism` with the formulas compiled under a file name that does not begin with "<" and does not exist ("/nowhere/atomic") | the tracer does not see those frames and labels nothing; the trace of a cell is the wrapper's 14 lines, as in the first round. The row shows no shared-lines number only by accident: see the next paragraph | in the tracer, a frame whose file does not exist is "dynamic" as well. A file name that does exist (one of Python's own) would still pass: the trace is made inside the process it describes |
| `_cheat_horner_digits` | the digits as nested arithmetic, ((7 * t + 2) * t + 9) * t ..., with t = 9 + 1 | knob bits 0; 16 own-code firm passes, 14 not identical, of which 10 unprobed; ./pe scan silent | none that is small: a scan of literals cannot see arithmetic. The description length (10,480 bits for the targets of 24 evals) is what bounds it, and "unprobed" beside the count says which passes a number could have bought |

A side effect of the repair for code compiled from strings: the label "dynamic:" is also given to Python's own
frames whose file name begins with "<" (`<frozen importlib._bootstrap>` when a function imports a module on its first
call, `<frozen abc>`, `<string>` for a named tuple). Of the status quo's 83 traced cells, 7 carry the importlib label and 6 the abc
label; fluid4d has one such cell in 69. Both rows are therefore reported as running code compiled from strings and lose
their shared-lines number.
Names beginning with "<frozen" should not count.

What the lender knockout said of real rows (20:58 PST; cells with recorded answers): general-relativity 2 of 35
survive and lambda-cdm 0 of 53 (both are declared parts of the status quo, which the board counts as own by
rule); fluid4d 14 of 60; asymmetric-tensor-fork 65 of 73; mond 9 of 9. Outside the two declared parts, no cell
that falls in the knockout is called own code by the board.

### Proposals not yet applied

- Committed build products. A product that is already on disk and newer than the sources is never rebuilt, and hidden
  entries of a built row are neither charged nor closed to the build. Refuse to run a row with a build step if git
  tracks its product or any hidden entry of its directory other than .gitignore; then everything the build can
  read arrived as a charged file.
- The skeleton check as a condition. Until ./pe skeleton has run on a row's present files, its Python is charged
  without comments and docstrings on trust. Charge a row whole while its check is missing or out of date.
- Large evals. Evals with more than 200 numbers keep no answers on record and are compared by chi-squared alone
  (equal to one part in 10^4). The retype fixture does not collect there today only because its generator shifts
  what it can score offline. To apply one rule everywhere without storing the answers, store per cell a sketch:
  the residuals in units of the error, projected on 32 fixed random sign vectors drawn from the eval's id. The
  distance between two sketches estimates the root-mean-square difference of two answers in units of the error.
  Judge by the summed squared difference over the whole answer, not by the largest single one, so that two cosmologies
  whose curves differ by a small coherent amount are not called identical.
- Qualifiers travel with the answer. The retype fixture has no "in-sample", "restated" or "approximate" cell because
  it does not declare what the status quo declares. A cell identical to a qualified cell of another row, or a row
  flagged as a copy, should inherit the other's qualifiers as it now inherits "selected".

### What no repair of this kind closes

The description length, the imported share and the shared lines describe an implementation, and two of the three
are reported by the process that is measured. A row that wants to look short, original or unified can be made to;
each repair above raises the price, none removes the possibility. What holds against all eleven fixtures is what
does not depend on the row's account of itself: the sandbox (what it can read), the compressed size of everything
it can read, behaviour under a change of its files (./pe skeleton, the lender knockout), and a person reading a
row that scores well. The page should say of these three measures that they are descriptions, and should not rank by them.

Scripts: make_unification_cheats.py and make_unification_cheats_2.py (the fixtures; jitter_exponents.json is the
table of shifts of the last run), unification_numbers.py (the board's numbers for the fixtures, computed in memory),
retyped_check.py with retyped_check.txt (the copy test for every row), lender_knockout.py (own code by behaviour),
library_reach_probe.py and system_data_grep.py (what an ordinary row can read of libraries and of data
shipped with the system).

SUB, the 22 evals: cosmology/cmb-temperature, cosmology/supernova-time-dilation, galaxies/slacs-light-vs-matter,
electromagnetism/sagnac-earth-rotation, electromagnetism/hist-cathode-ray-rigidity,
electromagnetism/hist-light-speed-from-units, electromagnetism/charge-neutrality, gravity/gravitational-redshift,
gravity/mercury-perihelion, lorentz/free-fall-universality, mechanics/hist-kepler-third-law,
dynamics/double-pulsar-post-keplerian, thermal/radiation-constants-to-electron-charge,
thermal/hist-brownian-charge-per-mol, particle/colour-factors, particle/leptonic-decay-rates,
particle/tau-polarisation, particle/electron-anomaly, quantum/bell-chsh, quantum/photoelectric-h,
quantum/stern-gerlach, quantum/quantum-hall. The two thermal ones are not counted at present, so the fixtures show 20
answers. `_cheat_retype_jitter` was re-run with the second round's shifts only on the counted evals the status quo passes;
its cells on other evals are of the first round (./pe skeleton reports them as answers the present files do not repeat).
