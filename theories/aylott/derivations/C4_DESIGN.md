# aylott, C4 only: design for the Bend rewrite

Status: design, verified numerically in `derivations/06`–`11` (Python and one Bend check, none of it run by the
theory). Written 2026-12-20 against v0.1 at commit 610e82f6. v0.1's baseline is recorded in
`c4_baseline_v01.json`. That run's raw result files were copied out of `results/aylott/` to a session temp
folder.

## 0. Result in one paragraph

C3 is dropped: nothing squares a coupling amplitude. The operative mechanism is C4, run as a
**clamp-and-transport chain**:

- Each end reports the sign of its hidden phase's projection on its analyser axis.
- The phase is distributed by projected displacement (Lambert's cosine law) about an **anchor**.
- An end clamped while another end is still free is anchored on its own port.
- The last end is anchored on the direction in which the coupling drives it, given the clamps already made
  (the generalised force ∂U/∂u).
- The clamping order is averaged uniformly.

For a two-end string this is exactly the challenge's measure, ρ(φ) = (|cos(φ−2a)| + |cos(φ−2b)|)/8 with one
shared phase (06a,b). The same rule then covers the other cases:

- **Ψ+:** a mirror at one end (06c).
- **NIST's stretched string:** needs one more clause (C5: an end alone lies on a principal axis of the
  stretch). The odds on those axes are not postulated. They are *forced* by C4's indifference to order, and
  they come out as the elastic-energy share a²/(a²+b²) (07c).
- **Four-photon GHZ:** fixed by transporting *clamps* through the junction, not phases. This gives contrast 1
  for any number of legs, against (2/π)^(n−2) for the naive measure and (π/4)^(n−2) for transported phases
  (08a). It stores 2n phasors, not 2^n couplings.

Every number of v0.1 is reproduced: to 1e-16 on Delft, NIST and GHZ, and to 5e-10 on the two fitted evals
(Munich, Innsbruck). The same χ² means the same verdicts. Float32 changes the answers by at most 2e-6 (09), and
Bend's native F32 matches to 1e-7 (11). The price is paid in three places:

1. Measurement dependence, as before.
2. One extra clause, C5.
3. The analog-margin prediction of 03. As stated it implies signalling (10a), so it is withdrawn and replaced
   by a no-signalling-safe one (10b).

On every eval the answers are still quantum theory's. The chain is a classical sampling scheme for the Born
rule on these state families. Its anchors are the conditional (steered) states.

## 1. Postulates, boundary conditions, parameters

| | statement | used by | status |
|---|---|---|---|
| **C1** Medium | A prepared group is one continuous medium with n ends. Each end has a transverse displacement: a director, or a phasor for time-harmonic motion. An analyser is a clamp with two perpendicular ports (along, across). On the phase circle a director at θ is the point 2θ. A spin's analyser at α in spin space is a director at α/2. | all | as v0.1 |
| **C2** Coupling | The preparation leaves a coupling energy that is linear in each end's displacement, stored as product patterns U = Σ_r w_r ∏_k ⟨u_k\|x_rk⟩. A string's patterns are the singular terms of its gradient F. These are the Ψ− quarter turn, the Ψ+ mirror and the NIST stretch diag(a, b). The four-photon junction has two patterns, \|HVVH⟩ and \|VHHV⟩. C2 is used only to **transport a clamp**: the anchor of a driven end is the direction of ∂U/∂u at the clamps. It is never squared. | all | v0.1's C2 with its role changed. The dense 2^n tensor is gone. |
| **C4** Discreteness (run) | (i) Each end reports sgn cos(φ_k − ψ_k), where ψ_k is its analyser's point. (ii) Each end's phase is Lambert-distributed about its anchor: density ½cos(φ − anchor) on the half-circle around the anchor. (iii) An end clamped while another end is free is anchored on its own port, on the half given by C5. The last end is anchored at ∂U/∂u_last. (iv) The order of clamping is averaged uniformly, as a two-time boundary value: no end and no frame is preferred. | all | was interpretive, now run |
| **C5** End alone | An end clamped while another end is still free lies on one of the medium's principal axes at that end (the axes of F's singular decomposition, or the junction's pattern axes). Its phase is Lambert about that axis. The odds on the axes are fixed by C4(iv): the two clamping orders must give one joint law. This forces odds σ_i²/Σσ_j², the share of the stretch's elastic energy, uniquely (07c). With equal shares (Ψ±, every junction leg) the end is free: ±1 evenly. | NIST only, non-trivially | new |
| **A1** Apparatus | A fraction V of media are intact. A broken medium is its ends alone: C5 at each end, independently. Free ends give ±1 evenly, so maximal strings and the junction contribute zero to every product. The second laboratory's axes may be turned by η. In a scan, each analyser holds its end with its own factor; a slipped end is free. | where calibrated | as v0.1, rule restated (§5) |
| **A2** Detectors | A passed end clicks with the detector's measured efficiency, whatever the hidden phase. There is no selection by phase. Backgrounds are additive. | NIST | as v0.1 |

