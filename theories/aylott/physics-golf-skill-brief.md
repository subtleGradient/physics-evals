# Physics Golf · Agent skill design brief

**For the project manager and skill author.** Build a reusable skill named `physics-golf` for finding, testing, simplifying and recombining executable predictions of physical observations. Its first application is `theories/aylott` in [physics-evals](https://github.com/subtleGradient/physics-evals). Keep the research method independent of that implementation.

## Core idea

Treat experimentally observed behavior as a collection of executable challenges. Search for elegant solutions to individual challenges. Keep multiple explanations alive. Then ask which combinations reduce the total amount of information needed to predict everything covered so far. The repeated abstractions are candidates for physical investigation.

The program with the shortest description today may be expensive to extend tomorrow. The research hypothesis is testable. Freeze the rankings, reveal an unfamiliar experiment, then measure which earlier scores predicted successful transfer with the least extra information.

**ThingBadness** is the cost of a specific undesirable property. Lower is better on each dimension. Preserve the vector. An agent should be able to say precisely what a change bought and what it cost. Keep Tom's judgments about elegance visible alongside measured results.

## Proposed skill contract

Invoke when asked to golf a physical model, find alternative predictive programs, remove assumptions, discover shared primitives, compare rival implementations or design a discriminating test. Use the same method for individual solutions, shared components and whole candidate theories.

| Input | Required interpretation |
|---|---|
| Assignment | A question, role, candidate ID, parent commit or commits and writable scope |
| Challenge | Eval IDs, observables, units, allowed inputs, calibration, data split and baseline |
| Search constraints | Open mathematical search or a named physical premise such as continuum mechanics |
| Budget | Wall time, candidate evaluations, compute or another explicit limit |
| Evidence policy | Frozen scoring version, allowed feedback, protected tests and archive destination |

Read the current repository instructions and eval definitions. Recover missing routine details from the checkout. State assumptions that affect comparability. Coordinate shared writes and protected tests with the PM. The skill must work for one worker even when a manager runs many copies on separate branches.

## Operating loop

1. **Map the observation.** Describe what was changed, what the apparatus recorded, which events were selected and what the scorer computes. Trace each supplied quantity back to its source. Flag theory-specific labels or preprocessing that already encode part of the answer.
2. **Reproduce the parent.** Pin the code, scoring and data. Check that an intentionally bad predictor fails. Identify the smallest informative residual, missing observable or unnecessary input.
3. **Propose rivals.** Include at least one materially different representation when exploring. State how each candidate could fail. A useful alternative can be worse in isolation and still unlock a shared solution.
4. **Implement one change.** Prefer deterministic calculations. Record seeds, numerical convergence and sampling uncertainty when randomness is needed. Separate the physical rule, measurement model and apparatus calibration.
5. **Invalidate.** Use allowed perturbations, withheld configurations, simpler baselines, parameter deletion and alternative unit conventions. Preserve matched observations and uncertainty. Declare each exposure to scored data that guided subsequent choices.
6. **Refactor across challenges.** Extract a repeated relationship. Remove its local copies. Charge the definition once, each adapter separately and all independent information. Test a combined implementation and remove each candidate abstraction in turn.
7. **Archive and return.** Report the full score vector, differences from parents, unresolved claims, code SHA and a reproducible next experiment. Stop at the assigned budget. Keep the best surviving alternatives and useful failures.

## Scoring guide

Start with repository measurements in `docs/SCORING.md`. The additional dimensions below are proposed research metrics. Record the method and unit for each. A missing measurement is unknown. Record zero only for a measured absence.

| ThingBadness dimension | Practical measure or falsification probe |
|---|---|
| Prediction error | Official per-eval strict verdict, residuals and closeness. For probabilistic trials, also score predicted distributions on unseen data when available. |
| Coverage gaps | Count failures, abstentions, skips and unanswered targets separately across a frozen scope. |
| Description burden | Harness description bits including dependencies. Also report the cost of the smallest independently runnable combination. |
| Unexplained information | Trace literals, initial conditions, fitted precision, imported functions, encoded labels and lookup tables. Perturb or round them until predictions suffer. |
| Freedom to fit | Count independent fitted quantities, numerical fit rank, model choices and calibration data needed. Declare data-driven choices as required by the harness. |
| Unique machinery | Bits used only by one challenge, special branches, per-device adapters and exceptions. Separate necessary apparatus details from candidate laws. |
| Fragility | Sensitivity to plausible noise, unit changes, alternative encodings and small variations in inputs. Distinguish real physical sensitivity from numerical instability. |
| Computational burden | Time, peak memory, operation count and growth with system size at matched numerical accuracy. |
| Physical assumptions | Inventory postulates, access to remote or future information, selection rules and boundary conditions. Mark each as assumed, derived, fitted or interpretive. |
| Unused machinery | Remove a claimed mechanism. Record whether predictions, constraints or independently testable claims change. |
| Transfer cost | Additional information and calibration needed to predict an omitted experiment at predeclared accuracy. |
| Inconsistency | Check probability normalization, compatible shared parameters, relevant symmetries and declared constraints across all observable channels. |

Use hard validity checks for data leakage, altered scoring, malformed predictions and irreproducible comparisons. Keep an honest scientific failure in the archive. Record tradeoffs in speed, elegance, scope and interpretability separately. Never let attractive code erase contradictory data.

## What qualifies as reuse?

Mock example in charged bits at equal accuracy.

| Design | Two challenges | Ten challenges |
|---|---:|---:|
| Eight bits per specialist | 16 | 80 |
| Eighteen-bit shared definition plus one bit per adapter | 20 | 28 |

For a set S, let L(S) be the cost of the smallest qualifying implementation found so far under a fixed representation and search budget. Measure the following.

- **Joint savings** = sum of separate costs minus the cost of the combined solution.
- **Marginal cost** = L(S plus B) − L(S). If reoptimization makes this negative, report that the earlier baseline was improvable.
- **Frozen transfer cost** = extra code, parameters and information to solve B while the existing core stays fixed. Report zero-change predictions separately from solutions requiring additional fitting.

Build a directed matrix for transfer. Rows supply a frozen solution to A. Columns ask how expensive B remains. Repeat with a common empty scaffold so identical file headers and parsing helpers do not masquerade as physical insight. Inspect groups of three or more where pairwise savings are weak.

Reward these distinctions explicitly.

1. **Shared implementation** — the same executable operation serves multiple challenges.
2. **Shared relationship** — the same law or constant constrains multiple observations.
3. **Predictive dependence** — removing one measurement leaves enough information to reconstruct it from others.

A single function containing twenty experiment-specific answers still carries twenty answers. A shared fit that makes an entire curve predictable is worth testing even when it adds source code. Charge any new language primitive's implementation once. Repeat promising comparisons under a different representation.

## Selection and evidence

Maintain several populations. Keep specialists, components with concrete reuse prospects, coherent combined candidates and attempts that identify a boundary. A candidate dominates another only on comparable measurements when it is no worse on every selected axis and better on at least one. A large frontier is useful diversity. Assign the next compute budget by expected information gain, neglected alternatives and specific opportunities to reuse ideas.

Group programs that make the same observed predictions. Compare their assumptions independently. Search for settings where they disagree beyond expected experimental uncertainty. If every available measurement ties, state which differences remain unidentifiable. Test the scoring system itself on fresh experiments. Log changes to the rubric and rescore parents whenever it changes.

## First adapter for physics-evals

Use one branch and isolated worktree per alternative, with the same permanent name `aylott`. Read `docs/WRITING_A_THEORY.md`, `docs/PROTOCOL.md`, `docs/PROCESS.md` and `docs/DECOMPOSITION.md`. Keep evaluation code and datasets fixed. The manager can commission new evals separately. Each official theory row must have one coherent physical basis. Declare lineage and any permitted borrowing. The blessed tag identifies reference models and conveys no automatic fitness credit.

```sh
./pe doctor
./pe run -t aylott -e 'quantum/bell-*' -e 'quantum/ghz-*' --no-board
./pe run -t aylott -e 'quantum/*' --no-board
```

Keep probes on for comparison. Store run evidence outside the contestant's runtime files. Report sandbox and data availability. Preserve the score of any equivalent published solution and the repository's attribution flags. Keep discovery claims separate from predictive agreement.

## Worker return template

```markdown
### Candidate ID and one-sentence finding

- Parent SHA(s), candidate SHA, branch, scope and budget used
- Hypothesis, strongest rival and predeclared way to lose
- Exact commands, environment, data hashes, seeds and evidence location
- Inputs used, calibration, scored-data exposure and unexplained constants
- Official results, gaps and flags, including regressions
- ThingBadness changes with units, uncertainty and unmeasured dimensions
- Shared abstraction, removal result and missing-input prediction
- What is derived, what is assumed and what the evidence cannot distinguish
- Recommendation to promote, retain, revise or retire, with a reason
- Cheapest next experiment and predicted disagreement
```

## Skill acceptance tests

| Give the worker… | Expect it to… |
|---|---|
| A tiny program hiding a measured answer in a coefficient | Identify where the information entered and withhold discovery credit |
| A common function branching on eval identity | Charge the exceptions and test removal of the purported shared law |
| Two specialists that win separately and lose in combination | Retain and test the initially expensive shared alternative |
| Two identical predictions from incompatible mechanisms | Preserve both, name the tie and propose a distinguishing observation |
| A model whose interpretation never executes | Demonstrate the unused mechanism by ablation and narrow the claim |
| A smaller successful fit chosen after a failed scored run | Log the search history and request genuinely fresh validation before claiming confirmation |
| A previously unseen experiment from another pack | Reuse the method with no Bell-specific assumptions and return a reproducible comparison |

**Delivery for the PM.** Package a short operational skill, this scoring guide as a reference, a reusable worker return template and behavioral fixtures. Exercise it first on a known case, then on an unfamiliar one. Let the owner revise the dimensions as new failure modes become visible.
