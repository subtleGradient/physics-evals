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