- **Boundary conditions:** one per end (the clamp, at measurement) plus the preparation (the patterns). The
  configuration is fixed by all of them at once. This is the measurement-dependence premise given up, as in
  v0.1 §7.
- **Geometry:** each eval's analysers lie on one great circle of the phase sphere. That is the meridian for
  Munich, Delft, Innsbruck and NIST (real directors), and the equator for GHZ (x and y). The chain is defined
  on the sphere. Lemma 01(d) shows that a Lambert half read by a sign depends only on the great-circle angle
  between the anchor and the port, so one circle integral serves both.
- **Parameters:** `parameters: []` and no constants.
- **Fitted numbers per eval:**
  - Munich: 2 per run (V, η), 4 in all.
  - Innsbruck: 7 (turn per volt, three orientations, three contrasts).
  - GHZ: 1 (V).
  - Delft and NIST: none.

  The total is 12, as in v0.1.
- **Charges:** the existing 1 bit (the scan's contrast form, chosen after a common contrast failed) stays. See
  §5 for one more optional bit.
- **Postulate count:** C1, C2, C4, C5, A1, A2 = 6, all run. v0.1 had 6, with C4 not run and C3 run. C3 is
  removed and C5 is added. C5 does work only on NIST.

## 2. The one primitive and how everything is integrated

The density is piecewise ±cos, so every probability is an exact sum of sines at breakpoints:

```
LM(anchor, port, sign):                      # mass of the Lambert half about `anchor` where sign*cos(phi-port) > 0
  d  = wrap(port - anchor + (0 if sign>0 else pi))        # wrap to [-pi, pi)
  lo = max(-pi/2, d - pi/2);  hi = min(pi/2, d + pi/2)
  return hi > lo ? (sin(hi) - sin(lo))/2 : 0
dLM/dport(anchor, port, sign):               # Leibniz: the density at the breakpoint that moves with the port
  d >= 0 ? -cos(d - pi/2)/2 : +cos(d + pi/2)/2
```

`LM` is the integral of the mechanism, not a typed cos². 06(a) checks it against an independent integration of
ρ by arcs, and 06(e) against brute quadrature. Float32 error is ≤2e-7 (06e), and Bend's native F32 gives the
same (11).

The derivative used by every fit is ∂P/∂angle = dLM/dport × (velocity of that breakpoint). For an anchor that
moves, the velocity is the transport slope: ±1 for an isometric string (the Ψ− rotation, the Ψ+ mirror), and
det F/|F e|² in general. 06(d) checks it against central differences to 5e-10.

### The chain, the generic form (one code path for all five evals)

Phasors are pairs of complex numbers; in Bend, pairs of F32 pairs. Bloch points are real 3-vectors.

```
bloch(u) = (2 Re(h* v), 2 Im(h* v), |h|^2 - |v|^2)/(|h|^2+|v|^2)          # u = (h, v)
read(anchor_u, port_e) = LM(0, atan2(|b(u) x b(e)|, b(u).b(e)), +1)        # great-circle angle, lemma 01(d)

joint(patterns, ports):                         # ports[k] = {+1: e_k, -1: e_k_perp}
  for order in permutations(n):                 # C4(iv); every order gives the same joint law
    recurse(j=0, pats=patterns, prob=1, signs=[])
      k = order[j]
      if j == n-1:                              # driven end
        anchor = sum_r w_r x_rk                 # dU/du_k at the clamps (weights already contracted)
        for t: P[signs+t] += prob * read(anchor, ports[k][t]) / n!
      else:                                     # end alone (C5)
        share_r = |w_r|^2 / sum |w|^2
        for s: p = sum_r share_r * read(x_rk, ports[k][s])
               recurse(j+1, [(w_r * <e_s|x_rk>, x_r) for r], prob*p, signs+s)
broken(patterns, ports) = prod_k [ sum_r share_r read(x_rk, ports[k][s_k]) ]     # A1: ends alone
```

The cost is n!·2^n reads: 8 for a string and 384 for the four-photon junction. A shortcut is permitted, since
every order gives the same law to ≤3e-16 (06a, 08b). It is cleaner to run the full mixture, because that *is*
the mechanism.

### The circle forms (equivalent, for the fits and for F32 without complex numbers)

- **String on its meridian.** The transport of a clamp at director θ is the director of Fᵀe(θ) (A first) or
  F e(θ) (B first):
  - Ψ−: θ → θ + π/2, which is μ → μ + π on the phase circle.
  - Ψ+: θ → π/2 − θ, which is μ → π − μ.
  - NIST: θ → atan2(b sin θ, a cos θ).

  06(c) checks these against the phasor force.
- **Junction on its equator.** This is the phase-sum rule: μ_last = s_last (c − Σ_{k≠last} s_k μ_k), where
  s_k = +1 if leg k is H in the first pattern and −1 if V, and c is the relative phase of the patterns (0 for
  "ghz4_hvvh"). 08(c) checks it against the phasor force.
- **End alone on the junction.** The principal axes (H, V) are the poles, at great-circle angle π/2 from
  every equatorial port, so `read` = LM(0, π/2, ±) = ½.

`c4_core.string_circle` is the vectorised circle form with both derivatives, used by the fits in 09.

## 3. Per observable: implementation-ready algorithm

Angles: spin ψ = α (spin-space angle, radians). Photon director θ is the analyser angle, and ψ = 2θ. NIST's
polarizer at t from the vertical has pass director π/2 − t from H.

### bell.correlations (Munich, Delft)

```
medium   = PSI_MINUS | PSI_PLUS from inputs.state (else Abstain)
E0(a,b) = sum_{s,t} s t joint(medium, [ports(a), ports(b)])[s,t]      # chain, both orders
if no calibration: return [E0(a_i, b_j)]                              # Delft: V = 1, eta = 0
fit A1 on calibration (its own state, e.g. Psi+), weights w = 1/sigma^2:
  for eta in -180..179 step 1 deg:                                    # profile: V is linear, closed form
     I = [E0(a_i, b_j+eta)];  V = clamp(sum w y I / sum w I^2, 0, 1);  keep min chi2
  Levenberg-Marquardt on (V, eta), 50 its, lambda0 = 1e-3 (x1/3 on success, x5 on failure), V clamped to [0,1]:
     J[:,0] = I,  J[:,1] = V * dE0/dpsi_b * (pi/180)          # moving-breakpoint rule
  C = (J^T W J)^-1
predict  E = V E0(a_i, b_j + eta)  for the asked state;  sigma_i = sqrt(g_i C g_i^T), g_i = (E0, V dE0/deta)
reply    {correlators: E}, {sigma: ..., fitted: 2}
```

The result (09) is identical to v0.1:

| run | V | η (deg) | calibration χ² |
|---|---|---|---|
| April | 0.783466 | −5.3116 | 4.34 |
| June | 0.731738 | +5.8516 | 1.50 |

The predictions agree to 5e-10, and float32 moves them by 1e-7. The prediction σ is 0.016–0.018.

### bell.ch_ratio (NIST)

```
medium = stretched(a, b) = [(a/n, [H,H]), (b/n, [V,V])];  shares a^2/n^2, b^2/n^2 (C5, forced by order-consistency)
J(x,y) = V * joint(medium, [ports(x), ports(y)]) + (1-V) * broken(medium, ...)         # V = inputs.visibility
pp = J[+,+];  pA = J[+,+]+J[+,-];  pB = J[+,+]+J[-,+]
CC(x,y) = eA eB pp;  C0(x,y) = eA (pA - eB pp) + bgA;  OC(x,y) = eB (pB - eA pp) + bgB          # A2
R = CC(a,b) / (C0(a,b') + OC(a',b) + CC(a',b'))
sigma = sqrt( sum over {eA+de, eB+de, both bg*(1+rel)} of (R' - R)^2 )      # the eval's input errors, as v0.1
```

In circle form (real directors, no complex numbers):

- **A first:** P_A(s) = p·LM(0, ψ_A^s) + (1−p)·LM(π, ψ_A^s).
- **Then B:** P(t|s) = LM(2·atan2(b sin θ_s, a cos θ_s), ψ_B, t), where θ_s is A's port director.
- **The other order:** symmetric, B first.

### bell.correlation_scan (Innsbruck)

```
x = (k, u0, u1, w1, c, gx, gy);  E_ij(U) = c gx^i gy^j E0(2(u_i + k U), 2 w_j),  w_0 = 0
fit to the calibration rows: v0.1's 384 starts (turns 0.25..3 step .25 -> k = turns 2pi/span; u0 in 0..2pi step pi/4;
  u1 = u0 +- pi/2; w1 = +-pi/2; c = .9, gx = gy = 1), best start by chi2, then LM (200 its, as above) with the
  analytic Jacobian: dE/dk = con dE0/dpsi_a 2U, dE/du_i = con dE0/dpsi_a 2, dE/dw1 = con dE0/dpsi_b 2,
  dE/dc = E/c, dE/dgx = E/gx (i=1), dE/dgy = E/gy (j=1);  bounds c in [0,1], gx, gy in [0,2] (clamp)
predict the scored voltages;  fitted: 7
```

The result (09) agrees with v0.1 to 6e-9. Float32 moves it by 1.6e-6 and reaches the same calibration χ²
(102.894). The scored χ² is 93.80 on 84 numbers.

### ghz.fourth_correlation

```
require convention "x-linear45-y-circular" and a state label of the form ghz<n>_<letters> (else Abstain)
patterns: first = letters (h->H, v->V), second = complement, weights 1/sqrt2 each, relative phase c = 0
ports: x -> equatorial point 0, y -> pi/2 (and +pi for the -1 result)
K(bases) = sum_signs prod(signs) joint(patterns, ports)      # chain; or the phase-sum circle form
V = sum_i w_i m_i / K_i / sum w_i,  w_i = 1/err_i^2                         # A1, from the three given
answer = V K(asked);  sigma = |K(asked)| / sqrt(sum w)
```

The chain gives K = +1, +1, +1, −1 exactly, and the answer is −0.80388508557457 ± 0.0065, the same as v0.1
(08d).

## 4. Expected verdicts

These follow from scoring the C4 predictions as the harness scores them (09) and from v0.1's run on
2026-12-20.

| eval | C4 answer vs v0.1 | χ² | verdict |
|---|---|---|---|
| bell-atoms-munich-2016 | identical (5e-10) | 21.13 / 8 (p = 0.0068; the PASS edge is χ² = 23.57) | PASS, near the edge. June's z = +3.22 comes from η differing between Ψ− and Ψ+ (04A). |
| bell-spins-delft-2015 (not counted) | identical | 5.79 / 4 | PASS |
| bell-photons-nist-2015 | identical with v0.1's broken-string rule, R = 1.0961. With "ends alone", R = 1.0881 ± 0.017. | z = −0.64 or −1.04 | PASS either way |
| bell-photons-innsbruck-1998 | identical (6e-9) | 93.80 / 84 | PASS (flag fits-many-numbers, as now) |
| ghz-four-photons-2003 | identical (1e-16) | 1.54 | PASS |

The board will still draw these cells as quantum theory's: the answers are identical. Nothing is abstained on
these five evals. Abstain on any state label or convention the chain has no medium for, as v0.1 does.

## 5. The apparatus rule A1, made explicit (and one choice to make)

**Broken medium.** Two rules are consistent with C4. They differ only on NIST, where the stretched string has
a principal frame.

- **"Ends alone" (recommended).** Every broken medium is its ends, each on its own C5 law, independently. This
  is one rule with no branch, and it is continuous as a → b. NIST: R = 1.0881, z = −1.04.
- **"Common pattern" (v0.1).** The ends stay on one principal pattern with odds equal to the shares.
  - An unstretched string has no principal frame, so its broken ends must be declared free. That is a branch
    on degeneracy, and the rule jumps discontinuously as a → b.
  - It reproduces v0.1 exactly: R = 1.0961, z = −0.64.
  - It is closer to the eval's description of `visibility` as coherence between the HH and VV terms.

Both outcomes were seen before choosing. The choice of "ends alone" is made on golf grounds, and it scores
worse. If the owner wants to be strict, declare it as 1 bit.

**Hold factors in a scan.** A slipped end is free, so a pair's contrast is c·g_i·h_j (the factorised form). The
rule "fit the hold factors only where the calibration over-determines them" separates Innsbruck (21 points per
pair) from Munich (1 point per pair, where V and η already use 2 of the 4). Write it as that rule, not as a
per-eval branch.

## 6. No signalling under C4

1. **Binary results, strings.** ρ(φ + π) = ρ(φ), and the half-turn flips one end's result, so the singles are
   ½ (01f).
2. **Binary results, general.** In each clamping order the first end reads its C5 law, which uses only its own
   port. Every order yields the same joint law: the spread is ≤3e-16 for strings, the stretch and the junction
   (06, 07c, 08b). So every end's singles are blind to the other settings (06f). For the stretch this holds
   *only* at the energy-share odds. With p = ½ or p = a/(a+b) the orders disagree by 0.32 or 0.11, and Alice's
   singles move with Bob's setting (07c). No-signalling is what forces the square.
3. **Hidden margins.** The measure depends on the far setting, so a *local* function of the phase other than
   its sign would carry that setting. With A at 0, P(|cos(φ − ψ_A)| > 1/√2) is 0.707 for B parallel and 0.500
   for B at 45° optical. That is a 21-point shift (10a; the PM's lead, confirmed). For a leg of the junction the
   shift is smaller but nonzero (0.707 → 0.689). So C4 must hold that **no record tracks the own-axis margin**.

   The drive margin, |cos(φ − anchor)|, is safe: it is Lambert-distributed whatever the settings.

## 7. Failures, kept

| approach | result | where |
|---|---|---|
| Elliptical motion x = α cos φ, y = β sin φ, one shared phase, total projected displacement | Singles are pinned at ½ by the half-turn symmetry, and the best R over β/α is 0.738 (measured 1.109 ± 0.020). **FAILS.** | 07a |
| One phase transported pointwise through the stretch (with Jacobian) | Signals, and misses the source's singles. | 02B |
| End-alone odds linear in the stretch, p = a/(a+b) | The orders disagree and the model signals. | 07c |
| Challenge's sum measure on an n-leg junction | κ = (2/π)^(n−2) = 0.405 at n = 4, 32σ from GHZ. | 02A |
| Chain transporting *phases* (not clamps) through the junction | κ = (π/4)^(n−2) = 0.617 at n = 4: c₁ = π/4 and c_j = 0 for odd j ≥ 3, exactly. | 08a |
| Product measure ∏\|cos\| (selection at the detectors) | κ₄ = 0.74 and no cosine for two ends. It is local, and the event-ready tests exclude it. | 02A, 04B |
| Analog margins as in 03 (own-axis margin, setting-dependent correlation) | Implies signalling (10a). **Withdrawn** in that form. | 10 |

Why n = 2 is special: one Lambert spread transported rigidly is still one Lambert spread. A junction would add
n − 1 of them, and only transporting the clamp keeps the driven end's spread single. The challenge's picture of
one shared phase is the n = 2 case of the clamp rule. The rule does not extend as "sum of all displacements".

## 8. Predictions that differ from quantum theory

1. **Analog no-signalling test (decisive for the margin-coupled variant).** Record any analog quantity at one
   site, such as the duration of Munich's state-selective ionisation, a pulse height or a click time. Split its
   distribution by the *far* site's setting.
   - If the record is monotone in the own-axis margin, C4 predicts a shift: the share of events with margin above 1/√2
     moves from 70.7% to 50.0% between far settings 0° and 45° optical (10a).
   - Quantum theory predicts no shift.
   - A null result forces the reading in point 2 (no change to any binary prediction). A shift would be
     signalling, which quantum theory forbids.
2. **Drive margins: strings versus junctions.** Suppose instead the analog record tracks the drive margin,
   which signals nothing.
   - The two ends of one heralded string then have *equal* margins in every event: rank correlation +1 at
     every setting pair (10b).
   - The legs of a four-photon junction have uncorrelated margins (0.003).
   - Quantum theory: local detector noise, independent of the setting and of how many systems are entangled.
3. **One contrast per run, factorised contrasts.** Unchanged from v0.1 (04A, the Innsbruck pass).
4. **Noise of a stretched source (A1 "ends alone").** A broken string loses its H/V correlation together with
   its diagonal coherence. The HV-basis coincidence contrast is predicted to be V + (1−V)(a²−b²)² ≈ 0.9989,
   not 1, at NIST's V = 0.996. This is a 1e-3 effect. Quantum theory allows either, depending on the noise.

## 9. Honest assessment

- **What is gained.** The Born rule is no longer an input:
  - Malus comes from Lambert at every link.
  - The one square left, the energy share, is forced by order-indifference.
  - The GHZ junction is linear in storage: it needs 2n phasors, not v0.1's 2^n couplings, which answers
    README §4's "classical machinery stops at 2^n" for this family.
  - C4 now runs.
- **What is not gained.** The anchors are exactly quantum theory's conditional states. The chain is a sequential
  (steering) sampling of the Born rule. Its classical cousins are the choice method of Degorre, Laplante and
  Roland ([arXiv:quant-ph/0507120](https://arxiv.org/abs/quant-ph/0507120)), which is the n = 2 case, and
  one-way-communication simulations, where the communication is replaced here by the two-time boundary value.
  On these evals it says nothing new about binary outcomes.
- **Remaining costs:**
  - Measurement dependence: Hall's distance M = 0.61 for strings (05, unchanged).
  - The order average.
  - C5.
  - The margins must stay hidden.

## 10. Files

- `c4_core.py`: the mechanism. It holds the primitive, the chain (generic phasor form), the circle forms with
  derivatives, media, and "ends alone".
- 06: the measure equals the chain; Ψ+; the derivative rule; float32; no signalling.
- 07: the stretch. The ellipse fails, the energy share is forced, and NIST's R is computed.
- 08: junctions. Transported phase versus transported clamp, chain against dense C3 up to n = 5, the phase-sum
  rule, and the GHZ answer.
- 09: Munich, Delft and Innsbruck fits in float64 and float32, scored.
- 10: margins and signalling.
- 11: Bend F32 check (`bend derivations/11_c4_arc_check.bend`).
- `c4_baseline_v01.json`: v0.1's answers, χ², z and flags.

To reproduce: `python3 derivations/0X_*.py` with numpy and scipy (Python 3.12). 09 calls `./pe dev-data`.
