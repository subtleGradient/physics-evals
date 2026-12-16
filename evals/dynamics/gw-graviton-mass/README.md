# dynamics/gw-graviton-mass

**Question.** Write the relation between energy and momentum of a gravitational wave in vacuum as

    E² = p²c² + A_α p^α c^α

For α = 0 (a rest energy, i.e. a graviton mass, m_g c² = √A₀), how large is A₀?

**What it can and cannot do.** No row on the board fails this eval; it cannot change any comparison
between rows. It adds a pass to every row with a massless graviton and takes one from nobody. It is a
gate for future rows that give gravity a mass or a dispersive medium.

**Why.** [dynamics/gw170817-speed](../gw170817-speed/README.md) compares the speed of gravitational
waves with that of light at one frequency. This eval asks whether gravitational waves of *different*
frequencies travel at the same speed: a massive graviton, or a medium with a length scale, makes the
low or the high notes of a chirp arrive out of step after a billion light-years.

## Data

LIGO–Virgo–KAGRA, *Tests of General Relativity with GWTC-3* (arXiv:2112.06861), Table VII: the combined
posterior of 43 binary-black-hole signals (data file
[data/lvk-gwtc3-dispersion/table7.yaml](../../../data/lvk-gwtc3-dispersion/table7.yaml)).

Published for α = 0: 90% bounds |A₀| < 1.88 × 10⁻⁴⁵ eV² on the negative side and < 0.89 × 10⁻⁴⁵ eV² on the
positive side, P(A₀ < 0) = 86%; and m_g ≤ 2.42 × 10⁻²³ eV/c² (with a prior uniform in the mass).

**Scored:** A₀ = (−0.805 ± 0.783) × 10⁻⁴⁵ eV², the Gaussian that satisfies both one-sided bounds (it
implies P(A₀ < 0) = 85%; the printed 86% was not used). Zero is 1.03σ from the mean. A graviton at the
paper's mass bound is at 1.78σ.

**Error model (ours, stated before any theory was run).** See `theory_laden` in [eval.yaml](eval.yaml).
Because the Gaussian is ours the verdict is a band: PASS for χ² ≤ 2 (1.41σ), TENSION up to 4 (2σ), FAIL
beyond. In terms of a graviton mass: PASS up to 1.7 × 10⁻²³ eV, TENSION up to 2.8 × 10⁻²³ eV.

## The other seven powers: typed, asked, not scored

The table gives the same three numbers for α = 0.5, 1, 1.5, 2.5, 3, 3.5 and 4. The same reduction
(`python3 evals/dynamics/gw-graviton-mass/check_reduction.py`) gives:

| α | unit | mean | σ | P(A<0) implied / printed | zero is at |
|---|---|---|---|---|---|
| 0 | 10⁻⁴⁵ eV² | −0.805 | 0.783 | 85% / 86% | 1.03σ |
| 0.5 | 10⁻³⁸ eV^1.5 | −0.260 | 0.188 | 92% / 91% | 1.38σ |
| 1 | 10⁻³² eV | −0.683 | 0.367 | 97% / 96% | 1.86σ |
| 1.5 | 10⁻²⁶ eV^0.5 | −2.247 | 1.115 | 98% / 98% | 2.01σ |
| 2.5 | 10⁻¹⁴ eV^−0.5 | +1.454 | 1.117 | 10% / 13% | 1.30σ |
| 3 | 10⁻⁸ eV⁻¹ | +1.358 | 0.747 | 3% / 2% | 1.82σ |
| 3.5 | 10⁻² eV^−1.5 | +0.577 | 0.436 | 9% / 7% | 1.32σ |
| 4 | 10⁴ eV⁻² | +0.357 | 0.285 | 10% / 15% | 1.26σ |

They are not scored because they are not eight measurements. All eight fits use the same 43 signals,
and zero sits at nearly the same distance in every one of them (between 1.0σ and 2.0σ; the spread of
the eight is 0.12 where independent fits would give 1): one fluctuation of the catalogue, seen through
eight templates. The correlations are not published. Scored as independent, zero would get χ² = 18.8 on
8, a TENSION that is the same 1.5σ counted eight times. The paper itself names two events that pull
the posteriors (GW200219_094415 and GW200225_060421) and shows the result without them only in a figure.
The theory is asked the other seven powers as unscored questions.

What the seven would mean for a theory, had they been scored: a term linear in E/E_Planck (α = 3) has
|A₃| = 8 × 10⁻²⁹ eV⁻¹, twenty orders below the bound; a quadratic term (α = 4) is bounded only at
|A₄| < 0.3–0.7 × 10⁴ eV⁻², i.e. a scale above about 0.01 eV, or a length below about 20 µm (ħc/0.01 eV).
Gravitational waves at 100 Hz are a poor probe of short-distance structure; the mass term is where this
measurement is sharp.

## One reading of ours: which column is which sign

The caption of Table VII, as printed, assigns the column headed "<" to A > 0. The numbers of the table
say the opposite, on two independent checks (the printed quantiles, reproduced to within 9 percentage
points in all 16 entries by the reading used and complemented by the caption's; and the graviton-mass
bound, which can only come from the A > 0 side). The eval uses the reading the numbers support. With
the caption's reading the scored mean would be +0.805 and zero would still be at 1.03σ, but a graviton
mass would be favoured instead of disfavoured.

## Who is favoured, and what it can rank

General relativity, mildly. No row on the board fails this eval and none was expected to: no famous
theory predicts a graviton mass near 10⁻²³ eV (the masses discussed for cosmic acceleration are near
ħH₀/c² ≈ 10⁻³³ eV, ten orders below). The eval is a gate for future rows that give gravity a mass or
a dispersive medium, not a calibrated ranking today.

## Known weaknesses

- One scored number, from a Gaussian reconstructed by us.
- Generation of the waves is assumed to be general-relativistic; only propagation is tested.
- No handle for the null; seven off-grid powers are asked instead.
- Shares its catalogue with lorentz/gw-polarization (different information in the same signals).

## Order of events

eval.yaml, build.py and the data file were written first. The status quo's answer (zero) was then run
once against them (PASS, χ² = 1.06) before the eval was committed; this README was written after that
run, and nothing in eval.yaml, build.py or the data file was changed after it. The commit message of
the red commit (fb93036) says "no file of the eval was changed after that run"; that is true of those
three files and not of this README.
