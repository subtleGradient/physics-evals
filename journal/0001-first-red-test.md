# 0001 — first red test: galaxy rotation curves

**Eval added:** `galaxies/sparc-rotation-curves` (153 SPARC galaxies, 2,654 velocities).

**Why this one first.** Machine-readable public data; inputs and outputs close to
what is observed; gravity from visible matter fails by a large factor; the rival
explanations differ in kind and in how many free numbers they need.

**Proof that it is a test** (`./pe selftest`):

```
ok   galaxies/sparc-rotation-curves
     ok   noise is red                   verdict FAIL, closeness 1%, chi2/dof 1.72e+04
     ok   oracle is perfect              verdict PASS, closeness 100.0%, chi2 0
     ok   oracle is caught               flags ['lookup-like']; carries 25439 bits to match 8623
     ok   mutation is detected           verdict FAIL, chi2/dof 589
     ok   malformed answers are errors   4 malformed replies rejected
     ok   data provenance                2 source(s) verified
```

**State of the board:** only the fixtures exist. Noise fails at 0% closeness. The
oracle passes at 100% and is flagged `lookup-like`; its net bits are negative
because it carries more digits than it reproduces.

**What shook out of the harness while doing this.**

- Closeness first had a floor of 41% for noise, because a random draw from a
  three-decade prior still lands within a factor of a few. The expected score of
  a random draw is now subtracted analytically, so noise is 0% by construction
  (unit test `test_noise_has_zero_expected_gain`).
- A convenience input (the total baryonic speed) made a correct Newtonian
  implementation look like a lookup table under the jitter probe, because the
  probe changed the components but not their precomputed sum. Redundant inputs
  are now forbidden by the eval checklist.
- `1.0` was counted as a two-digit literal. Trailing zeros carry no information.
- χ² survival probabilities underflow beyond about 38σ; the equivalent σ now uses
  the asymptotic tail.

**Next:** the first real theories — Newton with visible matter only (expected to
fail), then the status quo and the alternatives.
