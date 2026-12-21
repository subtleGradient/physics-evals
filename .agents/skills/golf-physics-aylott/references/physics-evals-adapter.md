# Adapter: physics-evals and the aylott row

Repository: physics-evals (github.com/subtleGradient/physics-evals). Run everything from the repository root.

## Read first

`theories/aylott/AGENTS.md`, `README.md`, `theory.yaml`; the selected `evals/<pack>/<id>/eval.yaml`; `docs/SCORING.md`,
`docs/WRITING_A_THEORY.md`, `docs/PROTOCOL.md`, `docs/PROCESS.md`, `docs/DECOMPOSITION.md`. The row brief
`theories/aylott/physics-golf-skill-brief.md` and plan `aylott-project-plan.md` are the source of this skill.

## Rules of the row

- Permanent name `aylott` on every branch; a theory change bumps `version:` and is described in git history.
- One coherent physical basis per official row; declare lineage and any permitted borrowing (`docs/DECOMPOSITION.md`).
  A dispatcher choosing a favourite theory by eval ID violates this.
- Evaluation code and data stay fixed. New evals are commissioned separately by the PM.
- The `blessed` tag marks reference models; it gives no fitness credit.
- Lean 4 (v0.2). Compute by the mechanism (`Aylott/Medium.lean`: arc integrals over the hidden phase), never by typing
  closed-form quantum formulas; closed forms are independent checks only. Keep apparatus fitting (`Apparatus.lean`)
  and observable adapters (`Bell.lean`) identifiable. Laws as theorems on integers (`Laws.lean`, `Balance.lean`);
  numerical facts in `derivations/Check.lean`, labelled checks. Bend implementation archived (`derivations/TOMBSTONE-bend.md`).

## Commands

```sh
git rev-parse HEAD
./pe doctor
(cd theories/aylott && lake build && lake build check && .lake/build/bin/check)   # creates theories/aylott/.lake (untracked); remove if you made it
./pe run -t aylott -e 'quantum/bell-*' -e 'quantum/ghz-*' --no-board
./pe run -t aylott -e 'quantum/*' --no-board
./pe run -t aylott --no-board                       # all evals, ~10 s; shows any pack claimed by answering
./pe scan                                           # literals equal to scored numbers
.venv/bin/python .agents/skills/golf-physics-aylott/scripts/row_scorecard.py aylott quantum-theory \
    --group 'aylott:proofs=Aylott/Laws.lean,Aylott/Balance.lean' --json OUT.json --markdown OUT.md
python3 .agents/skills/golf-physics-aylott/scripts/compare_answers.py PARENT CANDIDATE --answered-only
```

Keep probes on for evidence runs. `results/` is untracked and overwritten per row: snapshot `results/<row>/` first
(tar it into the evidence bundle). Report sandbox (`./pe doctor`: Seatbelt on macOS), data availability, attribution
flags, and the scores of equivalent published rows (`quantum-theory` for the Bell/GHZ evals). Compare charged
source only under one harness revision: since `5f8032ad` Markdown is free (not staged); since `828a3c3d` Lean
comments are stripped before charging. Report proof code, fitted quantities, declared choices and runtime separately.

## Harness facts learned the hard way (2026-12-20 test run)

- `theory.discover()` **skips `theories/_tmp_*`** although `.gitignore` lists that pattern. For an ablation, copy the row
  to `theories/_golf_ablate_<what>/`, set `name:` to the directory name, change one thing, `./pe run -t … --no-board`,
  compare, then delete the directory, `results/_golf_ablate_*` and `.cache/{stage,build}/_golf_ablate_*`. Do not
  rebuild the board while it exists. Names starting `_` are fixtures: their *own-pass* counts are not comparable to
  real rows (seen: the proof-free aylott fixture got 1 own pass that aylott does not); use them for answers and bits only.
- `harness.scoreboard.build()` writes `scoreboard/`; `row_scorecard.py` redirects `paths.SCOREBOARD` to a temp dir.
  The board reads all rows' results on disk; other rows reflect their last run (state that).
- Everything readable in the row directory except `*.md` is staged and charged, notes included (`upstream/*.json`,
  `.tex`). Leave-one-out bits find it; ablation proves it unused.
- An abstention is a **TODO** only if its reason *starts* with `todo:`. aylott v0.2's `Aylott/Bell.lean:263` emits
  `"<observable>: todo, as theories/aylott (its modules/todo.py …)"`, which points at a deleted Python file and reads
  as a **gap** (v0.1 showed 3 TODO). Strict side unchanged (both count as fails); labels and the stale pointer are wrong.
- Fit-rank probe counts what it can: aylott Munich 4, Innsbruck 5 (probe ceiling → `fits-many-numbers`; README
  declares 7), NIST/GHZ none measured. Report declared and probed counts side by side.

