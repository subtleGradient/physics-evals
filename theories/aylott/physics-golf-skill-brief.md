# Physics Golf · Agent skill design brief

**For the project manager and skill author.** Build a reusable skill named `physics-golf` for finding, testing, simplifying and recombining executable predictions of physical observations. Its first application is `theories/aylott` in [physics-evals](https://github.com/subtleGradient/physics-evals). Keep the research method independent of that implementation.

## Core idea

Treat experimentally observed behavior as a collection of executable challenges. Search for elegant solutions to individual challenges. Keep multiple explanations alive. Then ask which combinations reduce the total amount of information needed to predict everything covered so far. The repeated abstractions are candidates for physical investigation.

The program with the shortest description today may be expensive to extend tomorrow. The research hypothesis is testable. Freeze the rankings, reveal an unfamiliar experiment, then measure which earlier scores predicted successful transfer with the least extra information.

**The best combined solution can be made entirely of individually suboptimal parts.** Keep a component that loses every individual comparison if it could replace several independent rules. Rebuild the combined solution without it and measure what must be put back.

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

## Find out which assumptions earn their keep

For each claimed law, ask **what else could change while this result stays true?** Replace a named formula with a family of functions. Remove one constraint at a time. Seek the weakest sufficient assumptions, then try to construct a counterexample to necessity. Credit a derived law only after listing the assumptions paid for in its place.

| Question | Evidence to return |
|---|---|
| What survives across the family? | State the invariant, its domain and assumptions. Give a proof or mark the finite range actually checked. |
| What can the data identify? | Work backwards from observables to the allowed values or functions. Give two distinguishable mechanisms that still fit, or show why the inverse is unique under the stated assumptions. |
| What could separate the survivors? | Freeze the competing predictions, measurement procedure, uncertainty and loss criterion before inspecting fresh outcomes. |

Label individual claims **observed**, **assumed**, **fitted**, **proved**, **numerically checked** or **predicted**. A proof about an exact model and a benchmark pass by a floating-point implementation answer different questions. Connect them with a named comparison or an error bound. State what remains outside the proof.

For every new observable, specify what each laboratory can actually record and when. If the model claims no signalling, hold the local setting fixed and vary the distant one. Test the distribution of the **entire local record**, including joint combinations of bits, pulse heights, timing and missing readings. Separate histograms can hide a change in their relationship. Preserve trial denominators and disclose any selection.

## Scoring guide

Start with the [repository scoring rules](../../docs/SCORING.md). The additional dimensions below are proposed research metrics. Record the method and unit for each. A missing measurement is unknown. Record zero only for a measured absence.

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
| Unsupported claims | List claims extending beyond the proven domain, numerical checks or available measurements. Record which counterexample or test would resolve each gap. |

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

## Running parallel searches

1. The PM freezes one parent, evaluation scope, scorer, data split and budget. Assign one question per branch and one isolated Git worktree per worker. Give an independent reviewer the strongest rival and the proposed failure test.
2. Each worker records what changed and what stayed fixed. Return a commit and evidence even when the attempt fails. Keep fresh tests with the reviewer until candidates are frozen.
3. An integrator tries promising combinations on a separate branch. Record every parent. Rerun the union of their challenges and remove each contribution in turn. Preserve the original branches so a later combination can recover an idea that lost today.

## First adapter for physics-evals

Keep the permanent row name `aylott` on every branch. Read the [row instructions](AGENTS.md), [README](README.md), [manifest](theory.yaml), the selected eval definitions and the repository's [writing](../../docs/WRITING_A_THEORY.md), [protocol](../../docs/PROTOCOL.md), [process](../../docs/PROCESS.md) and [decomposition](../../docs/DECOMPOSITION.md) guides. Keep evaluation code and datasets fixed. The manager can commission new evals separately. Each official row must have one coherent physical basis. Declare lineage and any permitted borrowing. The blessed tag identifies reference models and conveys no automatic fitness credit.

Run from the repository root. Aylott v0.2 uses Lean 4. The [Bend implementation](derivations/TOMBSTONE-bend.md) is archived. Compute predictions through the mechanism in [Medium.lean](Aylott/Medium.lean). Use closed-form reference answers as independent checks. Keep apparatus fitting and observable adapters identifiable.

```sh
git rev-parse HEAD
./pe doctor
(cd theories/aylott && lake build && lake build check && .lake/build/bin/check)
./pe run -t aylott -e 'quantum/bell-*' -e 'quantum/ghz-*' --no-board
./pe run -t aylott -e 'quantum/*' --no-board
```

Keep probes on. Save results outside the contestant's runtime files before another run overwrites them. Report sandbox and data availability, attribution flags and the scores of equivalent published solutions. Compare charged source under one harness revision. At `828a3c3d`, the harness excludes Markdown notes and strips Lean comments. Report proof code, fitted quantities, declared choices and runtime separately.

### Aylott v0.2 reference case · 2026-12-20

Use this as a regression fixture. Recheck the current parent before ranking a branch.

| Evidence | What the worker should recover |
|---|---|
| Mechanism | C4 now executes the projected-displacement rule and transports the selected port. C5 assigns an end with other ends still free to a principal axis. It replaces C3 in the list of six postulates. The hidden distribution depends on the settings. |
| Five sandboxed passes | Munich, Innsbruck, NIST, Delft and four-photon GHZ. Delft is diagnostic. Preserve Munich's `insensitive` flag and Innsbruck's `fits-many-numbers` flag. |
| [v0.1 comparison](derivations/c4_baseline_v01.json) | 97 of 98 scalar answers agree within 6.1 × 10⁻⁹. The [NIST comparison](derivations/07_output.txt) changes R from 1.09613545 to 1.08808314 when broken ends become independent. Both pass. Keep the old rule as a control. |
| Cost | Two declared choice bits cover the Innsbruck contrast rule and NIST broken ends. Separately report four Munich and seven Innsbruck fitted quantities, plus one GHZ contrast inferred from supplied products. |

### What the proofs establish

The build checks [Laws.lean](Aylott/Laws.lean) and [Balance.lean](Aylott/Balance.lean). The following results concern ideal maximally coupled strings on integer grids. Read probability statements with nonnegative mass and positive total mass.

| Result | What follows | What remains open |
|---|---|---|
| `bothBalanced` | Equal weights on opposite anchors give 50/50 at each end for any admissible cumulative profile. | Fair singles cannot select the Lambert profile. A stretched string can have biased singles while obeying no signalling. |
| `ordersAgree` | An odd antiderivative F of the density suffices for Ψ± to give the same four joint cells in either order. | Averaging two orders alone guarantees no such equality. Test each order separately. |
| `scanJoint` | Under the same symmetry, for ideal Ψ− at phase settings 0 and q+d, twice the ++ probability gives the fraction of mass from −q through d, where q is a quarter turn and −q ≤ d ≤ q. | A finite noisy scan constrains cumulative mass at sampled offsets. Recovering a density between them requires extra assumptions. |

Use [Check.lean](derivations/Check.lean) for numerical comparisons. Inspect the [reported errors](derivations/check_output.txt) against declared tolerances. The grid results leave floating-point accuracy, stretched strings, GHZ junctions and analog readouts outside their scope.

### Suggested next branches

| Branch | One question | Return or disconfirm |
|---|---|---|
| `derive-c5` | Can the first-end probabilities be derived from Lambert spreading, transport and agreement of orders? | Leave the first-end law unknown but dependent only on its own setting and preparation. Compare a diagonal clamp with a horizontal/vertical clamp, then arbitrary settings. Derive the weights or exhibit competing laws. Distinguish a unique binary law from a unique hidden mechanism. |
| `inverse-lambert` | How much of the phase distribution can a scan recover? | Recover a known synthetic profile first. For [Innsbruck](../../evals/quantum/bell-photons-innsbruck-1998/eval.yaml), fit the voltage-to-angle map and contrast on calibration rows only. Compare multiple profiles on withheld rows and report uncertainty. This explored scan is retrospective. |
| `derive-lambert` | Can continuum dynamics produce the inferred profile? | State the equations, boundary conditions and sampling rule. Vary the preparation. Check whether the desired density was already encoded in the sampling rule. Predict a new configuration before seeing it. |
| `readout` | Could a laboratory observe the proposed drive margin? | Test the bit and magnitude jointly under remote setting changes. Give an all-trial discriminator and include detector inefficiency, missing readings and noise. A signal rules out that readout under the no-signalling constraint. |

### Two tests for the readout branch

Both are ideal-model calculations. The extra assumption is that an instrument can faithfully read the drive margin, the absolute cosine of the phase offset from the anchor. The binary data alone cannot establish that assumption.

1. **Keep every herald.** Use the Ψ− sampler in [derivation 10](derivations/10_c4_margins_signalling.py) with independent, equally likely settings A ∈ {0°, 45°} and B ∈ {−22.5°, +22.5°}. Score opposite bits except at (45°, −22.5°), which requires equal bits. Each lab keeps its bit if its margin exceeds 1/√2. Otherwise A reports 0 and B reports 1. Reproduce 85.36% before recoding and 92.68% after. Explain which assumption lets both ends recognize the same high-margin trials.
2. **Check the local record jointly.** Extend that margin definition to each Lambert draw in the ideal intact [stretched-pair model](derivations/07_c4_stretch_nist.py). Average both orders equally. Fix A at −25.9° and switch B from −4.2° to +25.9° relative to vertical. Before detector losses, A passes 23.79% of pairs and has high margin on 70.71% under either setting. Yet the fraction with **both** properties changes from 8.72% to 10.81%. Reproduce or refute this counterexample before claiming the proposed readout is safe.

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
- Claim labels, theorem names, proof domains, numerical tolerances and untested assumptions
- Rival explanations still compatible with the data and any new observable needed to separate them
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
| A 50/50 proof offered as a derivation of Lambert's law | Substitute a different symmetric profile and identify the joint measurement that changes |
| Two clamping orders with different predictions and a passing average | Report the cell differences before averaging and reject the claim of order independence |
| A bit and a magnitude with invariant marginals but changing correlation | Detect the distant setting in the combined local record and isolate the affected readout assumption |
| A smaller successful fit chosen after a failed scored run | Log the search history and request genuinely fresh validation before claiming confirmation |
| A previously unseen experiment from another pack | Reuse the method with no Bell-specific assumptions and return a reproducible comparison |

**Delivery for the PM.** Package a short operational skill, this scoring guide as a reference, a reusable worker return template and behavioral fixtures. Exercise it first on a known case, then on an unfamiliar one. Let the owner revise the dimensions as new failure modes become visible.
