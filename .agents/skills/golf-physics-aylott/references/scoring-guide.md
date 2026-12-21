# Scoring guide: ThingBadness, reuse, selection

Start from the repository rules in `docs/SCORING.md` (closeness, strict χ² verdict, scope states, flags, description
length). The dimensions below are research metrics layered on top. Record method and unit for each. Missing = unknown
(`—` + reason). Zero only for a measured absence.

## ThingBadness vector (lower is better on every axis)

| Dimension | Practical measure / falsification probe | `row_scorecard.py` key |
|---|---|---|
| Prediction error | official strict verdict per eval, residuals, closeness; for probabilistic trials score predicted distributions on unseen data | `prediction_error.*` |
| Coverage gaps | failures, abstentions (TODO vs gap), skips, not-run, separately, across a frozen scope | `coverage_gaps.*` |
| Description burden | harness description bits incl. dependencies; also the smallest independently runnable combination; per-file leave-one-out | `description_burden`, file table |
| Unexplained information | literals, initial conditions, fitted precision, imported functions, encoded labels, tables; perturb/round until predictions suffer | `unexplained_information.*` |
| Freedom to fit | independent fitted quantities (declared and fit-rank probe), model choices (declared charges), calibration data | `freedom_to_fit.*` |
| Unique machinery | bits used by one challenge only, special branches, per-device adapters; separate necessary apparatus from candidate laws | manual / per-eval attribution |
| Fragility | sensitivity to noise, unit changes, encodings, small input changes; physical sensitivity vs numerical instability | `fragility` |
| Computational burden | time, peak memory, operation count, growth with system size at matched accuracy | `computational_burden` (time only) |
| Physical assumptions | postulates, remote/future information, selection rules, boundary conditions; each assumed/derived/fitted/interpretive | manual |
| Unused machinery | remove a claimed mechanism; do predictions, constraints or testable claims change? | ablation + `compare_answers.py` |
| Transfer cost | extra information/calibration to predict an omitted experiment at predeclared accuracy | frozen-core experiment |
| Inconsistency | probability normalisation, shared-parameter compatibility, symmetries, declared constraints across channels | row checks (e.g. `derivations/Check.lean`) |
| Unsupported claims | claims beyond proofs, numerical checks or data; the counterexample/test that would resolve each | manual (manifest `claims:`) |

Extra columns the script reports because the harness makes them cheap: `cannot_fail_cells` (passes carrying a
qualifying flag), `imported` share, and the **derived** `bits_per_firm_pass` / `bits_per_own_firm_pass`.

Record speed, elegance, scope and interpretability tradeoffs separately. Elegance judgments are labelled as whose.

## What qualifies as reuse

Mock, charged bits at equal accuracy:

| Design | 2 challenges | 10 challenges |
|---|---:|---:|
| 8 bits per specialist | 16 | 80 |
| 18-bit shared definition + 1 bit per adapter | 20 | 28 |

For a set S, L(S) = cost of the smallest qualifying implementation found so far under a fixed representation and budget.

- **Joint savings** = Σ separate costs − cost of the combined solution.
- **Marginal cost** = L(S ∪ B) − L(S). Negative after reoptimisation → the earlier baseline was improvable; say so.
- **Frozen transfer cost** = extra code, parameters, information to solve B with the core frozen. Report zero-change
  predictions separately from those needing new fitting.

Build a directed transfer matrix (rows: frozen solution to A; columns: cost of B). Repeat against a common empty
scaffold so shared headers/parsers do not pose as physics. Inspect triples where pairwise savings are weak.

Reward explicitly, and distinguish:

1. **Shared implementation**: one executable operation serves several challenges.
2. **Shared relationship**: one law or constant constrains several observations.
3. **Predictive dependence**: remove one measurement; the rest reconstruct it.

A function holding twenty experiment-specific answers still carries twenty answers. A shared fit that makes a whole
curve predictable is worth testing even if it adds code. Charge a new primitive's implementation once. Repeat
promising comparisons under a second representation.

## Which assumptions earn their keep

For each claimed law ask **what else could change while this result stays true?** Replace a named formula by a
family; drop one constraint at a time; seek the weakest sufficient assumptions, then a counterexample to necessity.
Credit a derived law only after listing the assumptions paid in its place.

| Question | Return |
|---|---|
| What survives across the family? | invariant, domain, assumptions; proof, or the finite range actually checked |
| What can the data identify? | work back from observables to allowed values/functions; two distinguishable mechanisms that still fit, or why the inverse is unique |
| What could separate the survivors? | frozen predictions, measurement procedure, uncertainty and loss criterion, *before* seeing fresh outcomes |

**New observables.** Say what each lab can record and when. For a no-signalling claim, hold the local setting fixed
and vary the distant one; test the distribution of the **entire local record** (joint bits, pulse heights, timing,
missing readings). Separate histograms can hide a change in their relationship. Keep trial denominators; disclose selection.

## Selection and evidence

- Keep several populations: specialists, components with concrete reuse prospects, coherent combined candidates,
  boundary-finding failures.
- A dominates B only on **comparable** measurements: no worse on every selected axis, better on one. A large frontier is useful diversity.
- Allocate next budget by expected information gain, neglected alternatives and concrete reuse opportunities.
- Group programs with the same observed predictions (twins); compare their assumptions independently; search for
  settings where they disagree beyond experimental uncertainty. If all measurements tie, name what is unidentifiable.
- Test the scoring itself on fresh experiments. Log rubric changes; rescore parents whenever it changes.

## Worked arithmetic from the first test run (2026-12-20, `cc0d049f`)

- asymmetric-tensor: description 2,632,244 bits; `upstream/` (GitHub snapshot, never read at run time) leave-out
  saving 2,349,000 readable + 203,808 opaque. Ablated row: 79,036 bits, 41/41 answers identical → ~97% of the
  description was unused machinery under the harness's charge.
- aylott: proofs (`Laws.lean`, `Balance.lean`) leave-out saving 18,080 bits (24%); ablated row 57,698 bits, 5/5
  answers identical → proofs are evidence, not prediction; report them separately, as the brief asks.
