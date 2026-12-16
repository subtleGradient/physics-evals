# galaxies/kmos3d-peak-speed

**Question.** Given the redshift, the mass of stars and gas and the size of a rotating star-forming disc at
z = 0.6 to 2.6, what is the largest circular speed of its rotation curve?

**Why it is in the suite.** At these redshifts the rows of the board stop agreeing in kind. A dark halo is
denser when the universe is denser, and its share inside the disc depends on the halo recipe. A law with a
constant acceleration scale gives the same boost to the same disc at any epoch. A scale that follows the
expansion rate is three to four times larger at z = 2 and boosts more. A scale that falls as 1/(1+z) boosts
less. Visible matter alone gives no boost. The discs are dense (the Newtonian acceleration at the peak is of
the order of the local scale or above), so the differences are tenths of a dex in speed at most and the eval
lives or dies by its error model. That is why the error model below was written first.

**What was known beforehand, stated plainly.** The eval was asked for by the helper who owns `theories/fluid4d`,
after he had run his own check on these galaxies (`theories/fluid4d/derivations/11_output.txt`: thin disc, his
matching rule, his allowance of 0.075 dex on the mean residual per redshift bin). I read that file before
writing the error model: I knew that a thin-disc calculation leaves mean residuals of +0.16 and 0.00 dex for
Newton, +0.07 and −0.04 for a constant scale, +0.03 and −0.11 for a scale following H(z), in the bins z < 1.2
and z > 1.9. So `fluid4d`, `mond`, `teves` and `newton` are named under `selected_for`, with the
asymmetric-tensor rows, whose 1/(1+z) scale was already confronted with the paper's zero-points in
[PR-002](../prereg/README.md). The answers of `status-quo`, `quantized-inertia`, `verlinde-emergent`,
`mog-stvg` and `superfluid-dark-matter` were not known. What I took from the earlier check is the idea of
matching the two tables; the matching rule, the disc model, the radius, the error model and the verdict rule
are mine and differ from his.

## Data

- Table 3 of Übler et al. (2017, ApJ 842, 121): redshift, stellar mass, baryonic mass, maximum modelled
  circular speed and intrinsic dispersion of 135 discs. No identifiers, no sizes, no errors per galaxy.
- Table 5 of Wisnioski et al. (2019, ApJ 886, 124), the catalogue of the completed survey: redshift, stellar
  mass, H-band major-axis effective radius with its error, axis ratio, for 627 galaxies with a redshift.
- `data/kmos3d-ubler2017/peak_speed_values.yaml`: 15 numbers typed from the 2017 paper, each with its page.

**Matching.** A row of the first table is given the catalogue entry with the same stellar mass at table
precision (two decimals) and a redshift within 0.0015; it is kept only if that entry is the only candidate and
no other row claims it. 116 of 135 rows are matched; 13 have no candidate (their stellar mass was revised
between the two releases, or the galaxy has no size), 6 have several. The redshift differences of the matched
pairs have mean −0.0001 and rms 0.0004 (two reductions), which is why the window is 0.0015 and not the rounding
of 0.0005. Against the catalogue shifted by ±0.004 to ±0.012 in redshift the same rule finds a partner for 1%
of the rows: that is the chance rate, so about 0.2 false matches are expected among the rows whose true
partner is missing. The rule of `derivations/11` (redshift within 0.001, mass within 0.03 dex) has a chance
rate of 7% by the same test and matches 114 rows (one of them to an entry that a second row also accepts).
The two rules give the same partner for 104 galaxies and a different partner for none; 12 galaxies are matched
here only, 9 by his rule only (their stellar masses differ by 0.01 to 0.03 dex between the tables). His rule is
sound to about one expected false match; this one is tighter.

