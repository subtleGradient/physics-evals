# elastic-spacetime

Space-time as an elastic continuum, from the five papers in
`~/Uploads/05_arxiv-continuum-analogue-torsion/elastic-spacetime/`. Written by Claude (context th-outsider),
2026-12-15. The row implements **one** of the five, the only one with a number that a measurement here can
contradict.

## Which of the five papers makes a computable claim

| paper | what it does | computable here? |
|---|---|---|
| Tartaglia and Radicella, arXiv:0903.4096, "A tensor theory of space-time as a strained material continuum" | adds to the Hilbert action the elastic energy ½λε² + μ ε_αβ ε^αβ of the strain ε = (g − η)/2 between the metric and a flat reference (Sec. 3); in a flat Robertson–Walker universe obtains the expansion rate of Eq. (32) and fits it to 307 supernovae (Eqs. 33–35) | **yes: this row** |
| Tartaglia and Radicella, arXiv:0708.0675, "Vector field theories in cosmology" | the earlier vector version of the same idea, compared with Einstein-aether theory; "fits reasonably well the cosmic observed data with only one, or at most two, adjustable parameters" | superseded by the tensor version above; not implemented |
| Tenev and Horstemeyer, arXiv:1603.07655, "The Mechanics of Spacetime" | a thin elastic hyperplate ("cosmic fabric") whose bending energy, with Poisson's ratio **ν = 1** (Eq. 2.20, p.14), has the form of the Einstein–Hilbert Lagrangian (Eq. 2.24) for weak, nearly static fields | no new number: it reproduces linearized general relativity by construction |
| Kleinert and Zaanen, arXiv:gr-qc/0307033, "World Nematic Crystal Model of Gravity" | a crystal whose dislocations have condensed: curvature (disclinations) survives, torsion does not | qualitative: "explains why spacetime has no observable torsion" |
| Jacobson, arXiv:gr-qc/9504004, "Thermodynamics of Spacetime" | derives the Einstein equation from δQ = T dS on local Rindler horizons | re-derives general relativity; its stance is that the Einstein equation is an equation of state and should perhaps not be quantized |

## The Cosmic Defect theory, as scored

- **Postulates.** (1) Space-time is a four-dimensional continuum; its strain is measured against a flat
  reference manifold. (2) Its elastic energy is that of an isotropic Hookean solid with Lamé coefficients λ, μ,
  with Minkowski's tensor in place of Kronecker's (Eq. 10, p.8). (3) A defect fixes the Robertson–Walker
  symmetry; space is flat. (4) Matter couples minimally.
- **Derived in the paper.** For the empty model H² = (3B/16)(1 − a²)²/a⁴ with B the bulk modulus (Eq. 25):
  the strain behaves as radiation at small a and as a cosmological constant at large a (p.15). With matter,
  Eq. (32). Fitted to the Union supernovae: a₀ = 1.97 ± 0.04, ψ = 10.1 ± 0.3, reduced χ² 1.017 against 1.019
  for ΛCDM "using the same two-steps optimization process" (pp.16–17); H₀ = 64 ± 35 km/s/Mpc and
  B = (3 ± 2) × 10⁻⁵² m⁻² (p.17).
- **Computed here** (`derivations/shares_today.py`, from the two printed numbers): today the matter term is 0.444
  of the total and the strain 0.556, of which the radiation-like part is 0.067 of the total; deceleration
  parameter q₀ = −0.72.

| observable | answer | status |
|---|---|---|
| supernova distance moduli (shape) | Eq. (33) with the printed a₀, ψ | the authors' fit, to other supernovae than ours |
| BAO distance ratios (shape) | the same H(z) | implied: the paper does not discuss BAO |
| H(z) in km/s/Mpc, absolute distances | **abstains** | the paper's H₀ has a 55% error |
| everything else | out of scope | the paper gives a Newtonian limit (Sec. 6) and no post-Newtonian numbers |

