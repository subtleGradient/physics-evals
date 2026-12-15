# lorentz/vacuum-dispersion-grb

**Question.** Photons of different energies leave a source at redshift *z* together. How much later
does a photon arrive per GeV of its energy, and per GeV²?

    arrival delay(E) = τ₁·E + τ₂·E²        (positive: high energies late)

**Why.** A vacuum that is a medium with a microscopic length (a lattice spacing, a healing length,
a core radius, a cutoff energy) is dispersive: waves whose length approaches the structure travel
at a different speed. Over billions of light-years a difference of one part in 10¹⁸ between 0.1
and 30 GeV becomes a lag of a second. Gamma-ray bursts with millisecond structure measure it.

A theory with dispersion relation E² = p²c²[1 − s·(E/E_s)ⁿ] predicts (arXiv:1305.3463, Eq. 3)

    τ_n = s · (1+n)/(2H₀) · κ_n / E_sⁿ

so the eval hands over κ₁, κ₂ (the expansion-weighted distances for a linear and a quadratic
effect) and H₀, and a theory only has to supply its own energy scale and sign.

## Data

Four bursts seen by the Fermi Large Area Telescope, with spectroscopic redshifts (Vasileiou et
al., arXiv:1305.3463):

| burst | z | τ₁ (s/GeV) | τ₂ (s/GeV²) |
|---|---|---|---|
| GRB 080916C | 4.35 | +0.45 ± 0.57 | +0.40 ± 0.41 |
| GRB 090510 | 0.903 | +0.0043 ± 0.0093 | −0.00023 ± 0.00050 |
| GRB 090902B | 1.822 | +0.21 ± 0.26 | +0.027 ± 0.029 |
| GRB 090926A | 2.1071 | −0.21 ± 0.20 | −0.065 ± 0.070 |

**Error model (ours, declared).** The paper gives three kinds of result. We use the most
conservative: Table V, the one-sided 95% lower limits on E_s for each sign of the effect, *after*
allowing for source-intrinsic lags with the authors' "maximally conservative" model and averaged
over their three statistical methods. Each pair of limits becomes an interval for τ_n through
Eq. (3); we read it as the central 90% interval of a Gaussian (midpoint ± half-width/1.645). The
tighter total-dispersion intervals of Table III, which make no allowance for the source, are
typed in the data file and not scored; for GRB 090510 they are 2.5 times narrower (calibrated
likelihood) to 2 times wider (PairView, 99%) than ours.

Because the Gaussian is ours, the verdict is a band: PASS for χ²/dof ≤ 2, TENSION up to 4.

What the numbers mean for a theory:

- linear dispersion at the Planck energy gives τ₁ = 0.035 s/GeV for GRB 090510: 3.3σ in that
  burst, χ²/dof = 2.1 over the eight numbers (TENSION). The paper's own statement is
  E_s,1 > 1.8 E_Pl at 95%;
- quadratic dispersion needs E_s above 3–4 × 10¹⁰ GeV, i.e. a structure finer than about
  2 × 10⁻²⁶ m for a lattice (ω = (2c/a) sin(ka/2), E_s = √12 ħc/a).

## No handle for this null

A Lorentz-invariant vacuum has no scale to vary, so there is no symmetry-breaking input to which
an honest zero would respond. Instead the eval asks three off-grid questions (z = 0.5, 3, 8 with
their κ's): a theory answers them, a table cannot. A theory that answers zero everywhere gets the
neutral flag `insensitive` (it responds to no input), not `asserted-null`. A theory with a length
scale shows it as a declared parameter and as elasticity 1 in κ_n.

## Scores (2026-12-15)

| theory | verdict | closeness | chi2/dof | answered | flags |
|---|---|---|---|---|---|
| status-quo | PASS | 99.8% | 5.58/8 | 4/4 |  |
| ether-lorentz | PASS | 99.8% | 5.58/8 | 4/4 |  |
| newton | PASS | 99.8% | 5.58/8 | 4/4 |  |
| ether-rigid | PASS | 99.8% | 5.58/8 | 4/4 |  |
| ether-lattice | FAIL | 20.1% | 1.65e+23/8 | 4/4 |  |
| asymmetric-tensor | PASS | 99.8% | 5.58/8 | 4/4 |  |

`newton` and `ether-rigid` pass, and should: Maxwell's equations in a structureless ether do not
disperse. The eval does not punish a medium; it punishes a medium with a grain.
[`ether-lattice`](../../../theories/ether-lattice/README.md) is the reference failure (spacing
10⁻²⁰ m, 4 × 10¹¹ σ). Its closeness of 20% is an artefact of getting the four linear coefficients
right (zero) and the four quadratic ones wrong.

## Known weaknesses

- **Simultaneous emission** is an assumption about the source. The numbers used include the
  authors' allowance for it; GRB 090926A still sits 1.1σ below zero, which they attribute to
  spectral evolution.
- **Two fits of the same photons.** τ₁ and τ₂ come from separate fits, each assuming one power of
  E; scoring both double-counts for a theory in which both terms matter.
- **Cosmology is an input.** κ_n assumes flat ΛCDM with Ω_M = 0.272, H₀ = 73.8 km/s/Mpc. A theory
  with another expansion history has to recompute them from the redshift; the README of such a
  theory should say that it did. The eval recomputes κ_n from z and agrees with the paper's Table I
  to 0.2%.
- **Only deterministic, polarization-independent dispersion.** Birefringent or stochastic
  ("fuzzy") effects are tested by other data, far more strongly in the birefringent case.
- **One-sided limits read as a Gaussian.** A likelihood is not published.
