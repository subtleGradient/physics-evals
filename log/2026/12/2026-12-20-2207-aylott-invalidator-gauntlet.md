# Aylott invalidator gauntlet: strongest attacks first (2026-12-20 22:07)

Source: [[log/2026/12/2026-12-20-2150-hyperslice-evals-ho-hum-vs-badass/2026-12-20-2150-hyperslice-evals-ho-hum-vs-badass|hyperslice: ho hum vs badass]]
Also: [[theories/aylott/aylott-project-plan|aylott-project-plan]] · [[theories/aylott/derivations/C4_DESIGN|C4_DESIGN]] · [[theories/aylott/README|aylott README]]

**Decision (Tom).** Aylott started with the hardest case, entanglement from continuum mechanics. Keep that
posture: go after the strongest invalidators first, on the bet that a mechanism that survives the hardest attacks
can pick up the easy cells later. This note supersedes the climbing-the-ladder order (R1 to R7) in the source
note. Those rungs are still the destinations, and the gauntlet below sets the order in which they get attacked.

## Second round · 2026-12-21

[0.3 comparison, proofs and ablations](2026-12-21-1125-aylott-v03/2026-12-21-1125-aylott-v03.md)

- **A2 remains a kill for the 0.2 extension.** The 0.3 candidate adds joint
  prefix independence and agreement between orders, with a universal last-end
  response. This fixes the binary law on pure two-port tensors. W, Hardy and
  alternative encodings pass the synthetic checks. General mixed preparations,
  release of a clamp and physical dynamics remain open.
- **A5** now has a conditional [constraint on whole records](2026-12-21-1125-aylott-v03/derivation/record.md).
  Given the true sign, an extra record cannot reveal the last force if its
  response depends only on that force and full joint prefix independence holds.
- **A6** loses the factorial. The new six-leg GHZ table took 41.4 µs against
  48.1 ms. Ten legs took 0.776 ms in the candidate. The remaining full table
  and temporary H/V array both grow exponentially.

## First results · 2026-12-20

[Decision, evidence and replay](2026-12-20-2209-aylott-gauntlet-core/2026-12-20-2209-aylott-gauntlet-core.md) · [Pair and apparatus tests](2026-12-20-2207-aylott-r01/2026-12-20-2207-aylott-r01.md)

- **A1** survived for two distinct ends. Sequential clamps on the same end remain open.
- **A2** failed on W. One remote switch changes the third bit's rate by 4/45. The independent
  challenge found a second failure even with unique initial principal axes. Recomputing the
  residual axes repairs the tested cases at the price of a new rule, kept outside the row.
- **A5** rules out a faithful joint bit and drive readout for the ideal stretch under no-signalling.
- **B4** excludes the simplest linear displacement strain. The polarization eval distinguishes
  tensor-free classes from classes containing tensor modes. It cannot exclude a breathing
  admixture by itself. The field theory is still unspecified.

The original criteria below remain the record of what was proposed before testing.

## Ordering principle

Attack in order of dependency, and within each tier run the cheapest decisive test first.

1. **Gauntlet A: the core (C1, C2, C4, C5).** If C4 dies, there is nothing left to unify.
2. **Gauntlet B: the medium as a unified field.** These are the tests that killed every elastic aether from 1839 on.

Rules (from the project plan):

- Every attack is its own branch `aylott/r02/<attack>`, cut from a frozen SHA. Each gets a budget of 1 h or 20
  scored proposals and a **kill criterion written before work starts**.
- **No moving the goalposts.** C4 stays frozen. Any new clause is charged as a postulate. A "fix" that needs a
  dedicated clause is recorded as a **kill with a price**, not as a pass.
- The `challenge` worker picks the counterexamples, independently of the authors.
- Attacks by theorem (Weinberg–Witten, PBR, Kochen–Specker) get a written answer: which premise among C1–C5
  drops, and what that predicts. They can't be scoreboard evals, but they go into the decision memo.
- Report the ThingBadness vector from the 2108 golf note for every attack: FAIL count, neither, closeness, knob
  bits, description bits, fit-rank, cannot-fail cells, postulate count.

## Gauntlet A: the core (entanglement)

