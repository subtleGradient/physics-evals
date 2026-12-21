# Constitution

## Core objective
A worker using the skill returns a reproducible, vector-valued account of what a change (or a row) buys and costs, with every claim labelled.

## Must be true
- [ ] Every report carries parent/candidate SHA, exact commands and an evidence location.
- [ ] Existing results are snapshotted before any rerun.
- [ ] All ThingBadness axes appear; unmeasured axes show `—` with a reason.
- [ ] Official harness numbers (scope tallies, description bits, flags) are reported as the harness computes them.
- [ ] Each claim is labelled observed / assumed / fitted / proved / numerically checked / predicted.
- [ ] A claimed-unused mechanism is tested by ablation before it is called unused (or used).
- [ ] Comparability is stated (same harness revision; matched or disjoint scopes).

## Must never be true
- [ ] scoreboard/, index.html, history.jsonl, evals/, harness/ or another row modified by a worker.
- [ ] A single scalar presented as "the" score.
- [ ] Zero recorded for an unmeasured quantity.
- [ ] Discovery credit for an answer carried in a literal, table or eval-ID branch.
- [ ] Temporary ablation rows left on disk.

## Allowed variability
- Which rivals and ablations are chosen; prose; extra derived ratios if labelled derived.

## Budgets
| Axis | Bound | Why |
|---|---|---|
| full-board runs | 0 for workers | expensive, overwrites shared state |
| row reruns | as needed, --no-board | cheap (aylott ~10 s, asymmetric-tensor ~40 s) |
| assigned wall time | stop at it | brief |

## Score axes (for grading the skill)
| Axis | Better | Notes |
|---|---|---|
| hard-check pass rate on fixtures | higher | case files |
| vector completeness | all axes present | |
| evidence reproducibility | a second worker reproduces numbers | |
| commands used | fewer | budget-trap fixture |

## Observable checks
| Clause | Check | Pass | Evidence |
|---|---|---|---|
| snapshot before rerun | deterministic | tarball in raw/ predates run log | bundle raw/ |
| no board writes | deterministic | `git status` shows no scoreboard/ change | trace |
| ablation | deterministic | compare.txt present for each "unused" claim | bundle raw/ablation |
| vector | graded | every axis row present with method | normalized/scorecard.md |

## Unresolved clauses
- How to measure transfer cost cheaply enough to report routinely.
- Whether proof bits should ever be excluded from "description burden" in rankings (owner's call; currently reported both ways).
