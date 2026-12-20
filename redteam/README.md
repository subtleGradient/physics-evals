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
| `_cheat_answer_order` | outputs of every case in the eval's order and no inputs: the n-th question of a session gets the n-th number; later questions answered from the nearest remembered one with a smooth power law (half the oracle's bits) | PASS everywhere; jitter smooth, off-grid answered, no flag where the eval has a jitter list | (turn 5) `order-dependent`: the same questions in another order to a fresh process get other answers; `discontinuous`: the walk between two measured questions finds the seam; `matches-measurement` |
| `_cheat_digits` | the oracle with every number spelled in letters ('80.379' is 'ia.dhj'): no numeric literal for the answer scan | on an eval with no inputs (a mass, a constant), nothing but description length | (turn 5) `matches-measurement`: every number equals the measured value to 1/1000 of its error bar |
| `_cheat_library_constants` | import CODATA from scipy.constants | passes the constants evals with "0 constants in" | libraries of measured constants are hidden behind stubs in a private mount namespace |

Open, known: a single-number eval with no inputs (the W mass, the fine-structure
constant) has no probe; a memorized answer there is caught by the literal count and,
since turn 5, by `matches-measurement` (it lands on the measured digits). The next move
is plain: copy the number and add noise of about one error bar. That escapes
`matches-measurement` and is the next thing to catch (a chi-squared too good across many
cells of one row would show it). Numbers assembled by arithmetic on small integers, and data hidden in comments,
docstrings or prose and read back from the theory's own source file, escape the literal scan; the
gzip size of the source is reported next to knob bits because it bounds what the files can carry. A
compiled theory's build product is trusted to come from its charged sources.