Scores on 2026-12-15 (`./pe run -t elastic-spacetime -e 'cosmology/*' --no-probes`): the supernova shape
evals pass or are in tension (Pantheon+ nodes χ²/dof 2.49, DES-SN5YR nodes 2.73, DES Dovekie nodes 1.87,
Union3 nodes 1.86); the BAO shape evals fail (DESI DR2 χ²/dof 59, DESI DR1 23, eBOSS 17). The theory fits
what it was fitted to and fails the first independent check of its expansion history. Not computed, and
likely worse: a radiation-like strain term that is 6.7% of the total today would be about half of the
total at z = 9 and would dominate the early universe, which the paper presents as a feature ("initial
inflation").

## As published, and as refitted here

ΛCDM's numbers on this board are refitted in this repository to the counted evals (cells flagged in-sample);
this row is scored with its authors' fit of 2009. To compare the two treatments, the pack's fitting rule
(joint fit to every counted cosmology eval the row answers) was applied to this row as well
(`derivations/refit_here.py`, output in `derivations/refit_here.out`). The row's answers are **not** changed.

| a₀, ψ | Pantheon+ nodes (19) | DES Dovekie nodes (19) | DESI DR2 BAO (12) | sum |
|---|---|---|---|---|
| 1.97, 10.1, as published (the row's answer) | χ² 47.3 | 35.6 | 710.6 | 793.4 |
| refitted here: no interior optimum; the fit runs to a₀ → ∞ with ψ/a₀³ ≈ 1.35 (stopped at the edge of the allowed range, a₀ = 7.2, ψ = 500) | 29.4 | 19.2 | 14.2 | 62.8 |

The second line is flat ΛCDM. As a₀ grows, ζ = (1 + z)/a₀ → 0 and Eq. (32) becomes
H² ∝ 3 + ψζ³ − 6ζ² + …: a constant plus matter, with Ω_m = (ψ/a₀³)/(3 + ψ/a₀³) = 0.31, and the curvature-like
and radiation-like strain terms that make the model what it is switch off. Its χ² there equals `lambda-cdm`'s
(31.1 + 21.7 + 10.3 = 63.2 in the last run). So the data scored here, given the freedom, remove the
elastic signature rather than fix its size; the published values fit supernovae of 2008 and fail the BAO
distances by a wide margin.

## What this means for the continuum rows of this repository

- **What may be built on.** (a) Tartaglia and Radicella's construction is the published version of "the
  metric is a strain": strain ε_μν = (g_μν − η_μν)/2 against a reference, a Hooke's-law energy, and the
  Hilbert term kept. A row may cite it for the form of the elastic Lagrangian and for the result that an
  isotropic four-dimensional medium has only two moduli. (b) Tenev and Horstemeyer show that a plate's
  bending energy reproduces the Einstein–Hilbert form in the weak static limit; the needed constitutive
  choice is Poisson's ratio 1. (c) Kleinert and Zaanen give the argument for a medium without torsion.
  (d) Jacobson gives a reason, independent of any medium, why the Einstein equation would be an equation of
  state.
- **What applies against them.** (a) The reference manifold is a second metric. A theory with two metrics
  and a non-derivative potential between them (here the elastic energy, quadratic in g − η) has the
  structure of a massive-gravity or bimetric theory. The paper does not examine which modes propagate, and
  **no ghost or stability analysis is printed in any of the five papers** (stated from reading them; that
  generic potentials of this kind propagate a ghost is from memory, unchecked, and no paper on it is in the
  upload folder). A continuum row that keeps a reference configuration should expect to be asked for it.
  `fluid4d` escapes by postulate (P2: no reference configuration), at the price that Lovelock's theorem
  then leaves it general relativity. (b) The only test printed is a fit to supernovae with as many shape
  parameters as ΛCDM has; on the BAO data of this repository the fitted expansion history fails by a wide
  margin (above). "Elastic vacuum gives acceleration" is therefore a fitted statement, not a predicted one.
  (c) Poisson's ratio 1 lies outside the range allowed for a stable isotropic three-dimensional solid
  (−1 < ν < ½; textbook elasticity, from memory, unchecked); Tenev and Horstemeyer's fabric is a
  constitutive model chosen to give the Einstein–Hilbert form, not a material. (d) An elastic solid has
  longitudinal waves as well as shear waves; gravitational waves are observed to be transverse and tensor
  (`lorentz/gw-polarization`). Tenev and Horstemeyer treat shear waves only (Sec. 3.3, p.17); Kleinert and
  Zaanen note that "the crystal has an extra longitudinal sound wave with a different velocity than the
  shear waves" (p.1). A continuum row must say where the longitudinal mode went.
- **For `asymmetric-tensor` and its fork**, whose background is read as "an elastic w = −1/3 vacuum": in
  this paper the strain fluid's equation of state is w = −(3a² + 1)/(3(a² − 1)) (p.14), which runs from
  +1/3 through a pole at a = 1 to −1; it is never a constant −1/3. An elastic medium with Hookean energy
  does not give a coasting universe.

## Who is favoured by this row existing

ΛCDM, on the BAO evals, because the row shows a rival with the same number of shape parameters failing
there. The row is owed the statement that its authors fitted supernovae only and claimed no more, and that
the BAO cells are marked implied for that reason.
