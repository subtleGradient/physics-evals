# mond

Milgrom's modified Newtonian dynamics, reduced to what the galaxy evals can test.

**Postulate.** The acceleration g of a test body is a universal function of the
Newtonian acceleration g_N produced by the visible matter at the same place:

    g = ν(g_N / a0) g_N ,        ν(y) = 1 / (1 − exp(−√y))

with one constant a0. For g_N ≫ a0 this is Newton; for g_N ≪ a0 it is
g = √(a0 g_N). The function is the one McGaugh, Lelli & Schombert (2016) fitted
to SPARC (printed as Eq. 11 of Brouwer et al. 2021). It contains no number.

**What is derived from it here.**

| observable | how |
|---|---|
| `galaxy.rotation_curve` | g_N = V_bar²/r from the eval's Newtonian mass model, then V² = ν g_N r |
| `galaxy.radial_acceleration` | the postulate itself |
| `galaxy.tully_fisher` | far from an isolated mass g = √(a0 G M)/r, so V⁴ = a0 G M |
| `lensing.galaxy_acceleration` | the apparent mass M ν(G M / r² a0) of a point mass, projected along the line of sight as a general-relativistic thin lens (status: postulated, see below) |

**Numbers.**

- `a0_m_s2 = 1.1e-10`, fitted on the dev split of `galaxies/sparc-rotation-curves`
  (104 galaxies) with the eval's own χ²: best fit 1.107 × 10⁻¹⁰, Δχ² = 1 interval
  [1.09, 1.13] × 10⁻¹⁰ (`derivations/fit_a0.py`, output in `fit_a0.out`). Two
  digits are kept because they lie inside that interval. This is lower than the
  1.2 × 10⁻¹⁰ usually quoted; the difference comes from the eval's error model
  (per-galaxy modes for distance, inclination and mass-to-light) and is inside
  the ±0.24 systematic uncertainty quoted in the literature.
- `upsilon_scatter_dex = 0.1` (measured, from the SPARC paper): width of the prior
  used when an eval offers calibration data. On `galaxies/sparc-outer-from-inner`
  one number per galaxy is fitted to the inner half of the curve, a common scale
  of the stellar mass-to-light ratios. The harness measures 0.7 degrees of freedom
  per galaxy for it.

**What this theory is not.**

- It is not relativistic. The lensing prediction assumes that light follows the
  potential of g exactly as in general relativity, which relativistic completions
  (TeVeS, AeST) arrange but which does not follow from the postulate. That
  observable is therefore marked *postulated*.
- The law is applied algebraically to the Newtonian field of the eval's mass
  model. A modified Poisson equation gives slightly different answers in
  flattened systems, and the external field of neighbours is ignored.
- It says nothing about clusters, cosmology or the solar system, and abstains
  from every eval outside this pack.

**Known failures and tensions** (see `evals/galaxies/README.md` for the table):
pooled χ²/dof of 4.4 on the rotation curves (the ceiling for any smooth model is
about 3, see that eval's README); the asymptotic formula V⁴ = a0 G M alone is 8% low
on the Tully-Fisher relation (χ²/dof 1.94); evaluated at the outermost measured radius,
as the theory now answers, the law passes there at 1.13.

**On lensing.** The lensing cells rest on an assumption that is not part of Milgrom's law: that
light follows the same potential as in general relativity. It is declared in the manifest
(`lensing.galaxy_acceleration`, status `postulated`). The row `quantized-inertia` was denied the
same evals for want of any such statement by its author; the difference is that relativistic
completions of MOND are built to lens this way, and it is a difference of documentation, not of
evidence.