Checks (in `../tests/test_kmos3d.py`): 135 rows, 65 / 24 / 46 per band as in the paper's Table 1; median
speeds 239.1, 262.9, 257.1 km/s against the printed 239, 263, 260; median H-band radii of the matched galaxies
4.3, 4.8, 3.9 kpc against the printed 4.8, 4.9, 4.0 kpc (which are corrected to rest-frame 5000 Å, a correction
that enlarges the radii at z < 1.8). Four matched galaxies have radii of 1.4 to 1.9 kpc, below the 2 kpc at
which the parent sample is said to start; they are kept, because dropping them would be a choice made
after seeing them.

## What a theory is given, and what it is asked

The existing observable `galaxy.tully_fisher`, one case per galaxy:

| input | what it is |
|---|---|
| `stellar_mass_msun`, `gas_mass_msun` | table 3; gas = baryonic − stellar |
| `disk_scale_length_kpc` | R_e / 1.678, R_e the H-band effective radius at the angular-diameter distance of the paper's cosmology (H0 = 70, Ωm = 0.3) |
| `radius_outer_kpc` | 2.2 scale lengths: where the paper's model curve peaks ("v_circ,2.2 equals v_circ,max" to 1 km/s, their Sect. 4.3.3) |
| `v_baryon_outer_kms` | Newtonian speed there of all baryons arranged as the paper's mass model: an oblate spheroid of axis ratio 0.25 with exponential face-on surface density |
| `redshift` | table 3 |

The output `v_flat_kms` is read here as the maximum of the circular-speed curve (v_circ,max of the paper), not
as a flat speed. Every row that already answers `galaxy.tully_fisher` from the Newtonian pull at a stated
radius answers this with no change.

The thick-disc speed is computed in `build.py` (Abel inversion of the exponential, then the standard integral
for a spheroid) and tested: the thin limit is Freeman's disc, the round limit is G M(<r)/r, the density
projects back to an exponential, and the peak is 7.8% below the thin disc's, inside the paper's "3 to 8 per
cent". At 2.2 scale lengths the speed is 0.850 of that of a point of the same mass.

## Error model (ours), and why each term

The table has no errors. The paper prints what the errors are made of; the model uses those numbers and
nothing else, except term (d). All terms are in log10 of the speed, independent from galaxy to galaxy, added
in quadrature.

| term | size | where it comes from |
|---|---|---|
| (a) speed | 20 km/s (0.018 to 0.069 dex, median 0.034) | "The resulting median of the propagated circular velocity uncertainty is 20 km/s" (Sect. 4.3.2): observed velocity, dispersion and 20% on the axis ratio, which is the inclination error. The individual values are not published, so the median is used for all; galaxies seen nearly face-on have more than this and are not identified. |
| (b) baryonic mass | 0.075 dex | "uncertainties of 0.15 dex for stellar masses, and 0.20 dex for gas masses ... ~0.15 dex for baryonic masses" (Sects. 2.2, 4.3.1). The mass is an input, so its error is moved to the speed with a response. The Newtonian response ½ is used: it is exact for a baryon-dominated disc, which is what the paper and its companion (Genzel et al. 2017) say these are, and it is the largest response among the rows (a law near V⁴ ∝ M responds with ¼). A generous choice; the slope of the observed relation, used in `sparc-btfr`, would have given 0.04 dex. |
| (c) size | median 0.003 dex, at most 0.024 | the catalogue's error on R_e at the response −½ |
| (d) pressure support | median 0.014 dex, at most 0.077 | half of the galaxy's own correction log10(v_circ/v_rot), from its tabulated dispersion and Eq. (1) at 2.2 scale lengths. The correction assumes constant dispersion and constant scale height; how wrong that may be is not quantified in any paper on this machine. **This term is our choice.** |
| (e) bulges | 0.021 dex | "the effect of including a bulge on ... v_circ,max is on average no larger than 5 per cent" (Sect. 4.3.3) |
| total | median 0.088 dex, 0.080 to 0.122 | |

No intrinsic scatter is added. Verdict band on the pooled χ²/dof: PASS ≤ 2, TENSION ≤ 4, FAIL beyond. 30% of
the galaxies are held out.

