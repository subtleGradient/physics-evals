# aylott: entanglement as one continuous elastic medium

**Naming and versions.** The row is `theories/aylott`, one directory for good. A change to the theory
bumps `version:` in `theory.yaml` and is described in git history; earlier versions are reached by their
commits. Until 2026-12-20 this directory was `theories/continuum`.

- **0.1** (2026-12-20, Python): C1–C3. Probabilities were shares of coupling energy, |U|² (C3). C4 was an
  interpretation and was not run.
- **0.2** (2026-12-20, Lean 4; first written in Bend 2, archived: [`derivations/TOMBSTONE-bend.md`](derivations/TOMBSTONE-bend.md)): C4 only. C3 is dropped and nothing squares a coupling amplitude. The
  measure runs as a *clamp-and-transport chain*, and one clause, C5, is added. The design is
  [`derivations/C4_DESIGN.md`](derivations/C4_DESIGN.md), checked numerically in derivations 06–11.
- **0.2.1** (2026-12-20) corrects the scope of the binary and analog claims and
  the protocol's TODO labels. The probability engine and all calibration rules remain frozen at 0.2.

Built in this repository on 2026-12-20 from the owner's challenge ("Can continuum mechanics explain quantum
entanglement?") and its hypothesis: a rotating field sampled by projected displacement.

**Result in one paragraph.** The challenge's measure is the two-end case of one rule. Each end reports the sign
of its hidden phase. The phase is spread by Lambert's cosine law (projected displacement) about an anchor:

- an end clamped while another end is still free is anchored on a principal axis of the medium;
- the last end is anchored on the direction in which the coupling drives it, given the clamps already made;
- the order of clamping is averaged.

On a circle Lambert's law *gives* Malus's law, so the Born rule is not an input. The one square left, the
odds of a stretched string's end alone, is forced by requiring the clamping orders to agree. The rule passes
all five Bell and GHZ evals with v0.1's verdicts and χ² (NIST moves 0.4σ under the broken-string rule chosen
here). The board credits no distinct firm pass. Three predictions match the quantum control to
roundoff. The Innsbruck and NIST answers differ slightly under different apparatus assumptions.

The model adds four things:

- a mechanism that gives up one Bell premise, measurement independence, through a two-time boundary value;
- numbers that exclude whole families of continuum models;
- a GHZ junction that is linear in storage (2n phasors, not 2ⁿ couplings);
- testable restrictions on the apparatus and proposed detector extensions (§8).

The anchors are exactly quantum theory's conditional states. The chain is a classical sampling of the Born
rule for these state families. The [gauntlet](../../log/2026/12/2026-12-20-2209-aylott-gauntlet-core/2026-12-20-2209-aylott-gauntlet-core.md)
finds a hard boundary. The frozen chain gives signalling singles for a three-term W input.
The supported strings and complementary junctions survive these tests.

## 1. The proposed physical reality, in plain English

When a source or a herald prepares two systems together, they are not two things. They are the two ends of
one piece of elastic medium, a string. The string runs from one atom back to the event that prepared it (for
Munich, the beam splitter where the two photons met) and on to the other atom. Each end can move sideways. Its
displacement is a director, a direction without an arrow, like the axis of a polarizer. A spin-1/2 measured at
angle α in spin space is the end of a director at α/2. That half is the doubled angle of the challenge.

The string is not floppy. Its gradient F carries a coupling energy that is linear in each end's displacement:

- **Ψ−** turns the director a quarter turn.
- **Ψ+** is the same string with one end seen in a mirror.
- **a|HH⟩ + b|VV⟩ (NIST)** stretches it by a along H and by b along V.

More than two systems are joined by a junction whose coupling has one factor per leg, stored as two product
patterns (|HVVH⟩ and |VHHV⟩ for the four-photon state).

An analyser is a clamp with two perpendicular ports, along and across. Each end reports the sign of a hidden
phase's projection on its clamp. The analysers clamp the ends in some order:

- An end clamped while another end is still free lies on one of the medium's principal axes, Lambert-spread
  about it.
- That clamp becomes a boundary of the medium and is transported through the coupling.
- The last end is driven by it: its phase is Lambert-spread about the force of the clamps already made.
- No order is preferred, so every order counts equally. The configuration is fixed by all the boundaries at
  once, as Hamilton's principle fixes a path by both of its endpoints.

