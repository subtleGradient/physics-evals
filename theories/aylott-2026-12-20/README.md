# aylott-2026-12-20: entanglement as one continuous elastic medium

**Naming.** This row is `aylott-YYYY-MM-DD`: the date is the day the theory last changed. Any change to the
theory (postulates, couplings, apparatus rules, code that changes an answer) gets a new row under the new date;
the dated row stays as it was. Until 2026-12-20 this directory was `theories/continuum`.

Built in this repository on 2026-12-20 from the owner's challenge ("Can continuum mechanics explain quantum
entanglement?") and its hypothesis: a rotating field sampled by projected displacement. Branch
`continuum-entanglement`, off `turn-5-decompose` at 65f0133c.

**Result in one paragraph.** The hypothesis is right as mathematics and passes Munich. It also extends further
than it first looks. Underneath it is Lambert's cosine law, which on a circle or a sphere *gives* Malus's law.
The same picture passes all five Bell and GHZ evals once three things are added: the string is allowed to
stretch (NIST), several strings may meet at a junction with a quartic coupling (GHZ), and each analyser has
its own contrast (Innsbruck). On every eval its numbers are quantum theory's. No eval can tell the two apart,
so the board draws those cells as quantum theory's. What the model adds is in four places. It gives a
mechanism with one Bell premise given up, measurement independence, through a two-time boundary value. It
excludes three whole families of continuum models with numbers. It makes two predictions that quantum theory
does not make. And it finds where its machinery stops being classical: a junction of n legs has to store 2^n
couplings.

## 1. The proposed physical reality, in plain English

When a source or a herald prepares two systems together, they are not two things. They are the two ends of
one piece of elastic medium, a string. The string runs from one atom back to the event that prepared it (for
Munich, the beam splitter where the two photons met) and on to the other atom. Each end can move sideways. Its
displacement is a director, a direction without an arrow, like the axis of a polarizer. A spin-1/2 measured
at angle α in spin space is the end of a director at α/2. That half is the doubled angle of the challenge.

The string is not floppy. It has a net deformation gradient F from one end to the other. Here is how F works
for each state:

- **Ψ−** turns the director a quarter turn.
- **Ψ+** reflects it in a mirror.
- **a|HH⟩ + b|VV⟩ (NIST)** stretches it by a along H and by b along V.

The Munich herald splices two atom–photon strings into one atom–atom string, and gradients compose by the
chain rule. That is entanglement swapping: the composed coefficient matrix C₁BC₂ is a product of gradients.

An analyser is a clamp. It lets its end move along its axis or across it: these are its two ports. The share
of events that leave through a given pair of ports is the share of the string's coupling energy carried
through them. For a quarter-turn string this is exactly Malus's law, cos² of the angle between the two clamps.

