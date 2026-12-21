Source: [[theories/aylott/README|README]]

# Aylott after C4 • What one stretched pair can settle

**Decision.** Keep v0.2 as the reference. Try to break the argument below before building out the next model. If it survives, the interesting remaining freedom lies in the transport, the information allowed to the two ends, and how a detector couples to them. If it fails, keep the smallest counterexample as a rival. In either case, the next apparatus test can proceed independently.

This is a research note for Tom, archived outside the contestant. It uses the checkout at **405303ea** on *aylott-lean* and the earlier [evidence bundle](../../../../log/2026/12/2026-12-20-2108-golf-asymmetric-tensor-vs-aylott/2026-12-20-2108-golf-asymmetric-tensor-vs-aylott.md). The last three commits added the skill, its lab notes and the log. They changed no theory, harness, eval or dataset. The checked-in board at 610e82f6 predates Lean v0.2. No board run or branch change was made for this review.

## 1 · The physical question

Imagine a pair with unequal strengths along horizontal and vertical. Keep Alice’s analyzer fixed and turn Bob’s. Each lab reports a sign. Bob can change correlations with Alice. Can he change the frequency of a sign that **Alice alone** sees?

In the code, either end can go first in the calculation. When Alice goes first her odds use her own setting. When Bob goes first his two possible ports are mapped through the stretch and give two possible directions for Alice’s hidden displacement. As he turns, **both the directions and the angle between them change**. His two weights must hide that change from Alice across her entire range of analyzer settings.