This is where Bell's theorem is evaded: the hidden phases are not independent of the settings. The proposal requires
no faster-than-light communication. The checks concern outcome statistics (§6).

## 2. Postulates (6), free parameters (0) and fitted numbers (per eval)

| | postulate | used by |
|---|---|---|
| C1 | **Medium.** A prepared group is one continuous medium with n ends. Each end has a transverse displacement: a director, or a phasor for time-harmonic motion. An analyser is a clamp with two perpendicular ports (along, across). On the phase circle a director at θ is the point 2θ. A spin's analyser at α is a director at α/2. | all |
| C2 | **Coupling.** The preparation leaves a coupling energy linear in each end's displacement, stored as product patterns U = Σ_r w_r ∏_k ⟨u_k\|x_rk⟩. For a string these are the singular terms of its gradient; the four-photon junction has two patterns. C2 is used only to *transport a clamp*: the anchor of a driven end is the direction of ∂U/∂u at the clamps. It is never squared. | all |
| C4 | **Discreteness (run).** (i) Each end reports sgn cos(φ_k − ψ_k), with ψ_k its analyser's point. (ii) Each end's phase is Lambert-distributed about its anchor: density ½cos(φ − anchor) on the half-circle around it. (iii) An end clamped while another is free is anchored on its own port, on the axis C5 gives; the last end is anchored at ∂U/∂u_last. (iv) The order of clamping is averaged uniformly: a two-time boundary value, no end and no frame preferred. | all |
| C5 | **End alone.** An end clamped while another end is still free lies on one of the medium's principal axes at that end, Lambert about it. For the stretch, requiring the orders to agree fixes the principal-axis odds at σ_i²/Σσ_j² (07c). Uniform averaging alone does not imply agreement. With equal shares (Ψ±, every junction leg) the end is free, ±1 evenly. | NIST non-trivially |
| A1 | **Apparatus.** A fraction V of media are intact. A broken medium is its ends alone: C5 at each end, independently. The second laboratory's axes may be turned by η. In a scan each analyser holds its end with its own factor; a slipped end is free. | where calibrated |
| A2 | **Detectors.** A passed end clicks with the detector's measured efficiency, whatever the hidden phase. There is no selection by phase. Backgrounds are additive. | NIST |

The model has no free parameters of its own (`parameters: []`) and no constants. The fitted numbers per eval
are:

- **Munich:** 2 per run (V, η), the same two that quantum theory draws.
- **Innsbruck:** 7 (turn per volt, three orientations, three hold factors). Quantum theory draws 8.
- **GHZ:** 1 (V), from the three given products.
- **Delft and NIST:** none.

Two charges are declared in `theory.yaml`, 1 bit each:

- The scan's contrast form was chosen after the first form failed (§7).
- NIST's broken-string rule, "ends alone", was chosen after both candidates' scores were seen (§5).

## 3. Derivations (all in `derivations/`, outputs beside them)

**v0.1 (01–05), still valid.**

- **01.** The challenge's measure ρ(φ|a,b) = (|cos(φ−2a)| + |cos(φ−2b)|)/8 gives P(A=B) = sin²(a−b). It
  reproduces the challenge's table, has singles ½ and handles Ψ+ with a mirror. Lemma (d): a Lambert half about
  ψ, read by the sign on β, is cos²((ψ−β)/2) on the circle *and* on the sphere.
- **02.** One shared phase stops working:
  - a junction under the sum measure has contrast (2/π)ⁿ⁻²;
  - a phase transported through a stretch signals.
- **04.** Contrasts against the data, and the local selection family (detection loophole) excluded.
- **05.** Measurement dependence: Hall's distance M = 0.61 at Munich's settings.

**v0.2 (06–11): C4 run as the chain.**

- **06.** The chain equals the challenge's measure for a two-end string (one shared phase), and the same holds
  for Ψ+ with a mirror. The exact arc integral `lm` and its moving-breakpoint derivative are checked against
  quadrature and against central differences (5e-10). Float32 error ≤ 2e-7. No signalling.
- **07.** The stretch:
  - (a) elliptical motion fails;
  - (c) the end-alone odds are forced to the energy share a²/(a²+b²), and any other odds make the orders
    disagree and signal;
  - (d) NIST's R under both broken-string rules.