**What the band means here.** With 0.088 dex per galaxy, a row whose speeds are right in the mean and scatter
by what the errors say has χ²/dof = 1. A uniform offset of 0.05 dex adds 0.3, one of 0.09 dex adds 1 (the edge
of PASS), one of 0.15 dex adds 3 (the edge of FAIL). So the scored verdict separates rows that differ by a
tenth of a dex in the mean and cannot separate rows that differ by a few hundredths.

**Beam smearing, inclination, thick discs, pressure support** — where each went: beam smearing and
inclination are inside the fitted target and inside term (a); the thickness is in the input
`v_baryon_outer_kms` (the paper's own template) and, as an assumption, among the common modes below; the
pressure-support correction is inside the target and term (d) is its uncertainty.

## Common modes, and the second treatment

Several errors move all galaxies together: the thickness assumed for the discs (up to 8% in speed between a
thin disc and the template), the stellar initial mass function and the calibration of the gas scaling relation
(no number is printed; the paper says its mass errors "likely underestimate the systematic uncertainties"),
the neglected atomic gas, sizes of light instead of mass, the cosmology used for masses and sizes. Some differ
between z ≈ 0.9 and z ≈ 2.3: gas is a larger share of the baryons at high redshift, and the pressure
correction is larger (the paper: 0.11 dex in mass at z ≈ 0.9, 0.18 dex at z ≈ 2.3).

The cases of this observable are scalars and the harness has no covariance between cases, so these cannot be
modelled as common in the score. The scored χ² therefore makes a uniform offset look more significant than a
common mode would (every galaxy pays for it), and, because the per-galaxy error is inflated by the full mass
error, makes a wrong trend look less significant. `diagnostics.py` (committed with the eval, before any row
answered it) prints for every row:

- the mean residual in the survey's three redshift bands with its standard error;
- the one common offset in log speed the row needs, in units of 0.075 dex (what the 0.15 dex of mass error
  allows at one sigma if all of it were common), and χ²/dof after removing it;
- the difference of the mean residual between the highest and the lowest band in units of its error, which no
  single common offset removes;
- the rule of `theories/fluid4d/derivations/11` applied to this eval's inputs (its bins, its 0.075 dex), so that
  the row's own committed rule can be read off; it is not this eval's rule.

Reading rule, fixed now: a row that needs a common offset beyond twice 0.075 dex, or whose band split exceeds
three of its standard errors, is not rescued by a common mode, whatever its scored band; a band split is
evidence against the row only as far as the redshift-dependent systematics above allow, and the README of a
row that leans on them has to say which one and how large.

## Who is favoured

The reduction is the status quo's (a Newtonian template, gas masses from relations calibrated in that
picture). The form of the question was asked for by a constant-scale row that had seen it was not
contradicted. The error model's largest term is sized for the Newtonian response ½, which gives the
constant-scale rows (`mond`, `teves`, `fluid4d`) more room than their own response needs. The paper's thick
template lowers `v_baryon_outer_kms` by 7.8% against the thin disc of `derivations/11` and so moves every row's
residual by about +0.035 dex: against `fluid4d` and `mond` at z < 1.2, for them at z > 1.9.

## Relation to PR-002 and counting

[PR-002](../prereg/README.md) used the paper's fitted zero-points of the same 135 galaxies to decide a
registered statement of the asymmetric-tensor model. That is a registry entry and not a scored cell; no eval
used KMOS3D before this one, so the eval counts (`counts: true`). It does not replace PR-002: the zero-point
comparison needs no sizes and compares with local galaxies; this eval needs sizes and compares each galaxy
with a calculation.

## Known weaknesses

- No error per galaxy is published; three fifths of the error budget is one number (0.15 dex) that the
  authors themselves call a likely underestimate of the systematics.
- Gas masses are predicted from star-formation rates, not measured. A row fails or passes partly on the
  scaling relation of Tacconi et al. (2017).
- The target is a model peak. A theory whose curve keeps rising beyond 2.2 scale lengths is asked only about
  that radius, and the sample was selected to show a turnover.
