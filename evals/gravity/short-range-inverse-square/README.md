# gravity/short-range-inverse-square

**Question.** Two laboratory bodies attract across a gap of 50 micrometres to a few millimetres. Write
the potential of two point masses as Newton's times a sum of exponential corrections,

    V(r) = −(G m₁ m₂ / r) · [1 + Σᵢ αᵢ exp(−r/λᵢ)]        (G measured at large distance)

and give, for the stated range λ, the summed strength of every term with λᵢ ≥ λ.

**Why.** This is where theories with large extra dimensions, light moduli or a second, heavy
graviton make a statement that a table-top experiment can check. A compact extra dimension of size R
adds exponentials of range R/k with strengths of order one; the exchange of a scalar of mass m that
couples to mass with gravitational strength adds one of range ħ/mc. An exact inverse-square law
answers zero.

## Data

Two generations of the Eöt-Wash torsion balance with a rotating attractor (data file:
[data/eotwash-short-range/limits.yaml](../../../data/eotwash-short-range/limits.yaml)):

| case | paper | separations | published statement (95% confidence) | scored as |
|---|---|---|---|---|
| eotwash-2006-gravitational-strength | Kapner et al., arXiv:hep-ph/0611184, p.4 | 55 µm – 9.53 mm | \|α\| = 1 excluded for λ > 56 µm | α(56 µm) = 0 ± 0.51 |
| eotwash-2020-gravitational-strength | Lee et al., arXiv:2002.11761, p.5 | 52 µm – 3.0 mm | \|α\| = 1 excluded for λ > 38.6 µm | α(38.6 µm) = 0 ± 0.51 |

Typed and not scored: α = 8/3 excluded for λ > 44 µm (2006, p.4; the same data as the first case);
the best Yukawa fit of 2006, α = −0.0037 at λ = 2 mm with Δχ² = 3.5 (the largest excursion of a scan
over λ, so not an unbiased measurement at 2 mm); "toroidal radius less than 30 µm" (2020, p.5; the
strength assumed is in a reference that is not on this machine).

**Two numbers, and why not more.** Both papers give their exclusion curves |α|(λ) only as figures.
Lee et al. refer to Supplemental Material for the torques and the constraints in numbers; it is not
on this machine. Nothing was digitised from a figure. The eval would be far stronger with the
tabulated curves (or the 95 torque measurements of 2020 with their geometry): see the wish list in
[docs/session3/pk-gravity2b.md](../../../docs/session3/pk-gravity2b.md).

**Error model (ours, stated before any theory was run).** "|α| ≤ L at 95%" is scored as α = 0 ± L/1.96.
The fitted central values at these ranges are not published; both papers say no Yukawa term improved
the fit by 2σ at any range. Our σ can overstate the true one by up to a factor of two. Because the
Gaussian is ours, the verdict is a band: PASS for χ²/dof ≤ 2, TENSION up to 4, FAIL beyond. With two
cases this means: a theory fails if its summed strength exceeds about 1.0 at 56 µm and at 38.6 µm
together (χ²/dof = 3.84 for exactly 1 in both, TENSION), and fails outright above about 1.02·√(4/3.84).
A single case at α = 8/3 gives 27 on its own.

**The cumulative question is our reduction.** The experiments fit one Yukawa term at a time. Asking
for the summed strength of all terms of at least the stated range is valid because the exclusion
curves fall with range throughout the window: a longer-ranged term of equal strength is excluded at
least as strongly. It lets a theory with a tower of terms (extra dimensions) or with one term at
its own range answer without the eval knowing the theory's length. It is conservative for such a
theory, and it is not a fit of the theory's potential to the torques.

## What is theory-laden

See `theory_laden` in [eval.yaml](eval.yaml): electrostatic and Casimir shielding by a conducting
foil, the magnetic subtraction (about 1% of one signal in 2020), separations from capacitances, the
Newtonian torque computed from measured geometry with 17 floated parameters, the torque scale from a
gravitational calibration. A force coupled to something other than mass is seen with a
material-dependent strength (molybdenum and tantalum in 2006, platinum in 2020).

## No handle for this null

An exact inverse-square law has no length to vary, so there is no symmetry-breaking input to which
an honest zero would respond. The eval asks four off-grid questions instead (ranges of 1 µm, 10 µm,
100 µm and 1 mm): a theory answers them, a table of the two scored numbers cannot. A theory that
answers zero everywhere is flagged `insensitive`, which is neutral.

## Who is favoured

The inverse-square law: both papers are null results. The rows
`large-extra-dimensions-add-1998` and `gravity-cutoff-dark-energy-length` were written with the eval,
their answers known; they are named under `selected_for`.

## Known weaknesses

- Two scored numbers from one group and one technique.
- The σ is ours, and the centre is assumed to be zero.
- A theory whose deviation is a power law, or a sum of exponentials of mixed sign that could cancel,
  is not tested here and should abstain. A tower of terms of one sign (compact dimensions of any
  size) is tested conservatively: the sum over terms of at least the stated range understates it.
- A theory sitting exactly on a published 95% limit scores 1.96σ in that case by construction, so a
  gravitational-strength term of range above 56 µm lands at χ²/dof = 3.84, which is TENSION and not
  FAIL. The figures of the papers exclude such a term more strongly at longer range; those numbers
  are not on this machine.