- **08.** Junctions:
  - transporting the clamp gives contrast 1 for any n, against (π/4)ⁿ⁻² for a transported phase;
  - the chain matches v0.1's dense C3 up to n = 5 to 3e-16;
  - the phase-sum rule; the GHZ answer.
- **09.** The Munich, Delft and Innsbruck fits in float64 and float32, scored.
- **10.** The own-axis margin carries the far setting. The drive marginal alone missed a joint
  signal on stretched pairs (§8).
- **11.** A Bend F32 check of the arc primitive (from the archived Bend implementation).

## 4. Realization: what the hidden phases are, and the cost

- **The one primitive.** The density is piecewise ±cos, so every probability is an exact sum of sines at the
  breakpoints, `lambertMass anchor port sign` in [`Aylott/Medium.lean`](Aylott/Medium.lean). Its derivative with respect to a port
  is the density at the breakpoint that moves with the port. For an anchor that moves, multiply by the
  transport's slope (±1 for an isometric string).
- **The chain** ([`Aylott/Medium.lean`](Aylott/Medium.lean), `chain`, `chainOrder`).
  - Patterns are stored as phasors: 2n of them for n ends, not 2ⁿ couplings.
  - A read is the Lambert half read on the great circle through the anchor's and the port's Bloch points
    (lemma 01d). The angle is atan2(|a×b|, a·b), which needs no normalisation.
  - All n! orders are run and averaged. For a string that is 2 orders × 4 results; for the four-photon junction
    it is 24 × 16.
- **The circle form** ([`Aylott/Medium.lean`](Aylott/Medium.lean), `stringCircle`). The same chain on the meridian of one
  experiment, with derivatives, for the fits. The Ψ− transport is μ → μ+π. Ψ+ is that transport reflected at
  the second end.