- The sizes are from the 2019 catalogue (for 102 of 116 galaxies from Lang et al. 2014), not necessarily the
  sizes the 2017 modelling used.
- 19 of 135 galaxies are lost in the matching; the lost ones are not a random subset (revised masses).
- Bulges are not given to the theory.

## Scores

Nothing above this line was changed after the first row answered. First run 2026-12-16 (probes off;
`fluid4d` and the two fork rows were run by their owners, the rest by the author of the eval or the reviewer).
Regenerate with `python3 evals/galaxies/kmos3d-peak-speed/diagnostics.py`; the full table is in
[diagnostics.out](diagnostics.out).

| row | what it does here | verdict | χ²/dof (holdout) | mean residual z<1.2, z>1.8 (dex) | common offset needed | χ²/dof, offset removed | band split |
|---|---|---|---|---|---|---|---|
| `quantized-inertia` | scale rising with the expansion rate | PASS | 1.33 (1.30) | +0.029, −0.095 | −0.015 | 1.32 | −0.123 ± 0.019 |
| `superfluid-dark-matter` | borrows the halo recipe | PASS | 1.38 (1.33) | +0.032, −0.076 | −0.006 | 1.39 | −0.109 ± 0.020 |
| `verlinde-emergent` | its point-mass response at that radius | PASS | 1.41 (1.39) | +0.037, −0.074 | −0.003 | 1.42 | −0.111 ± 0.021 |
| `status-quo` (and `lambda-cdm`) | baryons + abundance-matched NFW halo | PASS | 1.43 (1.50) | +0.067, −0.047 | +0.025 | 1.37 | −0.113 ± 0.020 |
| `mond` (and `teves`, `aest`) | constant scale fitted to local galaxies | PASS, TENSION if errors were 10% smaller | 1.69 (1.71) | +0.089, −0.019 | +0.051 | 1.38 | −0.108 ± 0.021 |
| `fluid4d` | constant scale made of Λ | PASS, TENSION if errors were 10% smaller | 1.88 (1.91) | +0.100, −0.011 | +0.060 | 1.44 | −0.112 ± 0.021 |
| `mog-stvg` | | TENSION | 2.25 (2.36) | +0.117, −0.010 | +0.069 | 1.68 | −0.127 ± 0.022 |
| `asymmetric-tensor-fork` | scale falling as 1/(1+z), its galaxy law at that radius | TENSION, PASS if errors were 10% larger | 2.38 (2.45) | +0.121, +0.013 | +0.083 | 1.55 | −0.108 ± 0.022 |
| `newton` | visible matter only | **FAIL** | 4.32 (4.53) | +0.186, +0.026 | +0.123 | 2.49 | −0.159 ± 0.026 |
| `asymmetric-tensor` (frozen) | plateau (a0(z) G M)^¼, no use of the size | **FAIL** | 8.75 (9.15) | +0.239, +0.251 | +0.253 | 0.91 | +0.012 ± 0.019 |

Positive residual: the row is too slow. `conformal-gravity`, `dark-matter-emulator` and `mond-simple-mu`
do not answer this observable.

**What the eval decides.**

1. Visible matter alone fails: too slow by 0.19 dex (a factor 1.5) at z < 1.2, and still failing after one
   free offset (2.49).
2. The frozen collaborator's row fails on the level: its plateau speed is 0.25 dex (a factor 1.8) below the
   measured peak at every redshift, 3.4 times the common-mode allowance. Its shape is the best of all rows once
   one offset is removed (0.91, no band split): the measured peak speeds do follow (M/(1+z))^¼ closely. The
   level it needs corresponds to an acceleration scale ten times larger than the one it states.
3. Every row that uses the size lands within χ²/dof 1.3 to 2.4, and their mean levels differ by at most
   0.09 dex at z < 1.2 and 0.11 dex at z > 1.8.

