# Leaderboard

Generated 2026-12-15T21:25:01+00:00 from commit (uncommitted) by `python3 -m pe run && python3 -m pe report`. Do not edit by hand.

1 evals, 5 theory variants.

## Theories

| theory | kind | pass | fail | no prediction | skill (all evals) | skill (attempted) | free params | per-object params | measured constants used | code lines | typed digits | gzip bytes | bits explained / bit of theory | probes: repeat / units / continuity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | reference | 1 | 0 | 0 | 1.00 | 1.00 | 0 | 0 | 1 (c) | 15 | 0 | 461 | 0.00 | ok / ok / ok |
| `binyamin-at@areal` | candidate | 0 | 0 | 1 | 0.00 | n/a | 0 | 0 | 0 (none) | 8 | 0 | 237 | 0.00 | n/a / n/a / n/a |
| `binyamin-at@isotropic` | candidate | 0 | 0 | 1 | 0.00 | n/a | 0 | 0 | 0 (none) | 8 | 0 | 237 | 0.00 | n/a / n/a / n/a |
| `newton` | baseline | 0 | 1 | 0 | 0.02 | 0.02 | 0 | 0 | 0 (none) | 13 | 0 | 351 | 0.00 | ok / ok / ok |
| `noise` | control | 0 | 1 | 0 | 0.00 | 0.00 | 0 | 0 | 0 (none) | 45 | 0 | 885 | 0.00 | ok / **FAIL** / **FAIL** |

Reading the columns:

- **skill** is the fraction of the distance from random noise (0) to the data's own precision (1) that a theory covers, measured in decades of root-mean-square misfit. A missing prediction counts as 0 in *all evals* and is left out of *attempted*.
- **free params** are fitted by the harness on train evals only; **per-object params** are fitted inside an eval (one set per galaxy, for example).
- **typed digits** counts the significant digits of numeric literals in the theory's source. A memorised table needs about as many as the data it reproduces.
- **bits explained / bit of theory** divides the information in the data a theory reproduces (passed evals only) by the compressed size of its source plus 32 bits per fitted parameter. It is below 1 for a table and grows with every eval an honest theory passes without new code.
- **probes** are described in docs/INTEGRITY.md.

## Results by eval

Each cell: verdict and skill. `–` means the theory makes no prediction.

### gravity

| eval | split | points | `standard` | `binyamin-at@areal` | `binyamin-at@isotropic` | `newton` | `noise` |
|---|---|---|---|---|---|---|---|
| `mercury-perihelion` | test | 1 | PASS 1.00 | – | – | FAIL 0.02 | FAIL 0.00 |