- **Cost.** The anchors are quantum theory's conditional (steered) states. The chain is a sequential sampling
  of the Born rule. The n = 2 case is the choice method of Degorre, Laplante and Roland
  ([arXiv:quant-ph/0507120](https://arxiv.org/abs/quant-ph/0507120)). Its cousins are one-way-communication
  simulations, where the communication is replaced here by the two-time boundary value.
- **What is still postulated.** The weight (projected displacement) is not derived from equations of motion.
  This is the challenge's open target, and it stays open.

### The change from C3 to C4 (0.1 → 0.2)

| | 0.1 | 0.2 |
|---|---|---|
| probability | share of coupling energy \|U(e₁..eₙ)\|² (C3, the pure-state Born rule) | exact Lambert arc integrals in a clamp-and-transport chain (C4, run) |
| junction storage | dense 2ⁿ tensor | 2n phasors (two patterns) |
| stretched string | C3 directly | C5: odds forced by order-indifference |
| broken NIST string | one common pattern, odds a²:b² (branch on a degenerate frame) | ends alone, each on its own C5 law (one rule, continuous as a → b) |
| postulates | C1, C2, C3, C4 (not run), A1, A2 | C1, C2, C4, C5, A1, A2: all run |
| language | Python (numpy, scipy) | Lean 4, Float (f64), no Python (a Bend 2, F32 version gave the same verdicts; archived) |

## 5. Experimental results and residuals

Run with `./pe run -t aylott -e 'quantum/bell-*' -e 'quantum/ghz-*' --no-board` (2026-12-20, v0.2):

| eval | verdict | χ² / dof | residuals z | answers vs 0.1 |
|---|---|---|---|---|
| bell-atoms-munich-2016 | PASS | 21.13 / 8 (2.7σ) | Apr +0.44 +0.53 −0.21 +0.25; Jun **+3.22** −2.11 −0.32 +2.37 | 5e-10 |
| bell-spins-delft-2015 (not counted) | PASS | 5.79 / 4 | +0.29 +1.85 +1.47 −0.35 | 3e-16 |
| bell-photons-nist-2015 | PASS | 1.10 / 1 | −1.05 (R = 1.0881 ± 0.017) | R moves −0.0081 (ends alone) |
| bell-photons-innsbruck-1998 | PASS | 93.80 / 84 | max \|z\| 2.81 | 6e-9 |
| ghz-four-photons-2003 | PASS | 1.54 / 1 | −1.24 (−0.80389 ± 0.0065) | 1e-16 |

- The June Munich tension comes from η differing between Ψ− and Ψ+ (04A). Any theory that uses the other state
  as calibration inherits it.
- The fits: Munich V = 0.7835 and η = −5.31° (April), V = 0.7317 and η = +5.85° (June). Innsbruck's calibration
  χ² is 102.89.
- Double precision throughout; the archived Bend (F32) version moved no answer by more than 1.3e-6.
- The theory's own run time is under 0.1 s in all (the Innsbruck fit: 384 starts and LM in 0.07 s); a clean `lake build`, which also checks the theorems, takes about 6.5 s.

**Scan overlap.** One 35 V record appears in both halves of the historical split, exposing four of
84 scored correlations. The [retrospective audit](../../log/2026/12/2026-12-20-2206-aylott-one-stretch/2026-12-20-2206-aylott-one-stretch.md)
removes the duplicate from calibration and finds χ² = 95.84 on the same 84 targets.
This sensitivity check leaves the official split and score unchanged.

**The broken-string choice.** A1's broken medium can be read two ways, and they differ only on NIST:

- **"Ends alone"** (each end on its own C5 law, independently). R = 1.0881, z = −1.04.
- **"One common pattern"** (v0.1). R = 1.0961, z = −0.64. It needs a branch: an unstretched string has no
  principal frame.

Both scores were seen before choosing. "Ends alone" was chosen on golf grounds (one rule, no branch,
continuous as a → b), and it scores worse. It is charged 1 bit.

## 6. Bell's premises: which this model keeps

| premise | here |
|---|---|
| Outcome determinism / outcome independence | **kept**: each result is the sign of its end's phase on its own clamp |
| Parameter independence (no influence of the far setting on a result) | **kept** |
| No signalling (binary results) | **for the supported strings and complementary junctions**. In every order the first end reads a law of its own port alone, and every order gives one joint law: for the stretch only at the energy-share odds, which this forces (06, 07c, 08b; derivations/check_output.txt). The minus read-out is the plus read-out of the port turned half a turn (Aylott/Laws.lean `minus_is_turned_plus`, proved). For Ψ± each end's marginal of ½, in every order and for every pair of settings, is proved on the integer grid (Aylott/Balance.lean `bothBalanced`). |
| No signalling (analog records) | **required of the whole record**. The own-axis margin fails (10a). On an unequal stretch the bit jointly with a drive threshold can also fail (§8). |
| Settings free, from independent random number generators | **kept**: the generators are untouched and have no common past with the phase |
| No post-selection (event-ready tests) | **kept**: every heralded event counts. A2 forbids selection by phase. |
| **Measurement (statistical) independence** ρ(λ\|a,b) = ρ(λ) | **given up**: the anchors depend on the clamps, which are later boundaries of the medium (two-time boundary value). It is retrocausal in Price's and Wharton's sense, not superdeterministic. Hall's M = 0.61 for strings (05). |
| Lorentz invariance of the statistics | the binary algorithm has no preferred clamping order. Lorentz covariance of a field equation remains open |

## 7. Unsuccessful approaches and what invalidated them

| approach | what killed it | where |
|---|---|---|
| Uniform rotating phase, sign read-outs (the challenge's "simplest alternative") | A linear correlation, so S ≤ 2 and R ≤ 1. Munich's S = 2.24 and NIST's R = 1.109 exceed these. It is a local model. | Bell; the `local-hidden-variables` row |
| Elliptical motion x = α cos φ, y = β sin φ, one shared phase, total projected displacement | Singles are pinned at ½ by the half-turn symmetry, and the best R over β/α is 0.738 (measured 1.109 ± 0.020). **FAILS.** | 07a |
| One phase transported pointwise through a stretch (with Jacobian) | Signals, and misses the source's singles. | 02B |
| End-alone odds linear in the stretch, p = a/(a+b) (or ½) | The orders disagree (by 0.11, or 0.32) and Alice's singles move with Bob's setting. Only the energy share works. | 07c |
| The challenge's sum measure on an n-leg junction (the naive four-leg measure) | κ = (2/π)ⁿ⁻² = 0.41 at n = 4, 32σ from GHZ. It is below the local bound of ½. | 02A |
| Chain transporting *phases*, not clamps, through the junction | κ = (π/4)ⁿ⁻² = 0.617 at n = 4. | 08a |
| Local selection at detectors, weight ∏\|cos\|ᵖ | Event-ready tests select before the settings exist. Where fair sampling is open, no p fits both Innsbruck and GHZ. | 04B |
| One common contrast for the Innsbruck scan (the first A1) | **FAIL**, χ²/dof 3.42 on the scored rows. Replaced by one factor per analyser (charged 1 bit). | `./pe run`, commit 9ea83071 |
| Analog margins as in 03 (own-axis margin, setting-dependent correlation between sites); 0.1's first prediction | It implies signalling: with A at 0, P(margin > 1/√2) is 0.707 for B parallel and 0.500 for B at 45° optical. **Withdrawn** in that form and replaced by the tests in §8. | 10a |

Why n = 2 is special: one Lambert spread transported rigidly is still one Lambert spread. A junction would add
n − 1 of them; only transporting the clamp keeps the driven end's spread single.

## 8. Detector and apparatus tests

1. **Own-axis margin.** In the ideal model of 10a the fraction above 1/√2 moves from 70.7% to
   50.0% as the remote setting turns from 0° to 45° optical. A faithful record of that threshold
   would signal. A null result leaves many possible instrument responses.
2. **Drive and sign together.** Keep every trial of an ideal intact pair with the NIST stretch.
   Set Alice to −25.9° from vertical and switch Bob from −4.2° to 25.9°. Alice's pass rate is 23.79%
   and the fraction with drive above 1/√2 is 70.71% at either setting. But the chance of **both**
   changes from 8.72% to 10.81%. This excludes a faithful joint readout under no-signalling.
   These are model calculations before losses. The binary rule specifies no analog detector.
   The equal margins of 10b use a shared draw. Independent draws give different results with
   the same binary law. See the [joint-record tests](../../log/2026/12/2026-12-20-2207-aylott-r01/readout/README.md)
   for noise, erasure, missing trials and the conditional detector theorem.
3. **One contrast per run, factorised contrasts.** The Ψ− and Ψ+ samples of a run share one contrast, and a
   scan's contrasts factorise, V₀₀V₁₁ = V₀₁V₁₀. The historical fits motivate a [whole-curve test](../../log/2026/12/2026-12-20-2207-aylott-r01/apparatus/README.md).
   Three switch pairs overpredict the fourth at 32 of 41 points on the old scan. That pattern was
   found retrospectively. A quantum model can use the same apparatus constraint.
4. **Noise of a stretched source.** A broken string loses its H/V correlation together with its diagonal
   coherence. The HV-basis coincidence contrast is V + (1−V)(a²−b²)² ≈ 0.9989 at NIST's V = 0.996, not 1. This is
   a 1e-3 effect, and quantum theory allows either.
5. **Junction contrast against the number of legs.** An intact junction has contrast 1 for any number of legs,
   so the intact fraction alone sets the measured contrast. The naive measures fall off as (2/π)ⁿ⁻² and
   (π/4)ⁿ⁻².

## 9. Implementation (Lean 4)

Built by `lake build` (the harness runs it sandboxed); the protocol uses `Lean.Data.Json` from the toolchain.
Numerical checks: `lake build check && .lake/build/bin/check` (output in `derivations/check_output.txt`).

| file | what |
|---|---|
| `Main.lean` | the protocol over JSON lines (`Lean.Data.Json`, part of the toolchain) |
| `Aylott/Medium.lean` | signs, the Lambert arc integral, the circle form with derivatives, phasors, patterns, the chain, ends alone, media |
| `Aylott/Apparatus.lean` | linear solve, Levenberg–Marquardt, prediction σ |
| `Aylott/Bell.lean` | `bell.correlations`, `bell.ch_ratio`, `bell.correlation_scan`, `ghz.fourth_correlation`; the six unfinished observables abstain with the required `todo:` prefix |
| `Aylott/Laws.lean` | theorems, checked by every build |
| `Aylott/Balance.lean` | exact balance for the Ψ± strings (contributed by Tom Aylott), checked by every build |
| `derivations/Check.lean` | numerical checks (`lake build check && .lake/build/bin/check`), not charged |

**Proved** (`Aylott/Laws.lean`, no Mathlib, checked by every build, including the harness's sandboxed one):

Lean cannot prove anything about Float arithmetic. So the arc definitions (`overlap`, `mass`, `offsetWith`)
are generic, and the laws are proved for the same definitions on the integers, with angles on a grid.

- **`mass_adjacent`, `readouts_tile`, `readouts_tile'`.** The plus and minus read-outs of one end split its
  Lambert half into two arcs that meet and cover it. So P(+) + P(−) is the half's whole mass, for every
  antiderivative of every density: the measure is normalized per end.
- **`overlap_inside`.** A read-out never takes mass from outside its end's spread.
- **`minus_is_turned_plus`.** The minus read-out is the plus read-out of the port turned half a turn. This is
  the half-turn symmetry behind each end's marginal of ½.
- **The order average (C4 iv).**
  - `orders_two`, `orders_count_*`, `orders_four_complete`, `orders_four_nodup`: there are 4! distinct orders
    of the junction, and each clamps every leg once.
  - `end_swap_string`, `leg_swap_junction`: relabelling any two ends maps the set of orders onto itself, so
    the average prefers no end (end-swap symmetry).
- **Sign facts:** `Sign.flip_flip`, `Sign.flip_ne`, `Sign.both_eq`.

**Proved** (`Aylott/Balance.lean`, contributed by Tom Aylott; integer grid, the ideal Ψ− and Ψ+ strings, any
integer antiderivative F; exact numerators over 2M² per order and 4M² for the order average; axioms
`propext`, `Quot.sound` only, printed by every build):

- **`bothBalanced`.** Every row and column of the order-averaged joint law is 2M² of 4M²: both ends are ½/½
  for any pair of settings, by the antipodal (half-turn) symmetry, and neither far setting enters.
- **`ordersAgree`.** With a reflection-symmetric density (F odd), the two clamping orders give the same joint
  law cell by cell, before any averaging.
- **`scanJoint`.** For Ψ− at settings 0 and q+d, the ++ cell is 2M·(F(d) − F(−q)): the correlation scan reads
  out the cumulative hidden-phase distribution. Within this family the correlation curve determines the
  density, so the cos² curve forces the Lambert |cos| density.

Not covered by these proofs: Float arithmetic, the stretch (non-maximal strings) and the junction (GHZ).

Checked numerically (`derivations/check_output.txt`), not proved:

- Circle form = chain.
- Analytic derivatives = central differences (≤1e-9).
- Order spread ≤1e-16 for strings, the stretch and the junction.
- Joint laws sum to 1.
- No signalling: singles of ½ for Ψ± and the junction (for Ψ± also proved on the grid, `bothBalanced`), and the
  stretch's singles independent of the far setting.
- Junction products +1, +1, +1, −1.

**Literals.** No charged literal: every numeric literal has one significant digit; π is `Float.acos (-1)` and a degree is π/(2·90).

**Bend 2 (archived).** 0.2 was first implemented in Bend 2 (F32) with the same verdicts; Lean replaced it for double precision, size (about 2.5× shorter), speed (about 10×) and a path to proofs over the reals. See [`derivations/TOMBSTONE-bend.md`](derivations/TOMBSTONE-bend.md).

## 10. Golf ledger

- **Postulates:** 6 (C1, C2, C4, C5, A1, A2), all run. v0.1 had 6, of which 5 were run (C4 was interpretation
  only). Quantum theory's row uses two (Q1, Q2) plus the same apparatus. On postulate count this row loses.
- **Fitted numbers:** 12 in all (Munich 4, Innsbruck 7, GHZ 1), against quantum theory's 13.
- **Knob bits:**
  - charged literals 0 bits (v0.1: 36.5; the archived Bend version 6.6);
  - declared charges 2 bits (v0.1: 1).
  - Markdown notes (AGENTS.md, CLAUDE.md and the two briefs) are free since the harness stopped charging `*.md`
    (they used to cost 87,192 opaque bits). Knob bits in all: 2.
- **Answers.** The [comparison](../../log/2026/12/2026-12-20-2207-aylott-r01/normalized/control.txt)
  finds maximum relative differences of 0.334% at Innsbruck and 0.735% at NIST. The other
  three common answers agree to within 1.1 × 10⁻¹³ relative.

## 11. Open

- Derive the projected-displacement weight from equations of motion.
- Write the medium for one emitter split by a beam splitter: the six TODO cells in `Aylott/Bell.lean`.
- Say what releases a clamped end (sequential measurements, contextuality).