**What it does not decide.** The question it was built for: a constant acceleration scale against one that
follows H(z) against a halo recipe. Their common offsets (−0.015 to +0.060 dex) are all inside the 0.075 dex
that the mass error allows if it were common, and the scored order (the H(z) row first, the halo recipe next,
the constant scales last) rests on differences of 0.04 to 0.08 dex in the mean, which the stated common modes
cover (the thickness assumption alone is 0.035 dex). The scored order must not be quoted as evidence for a
scale that follows the expansion.

**How much the bands rest on one choice** ([sensitivity.out](sensitivity.out), written after the first run;
the eval is not changed by it). The mass term is three fifths of the error, and its size is the response with
which 0.15 dex of mass is moved to the speed. The order of the rows is the same under every choice; the bands
are not.

| mass term | choice | `status-quo` | `quantized-inertia` | `mond` | `fluid4d` | fork | `newton` |
|---|---|---|---|---|---|---|---|
| 0.075 dex | as scored: Newtonian response ½ | 1.43 PASS | 1.33 PASS | 1.69 PASS | 1.88 PASS | 2.38 TENSION | 4.32 FAIL |
| 0.060 dex | response 0.40: what the law of `mond` itself gives at the median acceleration of these discs (0.35 to 0.41 over the sample) | 1.93 PASS | 1.76 PASS | 2.30 TENSION | 2.56 TENSION | 3.26 TENSION | 5.90 FAIL |
| 0.040 dex | response 1/3.75, the slope of the local relation (the convention of `sparc-btfr`) | 2.99 TENSION | 2.63 TENSION | 3.62 TENSION | 4.05 FAIL | 5.16 FAIL | 9.34 FAIL |
| 0.100 dex | response ½ with 0.20 dex (the paper's figure for gas) | 0.92 PASS | 0.88 PASS | 1.08 PASS | 1.19 PASS | 1.51 PASS | 2.74 TENSION |

So the PASS of the constant-scale rows is a PASS only because they are granted the Newtonian response, which
is larger than their own (this was said before the run, under "Who is favoured"); with their own response
they are in TENSION while the halo recipe and the H(z) row still pass. With the paper's remark that 0.15 dex
is likely too small taken at face value, everything but Newton and the plateau law passes. The honest summary
of the bands is: Newton and the plateau law fail under every choice; nothing else is decided by the band.

**The thing every row gets wrong.** By the reading rule fixed above, a band split beyond three standard
errors is not rescued by a common mode. Every row that uses the size has one, of the same size: the discs at
z > 1.8 are 0.11 to 0.13 dex slower, relative to the prediction, than the discs at z < 1.2 (5 to 6 standard
errors). The halo recipe has it (−0.113) exactly as the constant-scale laws do (−0.108, −0.112) and the H(z)
law does (−0.123). It is therefore evidence against none of them in particular. [band_split.out](band_split.out)
(written after the first run, uses no theory) shows that for visible matter alone the split is −0.159; that it
is already in the medians of the paper's Table 1 with no matching (−0.138); that removing ALL gas leaves
−0.076, so an overestimate of the gas masses at high redshift cannot be all of it; and that dropping the
pressure-support correction makes it larger (−0.180), so that correction is not the cause. The paper's own
reading is that the dark share inside the disc falls with redshift faster than the simple recipe says; a
redshift-dependent error of the stellar masses or of the sizes would do the same. This eval cannot tell these
apart, and no row on the board predicts the step.

**The rule of `theories/fluid4d/derivations/11` on this eval's inputs** (his bins, his 0.075 dex; last column
of diagnostics.out): `fluid4d` +0.100 at z < 1.2, contradicted by its own rule; `mond` +0.089, contradicted;
`quantized-inertia` −0.095 at z > 1.9, contradicted; `status-quo` (+0.067, −0.047) and `verlinde-emergent`
(+0.037, −0.074) not contradicted (the latter by 0.001 dex). The difference from his own run (+0.070) is the
thick disc of the paper's template (about +0.03 dex after the law's own response) and the matching. His rule treats the whole allowance as a common mode and so reads
the same numbers more severely than the scored band does; both are reported, neither is hidden.
