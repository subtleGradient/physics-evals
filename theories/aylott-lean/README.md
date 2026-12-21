# aylott-lean

This row is the C4 version of [theories/aylott](../aylott/) (entanglement as one continuous elastic medium),
written in Lean 4. It is the same physics as the Bend row, implemented a second time so that the two
implementations can be compared, as [theories/bohr-lean](../bohr-lean/) repeats theories/bohr. The design it
implements, with every formula and fit, is
[theories/aylott/derivations/C4_DESIGN.md](../aylott/derivations/C4_DESIGN.md). Its postulates are C1, C2,
C4, C5, A1 and A2. C3 is gone: nothing squares a coupling.

## The mechanism, as run

- **The primitive.** Each end reports the sign of cos(φ − port). Its phase φ is spread by projected
  displacement (Lambert: density ½cos(φ − anchor) on the half-circle about an anchor). The probability of
  either sign is the integral of that density over an arc. The density is ±cos between breakpoints, so the
  integral is exact: a difference of sines at the breakpoints. This is `lambertMass`, and its port derivative
  (the density at the moving breakpoint, by the Leibniz rule) is `lambertMassDPort`. Both are in
  `Aylott/Medium.lean`.
- **The chain.** The coupling is stored as product patterns. For each clamping order:
  - Each end but the last is alone (C5). It is Lambert about a principal axis, with that axis's share of the
    coupling's energy, and its clamp contracts the coupling.
  - The last end is Lambert about the force ∂U/∂u at the clamps.

  All orders are averaged: 2 for a string, 4! for the four-leg junction. A broken medium (A1) is its ends
  alone. Phasors are pairs of complex numbers; their great-circle angle on the phase sphere feeds the same
  circle integral.
- **The circle form.** For Ψ∓ strings (Munich, Delft, Innsbruck), the chain on the experiment's great circle
  is `stringCircle`. It returns E with ∂E/∂ψ_A and ∂E/∂ψ_B (the transport slope ±1). It agrees with the
  phasor chain to 1e-15 (`derivations/check_output.txt`).
- **Fits (A1)** are in `Aylott/Apparatus.lean` and `Aylott/Bell.lean`.
  - Munich: a profile over η (V is linear, so it has a closed form), then Levenberg–Marquardt on (V, η) with
    the analytic Jacobian. The prediction's σ is from the covariance (JᵀWJ)⁻¹.
  - Innsbruck: v0.1's 384 starts, then Levenberg–Marquardt on seven numbers with the analytic Jacobian.
  - All arithmetic is Float (F64).
- **Answers are written out as exact decimals.** Every binary float is a finite decimal, and Lean's
  `JsonNumber.fromFloat?` rounds to six places, which moved Munich's χ² in the fourth digit.

## Layout

| file | what |
|---|---|
| `Main.lean` | the protocol over JSON lines (`Lean.Data.Json`, part of the toolchain) |
| `Aylott/Medium.lean` | signs, the Lambert arc integral, the circle form with derivatives, phasors, patterns, the chain, ends alone, media |
| `Aylott/Apparatus.lean` | linear solve, Levenberg–Marquardt, prediction σ |
| `Aylott/Bell.lean` | `bell.correlations`, `bell.ch_ratio`, `bell.correlation_scan`, `ghz.fourth_correlation`; the six todo observables of theories/aylott abstain |
| `Aylott/Laws.lean` | theorems, checked by every build |
| `derivations/Check.lean` | numerical checks (`lake build check && .lake/build/bin/check`), not charged |

## Laws proved (Aylott/Laws.lean, no Mathlib)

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

Checked numerically (`derivations/check_output.txt`), not proved:

- Circle form = chain.
- Analytic derivatives = central differences (≤1e-9).
- Order spread ≤1e-16 for strings, the stretch and the junction.
- Joint laws sum to 1.
- No signalling: singles of ½ for Ψ± and the junction, and the stretch's singles independent of the far
  setting.
- Junction products +1, +1, +1, −1.

## Results (./pe run -t aylott-lean -e 'quantum/bell-*' -e 'quantum/ghz-*', 2026-12-20)

| eval | verdict | χ² / dof | vs c4_baseline_v01.json |
|---|---|---|---|
| bell-atoms-munich-2016 | PASS [insensitive] | 21.135 / 8 | answers within 5e-10 (the design's figure) |
| bell-spins-delft-2015 | PASS | 5.793 / 4 | 3e-16 |
| bell-photons-nist-2015 | PASS | 1.096 / 1 | R = 1.0880831389 under "ends alone" (v0.1's 1.0961 used the common-pattern rule; charged 1 bit) |
| bell-photons-innsbruck-1998 | PASS [fits-many-numbers] | 93.801 / 84 | 6e-9 |
| ghz-four-photons-2003 | PASS | 1.539 / 1 | 1e-16 |

Knob bits: 2, both declared charges. The code carries no literal with two significant digits: π is
`Float.acos (-1)`, and a degree is π/(2·90).
