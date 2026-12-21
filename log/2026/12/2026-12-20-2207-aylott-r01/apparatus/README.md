Source: [[log/2026/12/2026-12-20-2206-aylott-one-stretch/2026-12-20-2206-aylott-one-stretch|One-stretch argument, §5]]

# Can three switch pairs predict the fourth?

**Keep the factorization as a candidate. Investigate a systematic error before treating it as established.**
On the historical Innsbruck scan, 32 of 41 correlations for pair 11 fall below the prediction.
The first 16 residuals, from −100 through −25 V, are all negative. The largest discrepancy is at −75 V.
We saw this pattern **after** inspecting the errors. The second scan remains untouched by this pilot.

## What was tested

**Observed.** The [historical scan](../../../../../data/weihs-1998/scanblue1_R.dat) records coincidence
counts for four pairs of switch positions at each voltage. Read the column switch first and compute
$E=(N_{same}-N_{different})/N$ among detected coincidences. The [reader](pilot.py) pins the raw SHA-256,
checks totals and printed correlations, drops the second identical 40-field record at 35 V and keeps both
distinct records there. All three calibration curves use every retained voltage. All measurements of pair 11 are
omitted from calibration. This retrospective split differs from the [official alternating rows](../../../../../evals/quantum/bell-photons-innsbruck-1998/eval.yaml).
The original choice of factorization and the earlier leave-one-curve checks already involved this scan.

**Assumed.** Use $E_{ij}(U)=\Re[C_{ij}\exp(i\omega U)]$ in volts, with positive slope and the overall
singlet sign absorbed into the coefficients. An additive phase per switch and multiplicative contrast per
switch imply $C_{11}=C_{01}C_{10}/C_{00}$. This is a test of the apparatus response shared by Aylott
and an equally constrained quantum control. Their predictions coincide algebraically. It cannot select a
physical medium. Removing the relation leaves the fourth contrast unidentified. A stronger rival uses a
single contrast for all four pairs.

**Fitted and predicted.** Fit a shared slope and three phases with three contrasts (seven real numbers)
or one (five) by weighted least squares on pairs 00, 01 and 10. For each candidate the 11 phase and
contrast follow without extra fitting. The primary model predicts slope 0.0319052 rad/V, phase at zero
−2.936218 rad and contrast 0.914380. All reported scores are sums over the indicated number of test points.

| Historical split | Model | Strict χ² | With calibration covariance |
|---|---|---:|---:|
| 41 points | Factorized | 75.055 | 62.712 |
| 41 points | Common | 282.359 | 226.367 |
| 39 points, omit 35 V entirely | Factorized | 71.661 | 57.779 |
| 39 points, omit 35 V entirely | Common | 283.288 | 225.175 |

**Numerically checked.** The bootstrap below gives a tail fraction of 0.0220 (Monte Carlo SE 0.0015)
for the factorized model, above the proposed 1% rejection threshold. A separate **post hoc** check finds
a mean observed minus predicted correlation of −0.013453, against a simulated SD of 0.003337. None of
9,999 null refits had a mean that large in absolute value. This diagnostic was chosen after seeing the
data and has no multiple-testing adjustment. It is a reason to test the signed bias on a new run.
Possible sources include a nonzero offset, calibration error, time drift or a bad response law.
The residuals alone cannot assign a cause.

## Protocol to freeze before any new reveal

1. A separate custodian must establish acquisition independence, check the count layout, and verify totals
   and sign conventions against printed values. Exclude the previously exposed first row and copies of it.
   Remove exact duplicate records, keeping the earliest. Retain distinct repetitions. Resolve ambiguous
   duplicates or overlap before testing. If independence cannot be established, report exploratory evidence only.
2. Pin this code revision, environment, source hashes and row exclusions. Give the predictor only the JSON
   array of seven-field rows described in [predict.py](predict.py). Withhold all 11 fields, overall totals,
   singles, printed statistics, CHSH and metadata. Reject extra columns. Schema validation cannot catch
   a mislabeled field, so the custodian checks mapping independently. Run the predictor with no access to
   the source data, then hash the input and JSON forecasts before supplying the withheld counts to a scorer.
3. Use the coded search of 0.25 to 2.75 cycles across the voltage span. Its coverage, frequency separation,
   conditioning and five-standard-error contrast guards are analyst choices. Abstain on failed guards, an
   unresolved denominator, unphysical contrast or fit failure. No clipping or fallback to pair 11.
4. Take $\sigma^2=\max(1-E^2,1/N)/N$ per pair. With the weighted training Jacobian $J$ and unweighted
   prediction Jacobian $G$, use $V=\mathrm{diag}(\sigma_{11}^2)+G(J^TJ)^{-1}G^T$.
   The primary statistic is $r^T V^{-1}r$ for the complete 11 residual vector. Also report strict scores
   using shot noise alone and the signed mean as a secondary diagnostic. This linearization ignores drift
   and assumes independent binomial fluctuations conditional on each observed count total.
5. Draw 9,999 parametric replicates with NumPy default RNG seed 2207001 from the fitted factorized model,
   repeating calibration, prediction, shot errors and covariance. Reject at $(1+\#\{T^*\ge T\})/(1+B)\le0.01$
   conditional on $B$ usable draws. More than 5% failed recalibrations makes the result inconclusive.
   Controls and signed errors do not change the primary verdict. Simulate 11-only faults of −0.03 contrast
   and +0.10 rad phase. In this historical design their rejection fractions were 64.39% and 100% respectively.
   Estimate power anew for the proposed design before reveal, using simulated counts. Weak power limits
   what a null result can establish.

## Reproduction and cost

Parent `23d85c86`, branch `codex/aylott-r01-apparatus`. From the repository root with Python 3.12.15,
NumPy 2.5.5 and SciPy 1.18.1, the first command reproduces [results and strict residuals](results.txt).
The second command is the prediction-only interface for a custodian.

```sh
d=log/2026/12/2026-12-20-2207-aylott-r01/apparatus
.venv/bin/python -B "$d/pilot.py" --draws 9999
.venv/bin/python -IB "$d/predict.py" < calibration.json > forecast.json
```

The rounded synthetic test recovers the withheld phase within 0.002 rad and contrast within 0.002.
Changing only that phase by 0.10 rad leaves the forecasts fixed and raises propagated χ² from 0.011 to
41.270. Tests cover voltage rescaling, duplicate packets, extra columns, zero counts, weak denominators,
unphysical contrast and positive semidefinite covariance. The executable predictor uses no row code.
The bootstrap used about 19 seconds locally. No official runs, benchmark edits, new theory charges or
protected transfer scores. The [parent vector](../../2026-12-20-2206-aylott-one-stretch/2026-12-20-2206-aylott-one-stretch.md)
remains the reference. Harness bits, fit-rank probes, memory, transfer cost on independent data and
experimental systematics remain unmeasured for this pilot.
