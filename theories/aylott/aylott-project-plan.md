# Aylott · Physics Golf
## Project manager handoff · December 20, 2026

**Mission.** Find the smallest set of reusable ideas that predicts the widest range of physical observations. Start with executable answers to individual experiments. Let repeated successes, failed predictions and opportunities for reuse guide the search for a physical theory.

**First decision for the PM.** Launch a bounded pilot with several independent alternatives, one reviewer and one integration owner. The first milestone is a reproducible comparison that shows what we can remove, what breaks when we remove it, and which experiment would distinguish the survivors.

Tom owns research direction. The PM owns the search budget, assignments, evidence and integration queue. This document proposes operating defaults. The companion `physics-golf-skill-brief.md` defines the reusable agent behavior.

## Starting position

Repository [subtleGradient/physics-evals](https://github.com/subtleGradient/physics-evals). Local checkout observed at `/Users/tom/Developer/physics-evals`, main commit `cb3dee1c4d0fde0432c03d1bf35151039fde3694`. Confirm the current baseline before launching workers. All paths below are relative to the repository root.

- **Permanent home** — `theories/aylott/`, version 0.1 at inspection. Keep the name and directory across versions. Branches hold alternate implementations. The README records the former name `continuum`.
- **Current starting hypothesis** — a continuous elastic medium with a coupling between its ends. The implementation assigns probabilities by squaring a coupling amplitude (C3). The proposed projected-displacement mechanism (C4) is currently interpretive. A score achieved with C3 leaves the physical derivation of C4 open.
- **Reported baseline** — passes Munich, Innsbruck, NIST, Delft and four-photon GHZ. Delft is diagnostic. Reproduce these results before attributing an improvement. The README reports 12 fitted apparatus quantities across the five tests, despite an empty global parameter list.
- **Next territory** — `modules/todo.py` names six unanswered observables. Start with one that could reuse existing machinery. Eventually search across packs wherever the same mechanism makes a prediction.

Read `theories/aylott/README.md`, `theory.yaml`, `modules/bell.py`, `modules/junction.py`, and the relevant eval definitions. The operating contracts are in `docs/WRITING_A_THEORY.md`, `docs/PROTOCOL.md`, `docs/SCORING.md`, `docs/DECOMPOSITION.md` and `docs/PROCESS.md`.

## What we are testing

A simple solution for one experiment may be a poor building block for the collection. Imagine specialists costing eight units per experiment. A shared idea costs eighteen units plus one per application. It loses on one and two experiments, wins on three and costs 118 instead of 800 on a hundred. Keep promising components long enough to test combinations.

Run two kinds of search in parallel.

| Search | What the worker may assume | What earns credit |
|---|---|---|
| Open discovery | Any explicit predictive rule within the eval contract. Defer the physical story. | Survival on new inputs, compression, reuse and interesting disagreements |
| Continuum challenge | Derive behavior from stated continuum assumptions. Expose all dependencies on settings and time. | A working mechanism and honest accounting of every additional postulate |

Keep textbook implementations as controls. Identify imported formulas and derivations, even when independently reimplemented. Matching a known result can demonstrate consistency or a shorter derivation. Physical novelty needs additional evidence.

The repo requires a coherent theory per row. Experimental fragments can coexist in the search archive. Promote a combination into Aylott only when one common set of assumptions explains why its parts belong together. A dispatcher picking a favorite theory by eval ID would violate that rule.

## Round 1 · Suggested portfolio

Give each worker one question, a baseline commit, scoped write access, a fixed budget and a disconfirmation test. An initial budget of one hour or 20 scored proposals per worker, whichever comes first, is a planning estimate. Record actual usage and adjust after the pilot.

| Branch suffix | Assignment | Evidence to return |
|---|---|---|
| `contrast` | Infer one Innsbruck switch-pair curve from the other three. Rotate the missing pair. | All 21 predictions per omitted pair, residuals and calibration uncertainty. Compare independent and factorized contrast fits. |
| `junction` | Replace dense GHZ storage with the two complementary polarization patterns. | Probability agreement for every small-case outcome, perturbed angles and measured memory growth. State the family for which compression works. |
| `phase` | Make projected displacement generate the two-end results directly. Try extending it to four ends. | Disable C3 in the tested path. Report exactly which predictions survive and what additional rules enter. |
| `split` | Apply one common splitter operation to delayed choice and pulsed coincidence. | Predictions for both tasks, including any abstention, with a diagram of shared and experiment-specific operations. |
| `challenge` | Try to distinguish or invalidate the candidates. Work independently from their authors. | Smallest counterexample, misleading metric or proposed new measurement. |

**Useful leads.** The Innsbruck hypothesis gives V00 × V11 = V01 × V10. A retrospective reconstruction predicted each omitted contrast within 0.003 of the full calibration fit. Treat that scan as explored. For the analog readout, fix A at 0° and compare B at 0° and 45°. With the proposed symmetric phase density the ideal chance that A's absolute projection exceeds 1/√2 changes from 70.71% to 50%. If locally observable, that contradicts universal no-signaling. This is a model check, not an observed signal. The original binary records cannot settle it.

## Branch and evidence workflow

1. **Freeze.** Record the base SHA, environment, dataset hashes, eligible evals, calibration policy, score definitions and budget. Include a simple failing control and a reference implementation. Keep future validation data separate from search feedback.
2. **Isolate.** Each worker gets its own branch and Git worktree from that SHA. Run inside its worktree. Keep the same theory name. Never share a writable results directory between workers.
3. **Explore.** Commit a reproducible starting point, a change and its cleanup separately where practical. Keep discarded ideas with useful counterexamples. Report every candidate tried, including failed fits and data-driven choices.
4. **Compare.** The PM collects immutable run records keyed by commit. The reviewer reproduces finalists in clean worktrees and challenges claims with withheld settings, parameter removal and alternative representations.
5. **Recombine.** Create a synthesis branch from the same base, list parent commits and port only the ideas under test. Run each parent alone, both together and the combination with each proposed shared component disabled.
6. **Decide.** Promote, retain, revise or retire each candidate. Keep archived commits reachable. Only the integration owner updates the canonical version and shared board.

### Example launch from the repository root

Use a committed baseline containing the intended Aylott files. Git worktrees do not inherit uncommitted edits. Supply a Python environment and dataset paths that pass the repository checks in each worktree.

```sh
base=$(git rev-parse HEAD)
git worktree add -b aylott/r01/contrast ../aylott-r01-contrast "$base"
cd ../aylott-r01-contrast
./pe doctor
./pe list
./pe run -t aylott -e 'quantum/bell-*' -e 'quantum/ghz-*' --no-board
./pe run -t aylott -e 'quantum/*' --no-board
```

Repeat with unique branch and path names. Run the baseline separately. Use the same eval revision for comparisons. A skipped dataset or unsandboxed run must be visible. Keep probes enabled for evidence runs. Copy per-case results out before rerunning the same row. Preserve the full run under a PM-managed path such as `<archive>/<round>/<candidate>/<sha>/<run-id>/`. Git retains code. The archive retains run outputs, commands, flags and comparison records. A branch name alone cannot identify a result.

For integration, resolve version collisions, bump `version:` for the accepted theory change, update its README and declare all charges. Review the full affected scope. Follow the current repository process for a full run, including `tools/pre_run_sync.sh` before the run, `./pe run --record`, journal entry and independent review. Keep experimental dashboards separate from the official board.

## How to select without destroying diversity

Keep the official scores intact. Add an experimental comparison alongside them. Each candidate has a vector of ThingBadness measurements, all oriented toward lower cost. Compare candidates on the same declared challenges. Report gaps explicitly so a candidate cannot improve by silently shrinking its scope.

- Keep the Pareto frontier, meaning candidates for which no rival is at least as good on every measured dimension and better on one.
- Reserve search budget for structurally different candidates, even dominated ones, when they offer a concrete reuse experiment or distinct prediction. Preserve failed branches with a clear reason to revisit them.
- Count a shared implementation once, plus all adapters, constants and calibration. Charge each unique exception. Verify claimed reuse by removal and by asking the shared rule to predict an omitted case.
- Group candidates that agree on known observations. Preserve distinct mechanisms within a group. Where they disagree, seek the cheapest feasible measurement with a difference large relative to expected uncertainty.
- Keep an untouched final test when available. Label retrospective checks honestly. After disclosure, move that test into the development pool and find fresh evidence for the next round.

## PM deliverables and exit criteria

| Deliverable | Acceptance test |
|---|---|
| Baseline and candidate register | Each row resolves to a commit, input set, environment, budget, run record and owner. |
| Parallel pilot | At least two alternatives can run simultaneously and reproduce independently without overwriting evidence. |
| Reuse comparison | One shared abstraction competes against independent implementations on equal coverage. Removing it quantifies what it contributes. |
| Adversarial review | A second worker reproduces the strongest result and documents a counterexample or the strongest attempted invalidation. |
| Reusable agent skill | Passes the behavioral tests in the companion brief on an unfamiliar eval. |
| Decision memo | Identifies what changed, what stayed tied, what failed, which branches survive and the next distinguishing test. |

**Success for the pilot** is a reliable search process plus a measured gain or a sharply bounded failure. A discovery that an attractive abstraction saves no information is a useful outcome. The longer-term test is whether the best-ranked candidates require fewer new assumptions to predict experiments nobody used to design them.
