---
name: golf-physics-aylott
description: Physics golf. Find, test, simplify and recombine executable predictions of physical observations, scored as a ThingBadness vector (lower is better on each axis) instead of one number. Use when asked to golf a physical model or theory row, score or compare rows (for example aylott against another theory), find alternative predictive programs, remove assumptions, discover shared primitives, ablate a mechanism, design a discriminating test, or return a worker report for a physics-golf branch. First adapter is theories/aylott in physics-evals; the method is independent of it.
---

# Physics golf (first adapter: aylott)

Treat observed behaviour as executable challenges. Search for elegant solutions to single challenges, keep
several explanations alive, and ask which combinations reduce the total information needed to predict everything
covered so far. Repeated abstractions are candidates for physics.

**Two rules that override taste.**

1. **Preserve the vector.** Report every ThingBadness axis with its unit and method. Never collapse it to one number;
   derived ratios (bits per pass) are labelled derived. Unknown is `—` with a reason, never 0. Zero means a measured absence.
2. **Never let attractive code erase contradictory data.** Keep honest failures. Keep Tom's elegance judgments
   visible next to measured results, labelled as judgments.

The best combined solution can be made of parts that each lose alone: keep a component that loses every single
comparison if it could replace several independent rules, then rebuild without it and measure what must be put back.

## Inputs (recover what is missing from the checkout; state assumptions that affect comparability)

| Input | Means |
|---|---|
| Assignment | question, role (worker / reviewer / integrator / PM), candidate ID, parent commit(s), writable scope |
| Challenge | eval IDs, observables, units, allowed inputs, calibration, data split, baseline |
| Search constraints | open mathematical search, or a named physical premise (e.g. continuum mechanics) |
| Budget | wall time, candidate evaluations, compute; stop at it |
| Evidence policy | frozen scorer revision, allowed feedback, protected tests, archive destination |

## Operating loop

1. **Map the observation.** What was changed, what the apparatus recorded, which events were selected, what the
   scorer computes. Trace every supplied quantity to its source. Flag labels or preprocessing that already encode the answer.
2. **Reproduce the parent.** Pin code, scorer, data (`git rev-parse HEAD`). Snapshot existing results *before*
   rerunning. Check that a deliberately bad predictor fails. Find the smallest informative residual, missing observable or unneeded input.
3. **Propose rivals.** At least one materially different representation. State how each could fail.
4. **Implement one change.** Deterministic where possible; record seeds, convergence, sampling error. Separate physical
   rule, measurement model and apparatus calibration.
5. **Invalidate.** Perturbations, withheld configurations, simpler baselines, parameter deletion, unit changes,
   **ablation** (remove the mechanism, rerun, `scripts/compare_answers.py`). Declare every exposure to scored data that guided a choice.
6. **Refactor across challenges.** Extract a repeated relation, delete local copies, charge the definition once and
   each adapter separately; remove each candidate abstraction in turn.
7. **Archive and return** with `assets/worker-return-template.md`: full vector, deltas from parents, unresolved
   claims, code SHA, reproducible next experiment. Keep best surviving alternatives and useful failures.

## Scoring a row or comparing rows (the common request)

1. Snapshot `results/<row>/` into the evidence bundle; then `./pe run -t <row> --no-board` (probes on; all evals, so
   "claimed by answering" is visible). Never `./pe run` without `--no-board` and never `--record` unless you are the integrator.
2. `.venv/bin/python .agents/skills/golf-physics-aylott/scripts/row_scorecard.py ROW [ROW...] --json … --markdown …`
   gives the harness's own scope tallies, description length, flags and a ThingBadness vector, plus a per-file
   leave-one-out bit table, without touching `scoreboard/` or `index.html`. Add `--group ROW:LABEL=glob,…` for proof
   files, notes, adapters.
3. Include the **published equivalent** as a control (for aylott: `quantum-theory`); report twins.
4. Ablate the biggest suspicious leave-out savings (temporary fixture row, see adapter) and prove answers unchanged.
5. Fill manual axes: postulates, fitted quantities (declared vs probe), unsupported claims.
6. Compare only on comparable measurements. **Rows with disjoint scopes have no matched challenge**: dominance is
   then only on the board's own-scope shares and description length; say so explicitly.
7. Record with `dated-log-notes` (bundle: index note + `raw/` + `normalized/`), Source backlink to the brief or row.

Details: [scoring guide](references/scoring-guide.md) (ThingBadness, reuse arithmetic, selection, claim labels,
assumption audit) · [physics-evals adapter](references/physics-evals-adapter.md) (commands, harness quirks, aylott
v0.2 reference case, proofs, branches, readout tests) · [parallel search](references/parallel-search.md).

## Claim labels (every claim gets one)

**observed · assumed · fitted · proved · numerically checked · predicted.** A Lean theorem about an exact model on an
integer grid and a Float benchmark pass answer different questions; connect them by a named comparison or error
bound and say what lies outside the proof.

## Hard validity checks (fail the comparison, not the theory)

Data leakage, altered scorer or eval files, malformed predictions, unsandboxed runs, comparisons across harness
revisions, results overwritten without a snapshot, scope silently shrunk. A smaller fit chosen after a failed scored
run is logged as search history and needs fresh validation before any claim of confirmation.

## Do not

- credit discovery for an answer hidden in a coefficient, a lookup, or a shared function branching on eval identity;
- count an unrun interpretation as a mechanism (ablate it);
- average two orders/branches and claim order independence (report cell differences first);
- check no-signalling on marginals only (test the **joint local record**: bits, magnitudes, timing, missing readings);
- edit `evals/`, `harness/`, data, or another row; publish or push. Coordinate shared writes with the PM.

## Acceptance fixtures

`fixtures/cases/*.yaml`: the brief's ten behavioural tests plus cases harvested from real runs. Run a fixture by
giving its `prompt` to a fresh worker with this skill and grading `expected.hard_checks`.