## Aylott v0.2 reference case (regression fixture; recheck the parent before ranking)

| Evidence | What a worker should recover |
|---|---|
| Mechanism | C4 executes the projected-displacement rule and transports the selected port. C5 assigns an end with other ends still free to a principal axis; it replaces C3 in the six postulates (C1, C2, C4, C5, A1, A2). Hidden distribution depends on the settings (measurement independence given up). |
| Five sandboxed passes | Munich, Innsbruck, NIST, Delft, four-photon GHZ. Delft is diagnostic (`counts: false`). Munich is a marginal PASS with `insensitive`; Innsbruck carries `fits-many-numbers`. |
| v0.1 comparison | `derivations/c4_baseline_v01.json`: 97 of 98 scalar answers agree within 6.1e-9. `derivations/07_output.txt`: NIST R 1.09613545 → 1.08808314 when broken ends become independent; both PASS. Keep the old rule as a control. |
| Cost | 2 declared choice bits (Innsbruck contrast rule; NIST broken ends). Fitted: Munich 4, Innsbruck 7, GHZ 1 contrast inferred from supplied products. |
| Measured 2026-12-20 at `cc0d049f` | description 75,938 bits; knob bits 2; own firm passes 0 (Munich/GHZ identical to quantum-theory; Innsbruck/NIST "not told apart"); quantum-theory control: 6/7 firm at 54,976 bits. |

## What the proofs establish (ideal maximally coupled strings on integer grids; nonnegative mass, positive total)

| Result | Follows | Open |
|---|---|---|
| `bothBalanced` | equal weights on opposite anchors give 50/50 at each end for any admissible cumulative profile | fair singles cannot select the Lambert profile; a stretched string can have biased singles and still not signal |
| `ordersAgree` | an odd antiderivative F of the density suffices for Ψ± to give the same four joint cells in either order | averaging two orders alone guarantees no such equality; test each order separately |
| `scanJoint` | same symmetry, ideal Ψ− at settings 0 and q+d: 2·P(++) = mass fraction from −q to d (q quarter turn, −q ≤ d ≤ q) | a finite noisy scan constrains cumulative mass at sampled offsets only; a density between them needs extra assumptions |

Numerical comparisons: `derivations/Check.lean`, errors in `derivations/check_output.txt` against declared
tolerances. Outside the proofs: Float accuracy, stretched strings, GHZ junctions, analog readouts.

## Suggested branches

| Branch | One question | Return or disconfirm |
|---|---|---|
| `derive-c5` | Can first-end probabilities be derived from Lambert spreading, transport and order agreement? | Leave the first-end law unknown but dependent only on its own setting and preparation; compare diagonal vs H/V clamp, then arbitrary settings; derive the weights or exhibit competing laws; distinguish a unique binary law from a unique hidden mechanism. |
| `inverse-lambert` | How much of the phase distribution can a scan recover? | Recover a synthetic profile first. For Innsbruck (`evals/quantum/bell-photons-innsbruck-1998/eval.yaml`) fit voltage→angle and contrast on calibration rows only; compare profiles on withheld rows with uncertainty. This scan is retrospective (explored). |
| `derive-lambert` | Can continuum dynamics produce the inferred profile? | Equations, boundary conditions, sampling rule; vary the preparation; check the density was not already in the sampling rule; predict a new configuration before seeing it. |
| `readout` | Could a lab observe the proposed drive margin? | Test bit and magnitude jointly under remote setting changes; all-trial discriminator with detector inefficiency, missing readings, noise. A signal rules out that readout under no-signalling. |
| `todo-labels` (cheap) | Restore TODO labels | Make `Bell.lean` reasons start `todo:` and drop the `modules/todo.py` pointer; expect TODO 3, gap 0, no answer change. |

## Two tests for the readout branch (ideal-model calculations; extra assumption: an instrument reads the drive margin |cos(phase − anchor)|)

1. **Keep every herald.** Ψ− sampler in `derivations/10_c4_margins_signalling.py`; independent equiprobable
   A ∈ {0°, 45°}, B ∈ {−22.5°, +22.5°}. Score opposite bits except at (45°, −22.5°), which needs equal bits. Each lab
   keeps its bit if its margin > 1/√2, else A reports 0 and B reports 1. Reproduce 85.36% before recoding and 92.68%
   after. Explain which assumption lets both ends recognise the same high-margin trials.
2. **Check the local record jointly.** Extend the margin to each Lambert draw in the ideal intact stretched pair
   (`derivations/07_c4_stretch_nist.py`), both orders averaged equally. Fix A at −25.9°, switch B from −4.2° to +25.9°
   from vertical. Before losses A passes 23.79% and has high margin on 70.71% under either setting, yet the fraction
   with **both** moves 8.72% → 10.81%. Reproduce or refute before calling the readout safe.