| # | attack | why it's among the strongest | how it would kill C4 | status |
|---|---|---|---|---|
| A1 | **Time-ordered measurements** (Leggett–Garg; sequential Stern–Gerlach) | C4(iv) averages every clamping order uniformly. When one clamp lies in the other's past light cone, the average may let a *later* setting shift results that are already recorded. Every check so far (derivations 06, 07c, 08b) covers spacelike or unordered clamps. | signalling into the past, or a Leggett–Garg K ≠ quantum theory's | `quantum/leggett-garg-superconducting-qubit-2010` is in PLANNED.yaml. The internal check is one derivation. |
| A2 | **States outside the families checked so far** (W state, Hardy's paradox, general mixed states) | The chain is checked on strings, the stretch and GHZ junctions. W is not a two-pattern junction. The choice method it reduces to (Degorre–Laplante–Roland) has been checked here for strings only. If it works only for friendly states, it's a lookup table. | a W-state or Hardy probability that needs a new clause, or C5's order-consistency having no solution | Eibl 2004 (three-photon W) and the Hardy experiments would need new evals |
| A3 | **Delayed-choice entanglement swapping** (Ma et al. 2012) | Two photons that never met become entangled *after* both were measured. C1's string runs back to a preparation, and in this experiment the preparation comes after detection. | the medium needs a new rule for strings created after the fact | needs a new eval, not yet in PLANNED.yaml. Most direct test of the "one string" picture. |
| A4 | **Leggett inequality** (Gröblacher 2007) | It excludes a broad class of nonlocal realist models. C4 gives up measurement independence instead, so it should escape, but that hasn't been shown. | the chain's correlations violate the inequality the wrong way | `quantum/leggett-inequality-groblacher-2007` is in PLANNED.yaml |
| A5 | **Analog readout signals** (Aylott's own derivation 10a) | The model already concedes that the own-axis margin carries the far setting | any physical record tracks that margin. Then C4 must forbid it explicitly, at the cost of a postulate. | theory-side. Price the clause honestly. |
| A6 | **Scaling** (n! orders; Hardy's excess baggage) | 10 legs means 3.6 M orders. Not a kill, but an honest burden. | cost grows faster than nature's | measure it, and look for a closed form for the order average |

## Gauntlet B: the medium as a unified field (the killers of elastic aethers)

| # | attack | how it kills | status |
|---|---|---|---|
| B1 | **Stokes vs Fresnel**: stellar aberration and Fizeau drag, *together* | A dragged medium breaks aberration. A stationary one has to get the drag 1 − 1/n² from somewhere. | `electromagnetism/stellar-aberration-1729` and `fizeau-drag-1886` are on the board. PLANNED.yaml lists `ether-stokes-drag` as invalidated. |
| B2 | **MacCullagh's rotationally elastic aether** | Energy ∝ (curl u)² gives Maxwell's vacuum equations (1839), so the EM rung may be nearly free. PLANNED.yaml lists two killers of `maccullagh-ether`: Michelson–Morley 1887 (covered by B3) and Faraday rotation (Verdet constant: light has to couple to magnetism, not just to strain). | Faraday rotation is planned, data missing. MM is redundant with `lorentz/light-speed-isotropy`. |
| B3 | **Lorentz precision**: rotating cavities at ~10⁻¹⁸, trapped-ion electron isotropy, Ives–Stilwell, LHAASO dispersion beyond the Planck scale | Matter and clamps must be excitations of the same medium, contracting as in `ether-lorentz`. Otherwise the medium's rest frame shows up. | on the board. `ether-rigid` FAILs isotropy and Ives–Stilwell; `ether-lattice` FAILs both dispersion evals; `ether-lorentz` passes. |
| B4 | **Gravity is spin 2**: `lorentz/gw-polarization` and the Weinberg–Witten theorem | Displacement waves of an elastic solid are spin 1, and it also carries a longitudinal (breathing) mode that the data forbid. Acoustic metrics are scalar and give Nordström's zero light bending. Weinberg–Witten forbids an emergent massless graviton in a Lorentz-invariant theory with a conserved covariant stress tensor. | **probably the hardest single attack.** The eval is on the board. The theorem has to be dodged by naming which premise is dropped. |
| B5 | **Equivalence principle** (MICROSCOPE ~10⁻¹⁵; Nordtvedt) | electromagnetic, strong and gravitational binding energy must all couple identically to the medium's strain | `lorentz/free-fall-universality` and `dynamics/llr-nordtvedt` are on the board |
| B6 | **Vacuum energy** (`cosmology/dark-energy-density`) | A real medium has zero-point energy in every mode, so the 10¹²⁰ problem bites a medium directly, where other theories can wave it away. | on the board |

## Round 2: first launch (parallel, all cheap, no new evals needed)

| branch | task | kill criterion (fixed now) |
|---|---|---|
| `aylott/r02/timelike` (A1) | Two clamps, one in the other's past light cone, C4 frozen. Does the order average let B's setting move A's recorded singles? | any dependence of A's singles on B's later setting above float error → C4(iv) as written is dead |
| `aylott/r02/wstate` (A2) | Run the chain on the three-photon W state with C4/C5 frozen. Compare every outcome probability with quantum theory. | any outcome off by more than 1e-9, or C5's order-consistency has no solution → the family is bounded; record which clause would be needed |
| `aylott/r02/spin2` (B4, paper) | Can a director-field medium carry only the two transverse-traceless polarizations at c? Which premise of Weinberg–Witten does it drop? | a breathing or longitudinal mode that can't be removed without a new postulate → the medium can't be gravity as it stands |
| `aylott/r02/challenge` | An independent worker hunts for the smallest state or setting where the chain disagrees with quantum theory | none. Returns the counterexample or the strongest failed attempt. |

**New-eval track** (separate, through `docs/WRITING_AN_EVAL.md`): A3 Ma 2012 delayed-choice entanglement swapping
(not yet planned), A4 Leggett 2007 and A1 Leggett–Garg 2010 (already in PLANNED.yaml), A2 Eibl 2004 W state.

## Open questions for Tom

1. Should written answers to no-go theorems (Weinberg–Witten, PBR, Kochen–Specker) count as gauntlet
   deliverables, or only scoreboard-scorable results?
2. Launch round 2 as worktrees now, or first write the kill criteria into `theories/aylott/` as a tracked plan?
