# lorentz/vacuum-dispersion-lhaaso

**Question.** The same as [lorentz/vacuum-dispersion-grb](../vacuum-dispersion-grb/README.md), asked of
another burst with another instrument at energies a hundred times higher: photons of different energies
leave a source at redshift *z* together; how much later does a photon arrive per GeV of its energy, and
per GeV²?

    arrival delay(E) = τ₁·E + τ₂·E²        (positive: high energies late)

It reuses the observable `lorentz.photon_time_of_flight`, so every theory that answers the Fermi eval
answers this one with no new code.

## Data

GRB 221009A at z = 0.151, more than 64,000 photons between 0.2 and 7 TeV in the first 4000 s, seen by
LHAASO (Z. Cao et al., arXiv:2402.06009, Table I; data file
[data/lhaaso-grb221009a/liv.yaml](../../../data/lhaaso-grb221009a/liv.yaml)). The paper works with
dimensionless parameters, η₁ = s·E_Pl/E_QG,1 and η₂ = 10⁻¹⁵·s·E_Pl²/E_QG,2², and its Eq. (3) turns them
into lags:

    τ₁ = η₁ · κ₁ / (H₀ E_Pl)              = η₁ × 5.87e-3 s/GeV
    τ₂ = (3/2) · 10¹⁵ η₂ · κ₂ / (H₀ E_Pl²) = η₂ × 7.77e-7 s/GeV²

with κ₁ = 0.1563 and κ₂ = 0.1683 computed from the paper's cosmology (Ω_M = 0.315, H₀ = 67.36).

| | published (likelihood fit, 95%) | scored as |
|---|---|---|
| η₁ | 0.003 in [−0.11, 0.12] | τ₁ = (0.18 ± 4.06) × 10⁻⁴ s/GeV |
| η₂ | 0.01 in [−0.31, 0.32] | τ₂ = (0.08 ± 1.25) × 10⁻⁷ s/GeV² |

**Error model (ours, stated before any theory was run).** Of the three results in Table I we score the
likelihood fit with MINOS errors, the only one printed with both a best fit and limits after the bias
correction. The 95% interval is read as the central 95% of a Gaussian (σ = half-width/1.96); the linear
σ is enlarged by 18%, the larger of the two shifts the paper reports for extreme models of the
extragalactic background light. The cross-correlation intervals (1.65 and 1.8 times wider) are typed and
not scored. Because the Gaussian is ours, the verdict is a band: PASS for χ²/dof ≤ 2, TENSION up to 4.

What the numbers mean for a theory:

- linear dispersion at the Planck energy (η₁ = 1) is τ₁ = 5.9 × 10⁻³ s/GeV, 14σ on this burst. The
  paper's own statement is E_QG,1 > 10 E_Pl at 95%. On the Fermi eval the same theory is TENSION;
- quadratic dispersion needs E_QG,2 above about 7 × 10¹¹ GeV, i.e. a structure finer than about
  10⁻²⁷ m for a lattice (ω = (2c/a) sin(ka/2), E_s = √12 ħc/a).

## What is theory-laden

See `theory_laden` in [eval.yaml](eval.yaml). The three that matter most: the bias correction (the
raw best fits, 0.066 and 0.20, are moved to 0.003 and 0.01 by subtracting the mean of shuffled data
sets); the assumption of one intrinsic light curve at all energies; and the correction for absorption
on the extragalactic background light, which assumes standard pair production.

## Counted

Yes. It is a different burst, instrument and energy range from the Fermi eval. The two evals share
the observable and the form of the effect.

## Who is favoured

Lorentz invariance (a null result). `lqg-linear-dispersion` is named under `selected_for`: its
failure here was known when the eval was added.

## Known weaknesses

- One burst. No holdout.
- The centre of the Gaussian depends on a bias correction as large as our σ.
- No handle for the null (see the Fermi eval's README); three off-grid redshifts are asked instead.
