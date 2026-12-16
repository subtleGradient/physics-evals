# lorentz/fine-structure-drift

**Question.** Has the fine-structure constant α = e²/ħc changed between an earlier epoch and now, and at
what fractional rate per year?

**Why it is in this pack.** The third leg of the equivalence principle, next to "no preferred frame"
and "all bodies fall alike", is that the laws of non-gravitational physics are the same at all places
and times (local position invariance). A medium whose state evolves with the universe (a density, a
scalar field, the size of an extra dimension) generically makes the constants of atomic physics
drift at a rate of the order of the expansion rate, 7 × 10⁻¹¹ per year. The measurements are five to
six orders of magnitude below that.

**Two sectors.** A theory that predicts a drift needs its cosmology (how its field evolves) and its
electromagnetism (how α depends on the field) in one calculation. For the status quo the answer is a
postulate, not a calculation, so this eval is *not* the two-sector calculation the board is looking
for as far as the status quo is concerned; it is one for any rival with an evolving medium.

## Data

Table 1 of Will's review (arXiv:1403.7377, p.15; data file
[data/constants-drift/will2014_table1.yaml](../../../data/constants-drift/will2014_table1.yaml)):

| case | epoch (redshift) | published | scored as (per year) |
|---|---|---|---|
| clock-comparisons | 0 | < 1.3 × 10⁻¹⁶ | 0 ± 0.65 × 10⁻¹⁶ |
| oklo-natural-reactor | 0.15 (1.8 billion years) | < 0.5 × 10⁻¹⁶ | 0 ± 0.25 × 10⁻¹⁶ |
| rhenium-187-meteorites | 0.45 (4.5 billion years) | < 3.4 × 10⁻¹⁶ | 0 ± 1.7 × 10⁻¹⁶ |
| quasar-spectra | 0.2 – 3.7 | (6.4 ± 1.4) × 10⁻¹⁶ (Webb et al.) and (−0.6 ± 0.6) × 10⁻¹⁶ (Srianand et al.) | (0.5 ± 2.5) × 10⁻¹⁶ |

**Error model (ours, stated before any theory was run).**

- *Limits.* The table gives no confidence level. A limit L is scored as 0 ± L/2. The one row whose
  central value the review also prints fits (limit 1.2, measurement −0.6 ± 0.6, in 10⁻¹⁶).
- *The quasars.* Two groups disagree by 4.6σ. Their weighted mean is scored with its error multiplied
  by √χ² = 4.6 (the Particle Data Group's scale factor for discrepant results). With Webb et al. alone,
  zero would be at 4.6σ; with Srianand et al. alone, at 1σ. Neither choice is made; the case carries
  little weight either way (its σ is ten times the Oklo one).
- Because the Gaussians are ours the verdict is a band: PASS for χ²/dof ≤ 2, TENSION up to 4.

What the numbers mean for a theory: a drift at the Hubble rate (7.4 × 10⁻¹¹ per year) is excluded by a
factor of about a million; a theory needs |α̇/α| below about 10⁻¹⁶ per year, i.e. below 10⁻⁶ of the
expansion rate, or a reason why α decouples from its evolving field.

## What is theory-laden

See `theory_laden` in [eval.yaml](eval.yaml). The strongest bound (Oklo) is also the most model-dependent:
it assumes that only the electromagnetic part of one nuclear level moved. The table is a secondary
source. A mean rate says nothing about a constant that oscillated or changed only early.

## No handle for this null

There is no symmetry-breaking input to which an honest zero would respond. Three off-grid epochs are
asked instead (z = 1, 6 and 1100).

## Who is favoured

A constant α. `gamow-1967-varying-charge` is named under `selected_for`: it was written with the eval,
its failure known.

## Known weaknesses

- Limits without confidence levels, from a review.
- The other constants of the same table (the weak coupling, the electron–proton mass ratio) are typed
  and not asked.
- The board's other drift eval, dynamics/g-dot, shares the idea and one input (the Hubble constant)
  and none of the data.