Why is each result a single click and not a fraction? At each end, a hidden phase is read by its sign. A
history of the string is weighted by how far its ends are driven along their clamps, which is projected
displacement (the challenge's pistons). The history is fixed by all of its boundaries at once, the later
clamps included. Hamilton's principle already does this: it fixes a path by both of its endpoints. This is
where Bell's theorem is evaded. The hidden phase is not independent of the settings. Nothing travels faster
than light, and no signal can use the correlation.

More than two systems are joined by a junction of legs whose coupling energy has one factor per leg.

## 2. Postulates (6), free parameters (0) and fitted numbers (per eval)

| | postulate | used by |
|---|---|---|
| C1 | **Medium.** Between preparation and measurement, a prepared group is one continuous medium with n ends. Each end has a transverse displacement, a director in its plane, written as a phasor for time-harmonic motion. An analyser is a boundary with two perpendicular ports. | all |
| C2 | **Coupling.** The preparation leaves a coupling energy U(u₁,…,uₙ) that is linear in each end's displacement. For a string, U = u₁·F u₂. Its scale is fixed so that the shares over the ports of any analysers sum to 1. | all |
| C3 | **Transmission.** The share of events through ports e₁…eₙ is \|U(e₁,…,eₙ)\|². | all |
| C4 | **Discreteness.** Each end reports the sign of a hidden phase's projection on its axis. Configurations are weighted by projected displacement and fixed by all boundaries at once (§4). | interpretation; not run |
| A1 | **Apparatus.** A fraction V of strings are intact. In a broken one each end is free and reports ±1 evenly, or for NIST each end keeps its stretched axis. The second laboratory's axes may be turned by η. In a scan, each analyser has its own contrast factor. | fitted where a calibration is offered |
| A2 | **Detectors.** A passed end is registered with the detector's measured efficiency, whatever the hidden phase. There is no selection by phase. | NIST |

The model has no free parameters of its own (`parameters: []`). The fitted numbers per eval are:

- **Munich:** 2 per run (V, η), the same two that quantum theory draws.
- **Innsbruck:** 7 (turn per volt, three orientations, three contrasts). Quantum theory draws 8.
- **GHZ:** 1 (V).
- **Delft and NIST:** none.

One charge is declared in `theory.yaml`, 1 bit: the scan's contrast form was chosen after the first form
failed (§6).

The string for each heralded state (the Ψ− quarter turn, the Ψ+ mirror, the NIST stretch) is read off the
state that the eval names. Quantum theory does the same. The junction for GHZ is read off the same way.

## 3. Derivations (all in `derivations/`, outputs beside them)

**01. The challenge's measure, checked three ways.** This covers ρ(φ|a,b) = (|cos(φ−2a)|+|cos(φ−2b)|)/8,
with A = sgn cos(φ−2a) and B = −sgn cos(φ−2b).

- **(a)** Sympy gives P(A=B) = ½ − ½cos 2(a−b) = sin²(a−b), as the challenge claims.
- **(b)** The challenge's table is reproduced to every digit.
- **(c)** A Monte Carlo of 2×10⁵ events per Munich setting gives E = −cos(α−β) within the statistical error,
  with singles at ½.
- **(d)** The lemma underneath: draw a phase with Lambert's density |cos(φ−ψ)| on the half anchored at ψ. It
  then lands in the half around β with probability cos²((ψ−β)/2), on the circle and on the sphere. ρ is the
  even mixture of two such laws, one anchored at each end, and either half alone already gives the full
  correlation. The symmetric sum makes the measure indifferent to which end is "first", so it needs no
  preferred frame. On the sphere this is the choice method of Degorre, Laplante and Roland
  ([arXiv:quant-ph/0507120](https://arxiv.org/abs/quant-ph/0507120)); the circle version is the challenge's.
- **(e)** Ψ+: the same measure with the far end mirrored gives −cos 2(a+b).
- **(f)** No signalling: ρ(φ+π) = ρ(φ), and the half-turn flips one end's result. So each end's singles are ½
  whatever the other end does. This follows from symmetry and is checked numerically.
- **(g)** C3 with the quarter-turn string gives the same four probabilities as the measure.

**02. Where one shared phase stops working.**

- **Junctions.** Take n legs with Σφᵢ = c and sign read-outs. By symmetry ⟨product⟩ depends only on
  Σaᵢ − c, and it changes sign under a half-turn of any leg. So the GHZ *sign* (xyyx = −xxxx) comes for free,
  and only the *contrast* κ is in question. Three measures give these contrasts:
  - Uniform phases (local): 1/2, 1/3, 0.21 for n = 3, 4, 5.
  - The challenge's sum: **(2/π)ⁿ⁻²** exactly (0.64, 0.41, 0.26).
  - Selection at detectors (product of |cos|): 0.90, 0.74, 0.59.

  Zhao 2003 needs 0.80 at n = 4. The sum measure's best answer, −0.41, is **32σ** from the measured −0.789. The
  product's is 3.8σ.
- **Stretched strings.** Transport the sum measure through a stretch with the far piston's Jacobian. The near
  end's singles then depend on the far setting (it would signal), and they miss the source's singles. So one
  shared phase can make only maximally entangled strings.

**03. Analog margins:** see §7.

**04. Contrasts against data and the local selection family.**

- **(A)** Munich's two heralded states share one contrast, as A1 says. April: V = 0.795 ± 0.016 for Ψ− and
  0.783 ± 0.017 for Ψ+. June: 0.767 ± 0.016 and 0.732 ± 0.017. The differences are 0.5σ and 1.5σ. In June the
  axis turn differs by 2.2σ (η = +10.1° and +5.9°). That difference is the source of the largest Munich
  residual below.
- **(B)** Weight coincidences by ∏|cos(φᵢ−aᵢ)|ᵖ. This is the detection loophole, and it is local. Only
  p ≈ 0.4 keeps a two-end cosine (gap < 0.01), and then κ₄ = 0.52. Reaching κ₄ ≥ 0.80 needs p ≥ 1.25, which
  bends the two-end curve by 0.26 and makes the coincidence rate vary 1.8× with angle. No p passes both
  Innsbruck and GHZ.

**05. Measurement dependence.** At Munich's four setting pairs, the challenge's measure has 0.084 bits of
mutual information between the hidden phase and the settings. Its Hall distance is M = 0.61 out of 2. Hall's
optimal singlet model ([arXiv:1007.5518](https://arxiv.org/abs/1007.5518)) needs less, about 0.28 by our
reading. This measure is not the most economical one. Its advantage is that it is symmetric and simple.

## 4. Realization: what the hidden phases are, and the honest cost

- **Two ends, maximally entangled.** One shared phase φ, the challenge's measure, and two sign read-outs.
  This is exact, needs no parameters, and is symmetric in the two ends (01).
- **A stretched string.** One phase per end, φ₁ and φ₂. Their joint law is ρ(φ₁,φ₂|settings) =
  Σₛ P_C3(s) ∏ᵢ Lᵢ(φᵢ | half sᵢ): each end's phase is Lambert-distributed within the half of its outcome.
  This is correct and also a lookup. It adds nothing to C3.
- **A junction of n legs.** The same construction. The junction's coupling T has 2ⁿ complex entries, and it
  lives in the product of the legs' displacement spaces, not in their sum (2n). A classical field on the legs
  cannot hold it. In this model the junction holds it, as a localized object at the preparation event whose
  internal state grows exponentially with the number of legs. That is quantum theory's configuration space,
  moved to one point of spacetime, not escaped.

C3 is the pure-state Born rule, read as a share of energy. For a string it is classical elasticity plus
Malus's law. For a junction it is the power of an n-wave mixing process, which is classical nonlinear optics.
The model rediscovers quantum theory's formulas for these experiments, which the challenge permits. It does
not derive the measure C4 from equations of motion. Hamilton's principle supplies the two-time boundary
condition. The *weight* (projected displacement) remains a postulate. This is the challenge's open target, and
it stays open.

## 5. Experimental results and residuals

Run with `./pe run -t aylott-2026-12-20 -e 'quantum/bell-*' -e 'quantum/ghz-*' --no-board`:

| eval | verdict | χ²/dof | residuals z, as the harness reports them | quantum-theory |
|---|---|---|---|---|
| bell-atoms-munich-2016 | PASS | 2.64 (8 numbers, 2.7σ) | Apr +0.44 +0.53 −0.21 +0.25; Jun **+3.22** −2.11 −0.32 +2.37 | identical |
| bell-spins-delft-2015 (not counted) | PASS | 1.45 | +0.29 +1.85 +1.47 −0.35 | identical |
| bell-photons-nist-2015 | PASS | 0.41 | −0.64 (R = 1.096) | identical |
| bell-photons-innsbruck-1998 | PASS | 1.12 (84 numbers) | max \|z\| 2.81 | identical χ² with 7 numbers, not 8 |
| ghz-four-photons-2003 | PASS | 1.54 | −1.24 (−0.804) | identical |

The June Munich tension is the turn η differing between Ψ− and Ψ+ (04A). Any theory that uses the other
state as calibration inherits it.

## 6. Unsuccessful approaches and what invalidated them

| approach | what killed it | where |
|---|---|---|
| Uniform rotating phase, sign read-outs (the challenge's "simplest alternative") | A linear correlation, so S ≤ 2 and R ≤ 1. Munich's S = 2.24 and 2.13 are 5.1σ and 2.8σ above 2, and NIST's R = 1.109 is above 1. It is a local model with free settings. | Bell; the `local-hidden-variables` row |
| The challenge's measure, as given, applied to a stretched string | It signals, and it misses the source's singles. | 02B |
| The challenge's measure on an n-leg junction | κ = (2/π)ⁿ⁻²: 0.41 against 0.80 needed, 32σ on GHZ. It is also below the local bound of 1/2, so the measure on its own does worse than no measure. | 02A |
| Local selection at detectors, weight ∏\|cos\|ᵖ (the measure as detection efficiency) | Event-ready tests (Munich, Delft) select before the settings exist, and NIST's efficiencies are too high. Where fair sampling is open, no p fits both Innsbruck's cosine and GHZ's 0.80. | 04B |
| One common contrast for the Innsbruck scan (the first A1) | **FAIL**, χ²/dof 3.42 (10σ) on the scored rows. Replaced by one factor per analyser (charged 1 bit). The scan's contrasts factorize, V₀₀V₁₁ = V₀₁V₁₀, which is consistent with the data. | `./pe run`, commit 9ea83071 |

The *entire family* "one shared continuous phase plus any weighting built from projected displacements" can
make only strings with uniform singles. That means the maximally entangled states, and junctions whose
contrast is set by the weighting and not by the source. Passing NIST and GHZ needs couplings that are not a
single phase.

## 7. Bell's premises: which this model keeps

| premise | here |
|---|---|
| Outcome determinism / outcome independence | **kept**: each result is a function of its end's phase and its own setting |
| Parameter independence (no influence of the far setting on a result) | **kept** |
| No signalling | **kept, derived**: from the half-turn symmetry (strings), or by Pythagoras (C3: summing one end's two ports removes its analyser) |
| Settings free, from independent random number generators | **kept**: the generators are untouched and have no common past with the phase |
| No post-selection (event-ready tests) | **kept**: every heralded event counts. A2 forbids selection by phase. |
| **Measurement (statistical) independence** ρ(λ\|a,b) = ρ(λ) | **given up**: the medium's configuration between herald and measurement is fixed by its later boundaries as well (two-time boundary value). It is retrocausal in Price's and Wharton's sense, not superdeterministic. |
| Lorentz invariance of the statistics | kept: the measure is symmetric in the ends, so no order or frame is needed |

## 8. Experiments that can tell this model from quantum theory

1. **Analog margins (03; strongest).** Suppose the analog part of a read-out (ionisation time, pulse height)
   grows monotonically with its end's projected displacement |cos(φ−2a)|. Then both sites' analog responses
   are functions of one hidden phase. At Munich's settings (optical 22.5° apart), the rank correlation of the
   two margins is −1.00 within events with equal results and −0.26 within unequal ones. The two swap at
   67.5°. At equal settings it is +1. Quantum theory predicts no setting-dependent correlation. This is
   decided by an event-ready test that keeps raw analog records. The Munich files keep only bits. If no such
   correlation appears, the realization in §4 needs margins that the read-out cannot see. That is allowed,
   but the prediction is lost.
2. **One contrast per run.** The Ψ− and Ψ+ samples of a run should share one contrast. A scan's contrasts
   should factorize. Both hold so far (04A, Innsbruck). Quantum theory allows either to fail.
3. **Junction contrast against the number of legs.** C2 says the intact fraction alone sets the GHZ contrast,
   with no fall-off with n beyond the apparatus. The challenge's raw measure would give (2/π)ⁿ⁻², which is
   already excluded at n = 4.

## 9. Golf ledger

- **Postulates:** 6 (C1 to C4, A1, A2), of which 5 are run; C4 is interpretation only. Quantum theory's row uses two (Q1, Q2) plus
  the same apparatus. On postulate count this row loses, and it has no claim to be simpler.
- **Fitted numbers:** 12 in all (Munich 4, Innsbruck 7, GHZ 1), against quantum theory's 13 (one fewer on Innsbruck).
- **Answers:** identical to quantum theory's on every scored eval.
- **Description:** about 310 lines of run-time code, no numeric tables.

## 10. Open

- Derive the projected-displacement weight from equations of motion.
- Write the medium for one emitter split by a beam splitter (the six TODO cells in `modules/todo.py`).
- Find a junction realization that is not a lookup.