That last constraint is absent on a perfectly balanced pair. An equal stretch preserves a right angle between the transported directions. Antipodal balance on the doubled circle then hides almost any shape of the phase distribution. This is why [bothBalanced](../../../../theories/aylott/Aylott/Balance.lean#L133) leaves the distribution open.

**What to remove.** On the ideal intact pair, erase the assumed cosine density from C4 and the entire first-end probability rule from C5. Keep the geometry and the two-order calculation. The argument below uses no measured correlation curve. It makes a stronger test than [07c](../../../../theories/aylott/derivations/07_c4_stretch_nist.py#L97), which already assumes a mixture of two Lambert responses and varies one mixing probability.

## 2 · A rival that passes the easy check

**Assumed synthetic fixture.** Take $a=\cos(\pi/8)$ and $b=\sin(\pi/8)$ for the two strengths. Use director angles from horizontal. Keep the same first-end law in both trials, $p(x)=a^2\cos^2 x+b^2\sin^2 x$. This deliberately isolates a change in the driven end.

Replace the Lambert density by the following family on the phase half-circle, with zero density outside it.

$$
\rho_\epsilon(\delta)=\tfrac12[(1-\epsilon)\cos\delta-7\epsilon\cos(7\delta)],
\qquad |\delta|\le\pi/2.
$$

The integral is one since the integrals of $\cos\delta$ and $\cos(7\delta)$ on this interval are $2$ and $-2/7$ respectively. For $0\le\epsilon\le 1/50$ it is nonnegative since $|\cos(7\delta)|\le7\cos\delta$ here. The mean sign, obtained by integrating the positive and negative arcs, is

$$
f_\epsilon(x)=(1-\epsilon)\cos(2x)+\epsilon\cos(14x).
$$

**Why it hides.** When Bob chooses H/V or diagonal, the two ways of computing Alice’s Bob-first mean reduce to $\cos(\pi/4) f_\epsilon(x)$ and $[f_\epsilon(x-\pi/8)+f_\epsilon(x+\pi/8)]/2$. They agree for every $x$ because $\cos(7\pi/4)=\cos(\pi/4)$. This is a tie between two remote settings in Alice’s singles. It says nothing about equality of the two orders’ joint cells.

**Numerically checked.** With Alice fixed at 22.5°, integrating the arcs gives these results for $\epsilon=0.02$. Each entry in the second column is the maximum absolute difference across the four joint probabilities before averaging.

| Bob | Largest cell difference | Alice + if Alice first | Alice + if Bob first | Alice + in equal mixture |
|---|---:|---:|---:|---:|
| 0° | 0.0124932 | 75.0000% | 75.0000% | 75.0000% |
| 22.5° | 0.0142658 | 75.0000% | 73.5734% | 74.2867% |
| 45° | 0.0076818 | 75.0000% | 75.0000% | 75.0000% |

Lambert gives 75% throughout and cell agreement to floating precision. A test of the two endpoint singles alone misses this rival. An intermediate angle catches it. The disagreement is internal to a hypothetical model. No laboratory signal was measured.

## 3 · The one-stretch argument

**Status.** Conditional mathematical argument on continuous angles, written here for review. This is outside the existing Lean theorems. No claim of priority. Related work by Han and Choi [fixes the first law and varies the second](https://arxiv.org/abs/1208.2814) and [studies a stronger order condition in a quantum framework](https://arxiv.org/abs/1307.2026). Here the particular transport and restricted angular response do substantive work.

### Assumptions to attack

1. One ideal intact, two-ended, real planar preparation with $T=\mathrm{diag}(a,b)$, $a>b>0$. Each analyzer has perpendicular ports $e_x=(\cos x,\sin x)$ and $e_{x+\pi/2}$. Transport the selected port by $T$ and use its direction. These are [C2 and the contraction in chainOrder](../../../../theories/aylott/Aylott/Medium.lean#L219). The direction of logical conditioning says nothing here about propagation time.
2. Both orders occur with fixed positive weights. The first-end law is an unknown function of its own setting and preparation only. Either lab can have its own function.
3. On the driven end, after conditioning on the selected port, the only effect of the other lab is to rotate the anchor. At that lab the offset has one fixed probability density $\rho$ supported on $[-\pi/2,\pi/2]$ in **doubled phase**. Neither force magnitude nor a branch label changes this density. The sign is $\mathrm{sgn}\cos(\delta-2x)$ at director offset $x$. Evenness is unnecessary.
4. All trials count. The **mixed** local sign frequencies must be independent of the remote setting in both directions for every pair of real analyzer angles. Equal joint laws before averaging are not assumed.

### From the two moving directions to the only possible weights

Let $f(x)$ be the driven mean sign at Alice. Write $p_\beta$ for the probability of Bob’s along port when he goes first. The two directions at Alice are $u=\arg(Te_\beta)$ and $v=\arg(Te_{\beta+\pi/2})$, read modulo $\pi$.

The Alice-first contribution to Alice’s singles is fixed as Bob turns. Subtract it from the mixture, then divide by the positive Bob-first weight. Comparing Bob’s setting $\beta$ with zero gives

$$
p_\beta f(x-u)+(1-p_\beta)f(x-v)=(2p_0-1)f(x). \tag{1}
$$

A perpendicular turn flips the sign. Thus $f$ has period $\pi$ and only odd harmonics $e^{2inx}$. Its first Fourier coefficient is $(2/\pi)\int\rho(\delta)e^{-i\delta}\,d\delta$. Its real part is strictly positive because the density places its mass inside the half-circle up to endpoints of measure zero.

Take a Fourier coefficient of (1). For each surviving harmonic, division by that coefficient gives

$$
p_\beta e^{-2inu}+(1-p_\beta)e^{-2inv}=2p_0-1. \tag{2}
$$

Let $D_+=a^2\cos^2\beta+b^2\sin^2\beta$, $D_-=a^2\sin^2\beta+b^2\cos^2\beta$. For $n=1$ the imaginary part vanishes. At any oblique angle $\sin 2\beta\ne0$, the two sines are $ab\sin(2\beta)/D_+$ and $-ab\sin(2\beta)/D_-$. Hence

$$
p_\beta=\frac{D_+}{D_++D_-}=\frac{a^2\cos^2\beta+b^2\sin^2\beta}{a^2+b^2}.
$$

The real part then gives $2p_0-1=(a^2-b^2)/(a^2+b^2)$. At a vertical setting the two directions exchange, so (2) fixes $p_{\pi/2}=1-p_0$. The squared lengths arose in expressing double angles of the transported directions. No principal-axis lottery was needed.

### From the varying gap to the only possible density

Square the modulus of (2) and compare with $n=1$. Since $p_\beta(1-p_\beta)>0$,

$$
\sin^2(n(u-v))=\sin^2(u-v).
$$

As $\beta$ moves from 0 to $\pi/4$, the gap moves continuously from $\pi/2$ to $2\arctan(b/a)$ up to choice of sign and period. These are distinct. Two different integer frequencies cannot have identical squared sines on an interval. Only $n=\pm1$ remain.

The mean sign is continuous because it integrates a density over moving arcs. Fourier uniqueness therefore gives $f(x)=A\cos(2x)+B\sin(2x)$ everywhere. Alignment gives $f(0)=1$ and the bound $|f|\le1$ gives $B=0$. Finally, for $0\le x\le\pi/2$,

$$
f(x)=1-2\int_{-\pi/2}^{2x-\pi/2}\rho(\delta)\,d\delta=\cos(2x).
$$

Differentiation almost everywhere recovers $\rho(\delta)=\cos(\delta)/2$. Exchange Alice and Bob for the other first law and driven density. This is the continuous angular counterpart of the inverse-scan idea in [scanJoint](../../../../theories/aylott/Aylott/Balance.lean#L218).

**Existence and order check.** For any selected pair of ports $e_i,e_j$, the first probability $\|Te_i\|^2/(a^2+b^2)$ times the driven arc probability $(e_j^\mathsf{T}Te_i)^2/\|Te_i\|^2$ is $(e_j^\mathsf{T}Te_i)^2/(a^2+b^2)$. This expression is symmetric because $T$ is symmetric. Thus the resulting joint laws agree cell by cell. This last formula is an independent mathematical check. The contestant continues to compute arc integrals.

**Limits.** Equal strengths preserve a right angle. At rank one the transport can vanish. Neither case supports the varying-gap step. Finite angles, real losses, GHZ, broken ends, the nature of the medium and a dynamical origin for the transport all remain open. Geometry, the fixed angular family and the half-circle sign rule carry real information. The result constrains observable probabilities and a density within that representation. Many microscopic pictures could realize them.

## 4 · What a detector could reveal

**Numerically checked in the prior session’s script, rerun here.** With ideal intact stretched pairs using the NIST coefficients, hold Alice at −25.9° from vertical and change Bob from −4.2° to +25.9°. The pass probability is 23.7918% and high drive is 70.7107% for both settings. The joint probability of pass **and** high changes from 8.71794% to 10.80928%. A lab that could read both would have information about the other setting. The separately reproduced 92.6777% game result uses a different, perfectly balanced pair and a **shared** faithful margin. [The earlier sampler](../../../../theories/aylott/derivations/10_c4_margins_signalling.py#L39) returns the same draw twice by construction. The binary implementation does not force that coupling. Both findings concern ideal extensions. Neither is a measured signal.

**Conditional consequence.** Suppose the record contains the bit and a bin $D$ generated on the driven end by a fixed noisy channel $K(D\mid\delta)$ from the offset alone. Assume the local-first joint record remains remote-blind. Consider the **unnormalized** signed expectation $\mathbb E[S\,1_D]$. Its density in the integral is $\rho_D=\rho K(D\mid\delta)$ of mass $m_D$. No-signalling of the full record gives (1) for this expectation too. For $m_D>0$ divide by $m_D$ and repeat the proof. It forces $\rho_D=m_D\rho$ almost everywhere. Hence each such bin must be uninformative about the driven offset. This covers a drive-only threshold, independent readout noise and a missing category when the bit remains available. A zero-mass bin is immaterial.

A detector that depends on the port, force magnitude, signed result or absolute anchor in another way needs a separate calculation. If a missing event erases the bit, the assumed joint record has changed. A null test for one readout does not select a unique alternative. The [README](../../../../theories/aylott/README.md#L191) and [manifest](../../../../theories/aylott/theory.yaml#L48) need this qualification before their analog claims are relied on.

## 5 · The empirical test worth protecting

**Observed data issue.** In [scanblue1_R.dat](../../../../data/weihs-1998/scanblue1_R.dat#L32), lines 32 and 33 at 35 V match in all 40 fields. Line 34 is another 35 V record with different counts. The [builder](../../../../evals/quantum/bell-photons-innsbruck-1998/build.py#L30) sends zero-based data row 27 to scoring and 28 to calibration. Four of 84 scored correlations therefore appear in the calibration. This invalidates a claim of complete separation for the original split. It applies to every row using that split.

**Retrospective numerical check.** I used the [existing independent curve fitter](raw/continuum_checks.py#L201) after matching all embedded counts to the checkout. The second line below removes only the duplicate from calibration, preserving both distinct scored measurements at 35 V. The last line removes the whole voltage everywhere. Row parity was assigned before masking. Entries are strict summed χ² with the same binomial errors and no extra prediction variance. These are sensitivity checks on already explored data. They leave the official harness results unchanged.

| Split | Calibration values | Scored values | Common contrast, 5 fitted | Factorized, 7 fitted | Independent, 8 fitted |
|---|---:|---:|---:|---:|---:|
| Historical | 84 | 84 | 287.60 | 93.80 | 93.86 |
| 35 V only in scoring | 80 | 84 | 289.31 | 95.84 | 95.96 |
| Omit 35 V entirely | 80 | 76 | 248.46 | 83.78 | 83.98 |

The smaller contrast model still buys one fewer fit with very similar residuals. The common-contrast failure survives. The independent script already rotates the withheld switch pair on the old scan. With first-order calibration covariance, its four exploratory values of χ²/21 are 0.985, 1.486, 0.751 and 1.584. Those folds share data.

**Next test.** The second [scanblue_R.dat](../../../../data/weihs-1998/scanblue_R.dat) has 22 data rows of 30 fields. The [current reader](../../../../evals/quantum/_shared.py#L103) skips anything shorter than 39. File names and different evaluation dates do not establish independent runs. The first row was seen in review. File dimensions and duplicate status were inspected. No fitting was done on this file.

1. Have an independent custodian check acquisition overlap, the count layout, duplicated settings and correspondence with the printed correlations. Exclude the exposed row from a protected test. If provenance cannot establish separation, keep the result exploratory or use another scan.
2. Before revealing withheld counts, freeze the relation, the 11 switch pair as the omitted curve, treatment of repeats, sign convention, voltage model and uncertainty calculation. Hide derived fields such as the printed CHSH statistic and totals that can disclose the omitted counts.
3. Fit only curves 00, 01 and 10. Predict the whole 11 curve, **including phase**, using the shared voltage slope and the complex curve coefficients $C_{11}=C_{01} C_{10}/C_{00}$. Require a well-resolved nonzero denominator and physical contrast. Record an abstention if this cannot be met. Charge all recalibration.
4. Compare with common contrast and the same factorization on the quantum control. An unconstrained fourth contrast is unidentified with no data for that pair. Require an explicit fallback or record that gap. Score the complete curve with propagated calibration covariance and publish strict residuals too. Set the rejection criterion before reveal, for example a 1% tail under a predeclared parametric bootstrap repeating calibration and prediction. Check power against preselected departures.
5. Success supports a reusable apparatus constraint, which either theory can use. Failure challenges that constraint. Neither result alone decides whether an elastic medium exists.

## 6 · Where dynamics and gravity fit

The [21:50 strategy note](../../../../log/2026/12/2026-12-20-2150-hyperslice-evals-ho-hum-vs-badass/2026-12-20-2150-hyperslice-evals-ho-hum-vs-badass.md) appeared during this review. Its best insight is to ask which *set* of results a single mechanism buys. I would change its launch order.

- **Dynamics.** First isolate the assumptions in §3. Then give a proposed field equation a precise job. Derive the map from a clamped port to the other end's direction, explain why changing the magnitude of the force leaves the angular spread unchanged, and specify how configurations are sampled. Use the same derivation on balanced and stretched preparations. Change the excitation or sampling convention without changing the equation. If the prediction moves, count the statistical input separately. A motion equation by itself may leave the ensemble unspecified.
- **Gravity.** Wait for a candidate field, a source coupling and a detector response. The [polarization eval](../../../../evals/lorentz/gw-polarization/eval.yaml#L25) penalizes three classes with **no tensor component**. It assigns the same target to pure tensor and a mixture containing tensor. A breathing mode alongside tensor modes therefore escapes this test. A displacement mode also needs a derivation connecting it to measured strain. Apply the test if the proposal actually predicts a tensor-free radiation field in the eval's regime.
- **Matter waves.** Keep [the atom-interferometer G comparison](../../../../evals/cross/big-g-matter-wave/eval.yaml#L9) as a long-term transfer target. It supplies bulk G and asks for one reduced G. A good result needs to show how the same dynamics gives the differential phase and how the reduction maps it back to the reported number. Repeating the input can pass that scalar comparison while leaving the phase unexplained.

**Small pilot.** Give one reviewer the proof and another the task of breaking it, with a one-hour cap each as a planning choice. Ask for one counterexample under all premises, or a precise account of which premise must be relaxed to get one. Include the balanced control, the hidden seventh harmonic and the joint readout. Stop at the first reproducible contradiction and archive it. If the result survives, make the next dynamics task justify the premise doing the most work. A separate data custodian can protect the next curve without exposing its outcomes.

## 7 · What to keep and what to defer

**Observed baseline.** The [logged scorecard](../../../../log/2026/12/2026-12-20-2108-golf-asymmetric-tensor-vs-aylott/normalized/scorecard.md#L22) is the source for the harness axes. Five raw passes include diagnostic Delft and marginal Munich. June contributes 20.55 of Munich’s 21.13 χ². Preserve that discrepancy. [Answer differences](../../../../log/2026/12/2026-12-20-2108-golf-asymmetric-tensor-vs-aylott/raw/ablation/compare.txt#L7) are at roundoff on three challenges and below the board’s separation threshold on Innsbruck and NIST. Both changed apparatus choices followed exposure to scores. The asymmetric-tensor row and Aylott share no scored challenge in this comparison.

| ThingBadness axis | Aylott v0.2 evidence and method |
|---|---|
| Prediction error | Strict harness, 0 explicit FAIL, 1 marginal, 1 − mean answered closeness 0.0562. Three firm passes of seven, none credited as its own. |
| Coverage gaps | 3 counted gaps, 0 recognized TODO, 0 missing runs. The [abstention string](../../../../theories/aylott/Aylott/Bell.lean#L262) misses the required prefix and references deleted Python code. |
| Description burden | 75,938 bits per harness. Leaving out the two proof files saves 18,080 bits in joint compression. The separate executable ablation costs 57,698 bits. |
| Unexplained information | 2 declared choice bits, 0 charged literal bits, 0 carries-answer flags and 0 imported code share by harness. |
| Freedom to fit | 12 fitted or inferred apparatus numbers from the README, 4 + 7 + 1. Probe detects 4 + 5, reaching its ceiling on Innsbruck. Empty global parameter list. |
| Unique machinery | — Per-eval attribution has not been measured. |
| Fragility | 0 listed fragility flags in the log. Two cells have attribution flags, Munich insensitive and Innsbruck fits-many-numbers. |
| Computational burden | 0.42 seconds inside the row in the logged counted scope. Memory — unmeasured. Generic code enumerates all orders and all sign tuples. |
| Physical assumptions | 6 named clauses by manual inventory. The candidate result trades two distribution choices for the explicit premises in §3. No new count claimed. |
| Unused machinery | 0 of 5 answered cells changed when proofs were removed. Proofs have verification value. Other unused code — no comprehensive ablation. |
| Transfer cost | — No protected frozen-core transfer reported. |
| Inconsistency | [Lean numerical checks](../../../../theories/aylott/derivations/check_output.txt) report maximum sampled order-to-mean cell deviation about 1.11 × 10⁻¹⁶ for the tested strings. The analog extension gives the 2.09 percentage-point joint discrepancy in §4. |
| Unsupported claims | Manual review finds the blanket readout claim and the asserted unique alternative to a null result too strong. Complete count — no exhaustive inventory. |

**Recommended sequence.** First give the argument to a skeptic with the task of constructing a valid counterexample. Relax one premise at a time, starting with dependence on force magnitude or on order weights. A finite scan cannot establish continuum uniqueness. Ask for a counterexample meeting all the stated assumptions, a precise weakened theorem, or a proof reviewed against the actual code. A proof of the trigonometric step on real angles needs a separate plan from the existing integer-grid lemmas.

Second, protect the scan and test the apparatus relationship. The Physics Golf skill has [one author-graded baseline](../../../../.skilllab/golf-physics-aylott/05-mutations/reports/m000-baseline.md). Blind-test fixtures 01, 06 and 08 plus a duplicate-row case before scaling up. Retain the untracked TypeScript grid work in the separate `aylott-tla-ts` checkout. It could exercise finite counterexamples. Keep Lean canonical.

**Reproduction.** Run [aylott-checks.py](raw/aylott-checks.py) with Python 3.10+ from the repository root using the options *-IB*. It checks the hashes of the old scan and the two original handoff scripts before using them. The option *--synthetic-only* needs no research files. The checks do not call the harness, alter a split on disk, or write any results. The proof and the synthetic example are separate from the archived performance measurements.

The two original handoff scripts are preserved with a trailing blank line removed from the curve fitter under `raw/` and used by default.
[Captured output](normalized/checks.txt) includes the retrospective split audit.
The [interactive plot source](raw/aylott-angle-test.html) is a Codex visualization fragment.
For a fully offline reproduction, run the script.

```sh
python3 -IB log/2026/12/2026-12-20-2206-aylott-one-stretch/raw/aylott-checks.py
```
