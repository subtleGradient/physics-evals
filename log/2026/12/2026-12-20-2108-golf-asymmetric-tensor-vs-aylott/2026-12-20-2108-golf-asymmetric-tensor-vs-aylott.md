# Golf scores: asymmetric-tensor vs aylott (2026-12-20 21:08)

Source: [[theories/aylott/physics-golf-skill-brief|physics-golf-skill-brief]]
Skill: [[.agents/skills/golf-physics-aylott/SKILL|golf-physics-aylott]] (first test, case-11) · Lab: [[.skilllab/golf-physics-aylott/00-manifest|skill-lab manifest]]

**Finding in one sentence.** On the official axes aylott is the cleaner row: 3 of 7 firm in its scope, 0 FAIL, 76 kbit, 2 knob bits. asymmetric-tensor has 16 of 82 firm and 8 FAIL at 2.63 Mbit, but about 97% of those bits are a GitHub snapshot that no code reads. Without it the row costs 79 kbit, about the same as aylott. The two rows share no eval, so neither dominates the other on matched challenges.

## Provenance

- HEAD and harness revision `cc0d049fb231ba74f60929ddc1608f7162c013f2` (clean tree; harness charges no `*.md` since `5f8032ad` and strips Lean comments since `828a3c3d`).
- Sandbox: Seatbelt (`./pe doctor`). `lake build`, `lake build check` and `.lake/build/bin/check` pass; the check output is identical to the committed `theories/aylott/derivations/check_output.txt` (the in-place `.lake/` this created was removed afterwards).
- Results snapshot taken **before** rerunning: `raw/pre-run-results.tgz`. Reruns reproduce it exactly: aylott 5/5 and asymmetric-tensor 41/41 answered cells identical in answers, verdict and flags (`raw/ablation/compare.txt`).
- Commands:
  ```sh
  ./pe run -t aylott --no-board                 # 9 s, all 165 evals
  ./pe run -t asymmetric-tensor --no-board      # 37 s, all 165 evals
  ./pe run -t quantum-theory -e 'quantum/*' --no-board   # published control for aylott
  .venv/bin/python .agents/skills/golf-physics-aylott/scripts/row_scorecard.py aylott quantum-theory _golf_ablate_aylott_noproofs asymmetric-tensor _golf_ablate_at_noupstream \
      --group 'aylott:proofs=Aylott/Laws.lean,Aylott/Balance.lean' --group 'asymmetric-tensor:upstream-notes=upstream/*' \
      --json normalized/scorecard.json --markdown normalized/scorecard.md
  python3 .agents/skills/golf-physics-aylott/scripts/compare_answers.py PARENT CANDIDATE --answered-only
  ```
- Board built in a temp dir by the harness's own `scoreboard.build()`; `scoreboard/` and `index.html` untouched. Other rows' results are from their last run on disk.
- Ablation rows `_golf_ablate_*` were temporary fixtures. They were deleted after the runs, along with their results and cache. Their answered results are kept in `raw/ablation/`.

## Official numbers, each row within its own scope

| | aylott v0.2 | quantum-theory (control) | asymmetric-tensor v0.2 |
|---|---:|---:|---:|
| claimed packs | quantum | quantum | atomic, cosmology, dynamics, galaxies, gravity, lorentz, nuclear, particle |
| counted evals in scope | 7 | 7 | 82 |
| firm pass · own | 3 · 0 | 6 · 0 | 16 · 1 |
| neither · FAIL | 1 · 0 | 1 · 0 | 3 · 8 |
| TODO · gap · not run | 0 · 3 · 0 | 0 · 0 · 0 | 1 · 54 · 0 |
| pass share · fail share | 0.429 · 0 | 0.857 · 0 | 0.195 · 0.098 |
| description, bits | 75,938 | 54,976 | 2,632,244 |
| knob bits | 2 | 39.9 | 312,667 |
| adds (distinct firm pass) | 0 | 0 | 0 |

## ThingBadness vectors (lower is better; `—` = unmeasured, reason in `normalized/scorecard.md`)

| axis | aylott | asymmetric-tensor | asym.-tensor without `upstream/` (ablation) | method / label |
|---|---:|---:|---:|---|
| prediction error: FAIL | 0 | 8 | 8 | harness strict verdict (observed) |
| prediction error: neither | 1 (Munich marginal) | 3 | 3 | harness |
| prediction error: 1 − mean closeness, answered | 0.056 | 0.146 | 0.146 | harness |
| coverage: TODO / gap | 0 / 3 | 1 / 54 | 1 / 54 | harness scope states |
| description burden, bits | 75,938 | 2,632,244 | 79,036 | harness description length |
| … of which proofs (leave-out) | 18,080 (24%) | — | — | leave-group-out, joint compression |
| unexplained information: knob bits | 2 | 312,667 | 126 | harness literals + charges + opaque |
| carries-answer cells | 0 | 3 (mercury, deflection, higgs) | 0 | harness answer scan |
| freedom to fit: fit-rank probe | 9 (Munich 4, Innsbruck 5 = ceiling) | 0 | 0 | probe (measured) |
| freedom to fit: declared | 12 fitted (README), 2 charge bits | 1 fitted (R_h0 = K, Pantheon+), 0 charge bits | same | manifests (declared) |
| fragility flags | 0 | 0 | 0 | rough/nondeterministic/discontinuous/order-dependent/lookup-like |
| cannot-fail cells | 2 (insensitive, fits-many-numbers) | 13 | 10 | qualifying flags |
| computational burden | 0.42 s | 1.12 s | 0.64 s | seconds inside theory (time only) |
| physical assumptions | 6 postulates (C1, C2, C4, C5, A1, A2) | per-domain statements of the manuscripts; no global postulate list | same | manual (README) |
| unused machinery | proofs: 0 answers change | `upstream/`: 0 of 41 answers change | — | ablation (measured) |
| bits per firm pass (derived) | 25,313 | 164,515 | 4,940 | description / firm |
| unique machinery · transfer cost · inconsistency | — | — | — | unmeasured: needs per-eval attribution, frozen-core experiment |

## What the numbers say

1. **Disjoint scopes (comparability).** aylott claims only quantum and asymmetric-tensor claims eight other packs, so the two rows share no eval. Dominance holds only on board-level shares. aylott is better on pass share, fail share, knob bits and cannot-fail cells. asymmetric-tensor (ablated) is better on bits per firm pass and has one own firm pass (cosmic-chronometers) where aylott has none. Neither dominates.
2. **asymmetric-tensor pays for notes it never runs** (observed and ablation-proved). `upstream/issues.json` (1.83 Mbit leave-out), `prs.json` (0.41 Mbit), `commits.txt` (51 kbit) and `tom-fixes.tex` (204 kbit opaque) are staged because they are not Markdown. They are cited only in docstrings, which the harness strips. Removing them changes 0 of 41 answers and cuts description bits 2,632,244 → 79,036 and knob bits 312,667 → 126. That would move the row about 1.5 decades left on the board's log axis with no change in passes. Making that move is a decision for the row's owner, not a scoring change (fixture case-15).
3. **aylott against its published twin.** Munich, Delft and GHZ match quantum-theory to ≤1.1e-13 relative, and the board marks them "= quantum-theory". On Innsbruck (0.33%) and NIST (0.74%) aylott's answers differ, but no eval can tell them apart. That is why aylott has 0 own passes: as the README says, its numbers are quantum theory's. quantum-theory passes 6 of 7 at 55 kbit. aylott passes 3 of 7 and abstains on collapse, contextuality and multipath. On board axes the control dominates aylott. On the full vector it does not: aylott has 2 vs 39.9 knob bits, 2 vs 7 cannot-fail cells (the control's cells carry `approximate`) and 0.42 vs 6.31 s runtime.
4. **aylott's proofs are 24% of its charge and predict nothing** (ablation, measured). That is expected: they are evidence. The brief asks for them to be reported separately, and they are.
5. **Regression in labels, not in score.** v0.1 showed 3 TODO and v0.2 shows 3 gaps. `Aylott/Bell.lean:263` returns `"<obs>: todo, as theories/aylott (its modules/todo.py says …)"`, and the harness counts an abstention as a TODO only when the reason starts with `todo:`. The string also points at a Python file deleted in v0.2. The strict side is unchanged (fixture case-14).
6. **Fitted quantities: declared vs probed.** aylott declares 12 fitted (Munich 4, Innsbruck 7, GHZ 1). The probe measures Munich 4 and Innsbruck 5, which is its ceiling, hence `fits-many-numbers`. GHZ's single contrast (inferred from the supplied products) is not probed.

## Claim labels

- Verdicts, closeness, flags and description bits: **observed** (harness, this run).
- Proofs and upstream unused: **observed by ablation** on the current evals only. They could still matter for a future eval.
- "Numbers are quantum theory's" (aylott README): **numerically checked** here to ≤1.1e-13 on three evals, with ≤0.74% differences not told apart on two.
- Postulate counts and declared fits: **assumed**, taken from the manifests and READMEs.

## Recommendation and next experiments

- **aylott: retain.** It is the cleanest row on knob bits and fails nothing, but it does not yet earn an own pass. The cheapest next experiment is the `todo-labels` branch: a one-line reason fix that should give TODO 3, gap 0 and no answer change. The cheapest physics experiment that could separate it from its twin is readout test 2 (the joint local record, 8.72% → 10.81%), followed by a measurement that is not yet on the board.
- **asymmetric-tensor: revise (owner's call).** Move `upstream/` out of the staged row or convert it to Markdown, then rescore. The predicted change is −2.55 Mbit with identical answers. The 8 FAILs (atomic, BAO, galaxies, a_e, Higgs) are untouched by this and remain the substantive debt.
- **Skill.** The next mutation is in `.skilllab/golf-physics-aylott/05-mutations/reports/m000-baseline.md`. This run was graded by the skill's author and is not a blind test.

## Files

- `normalized/scorecard.md` and `scorecard.json`: full tables, per-cell states, per-file leave-out bits.
- `raw/run/*.log`: run logs. `raw/ablation/`: ablation logs, `compare.txt`, Main.lean diff, ablated answered results. `raw/pre-run-results.tgz`: results before rerun. `raw/head.txt`: SHA.
