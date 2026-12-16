# moffat-nonsymmetric-gravity

Moffat's nonsymmetric gravitational theory (NGT) in the massive version of 1994, taken from the one source
paper on this machine, arXiv:gr-qc/9411006v3 (`~/Uploads/05_arxiv-continuum-analogue-torsion/nonsymmetric-gravity/src__gr-qc_9411006.pdf`).
Written by Claude (context th-outsider), 2026-12-15. Nobody in this repository is an author or an advocate of the theory.

## What the theory says

- **Postulate.** The metric is not symmetric: g_μν = g_(μν) + g_[μν], with a nonsymmetric connection. The
  Lagrangian is Eq. (2.3), p.2: the contracted curvature of the unconstrained connection W, a cosmological
  term, a second "cosmological constant" μ² that multiplies g^μν g_[νμ], and a term −(1/6) g^μν W_μ W_ν whose
  coefficient σ = −1/3 "is chosen ... so that the theory yields consistent ghost and tachyon free
  perturbative solutions" (p.3).
- **Linear approximation (Sec. 3).** About flat space the symmetric and antisymmetric equations decouple.
  "The symmetric equations are the usual Einstein field equations in the linear approximation." The
  antisymmetric part obeys (□ + μ²)ψ_μν = J_μν, Eq. (3.6): a massive Proca-type field of spin 1⁺, sourced by
  the antisymmetric part of the matter tensor.
- **Static field (Sec. 5).** For 1/μ much larger than 2m the static spherically symmetric solution is
  Wyman's, Eqs. (5.6)–(5.9), with a free dimensionless constant of integration s. "For 2m/r < 1 and
  0 < s m²/r² < 1 ... α and γ take the Schwarzschild form" (Eq. 5.10). Near the origin the solution is regular:
  "everywhere non-singular and there is no event horizon at r = 2m. A black hole is replaced in the theory by
  a superdense object which can be stable for an arbitrarily large mass."

## What is computed here

| observable | answer | whose |
|---|---|---|
| perihelion advance, light deflection, Shapiro delay, gravitational redshift, geodetic precession | geodesics of the Schwarzschild form, Eq. (5.10) | the paper states the metric; that bodies, light and clocks follow its symmetric part is assumed here, on the paper's sentence "It satisfies the standard gravitational experimental tests" (Sec. 6). The numbers are general relativity's. |
| speed and polarization of gravitational waves | light speed, tensor | Sec. 3: the symmetric linear equations are Einstein's |
| shadow of a compact object | **abstains** | no horizon; the field near r = 2m depends on s, which the paper leaves free |
| frame dragging | **abstains** | the paper has the static field only |
| everything else | out of scope | a classical theory of the gravitational field; it says nothing about atoms, nuclei, particles, the expansion history or galaxies in this paper |

The answered cells are general relativity's calculations, **borrowed** from `status-quo` (as `general-relativity`
borrows them) and marked `same_physics_as: general-relativity`: where a source says "here the theory is general
relativity", the cells are borrowed and declared, never retyped (reviewer's ruling, 2026-12-15;
`einstein-cartan` does the same).

**Nothing in this repository tests what is new in the theory.** Every answered cell is general relativity's
number by the paper's own statement. What would test it: a shadow or a ringdown of a horizonless object
(needs s and the paths of light in the full Wyman field), or a fifth force of range 1/μ coupled to the
antisymmetric part of the matter tensor (needs μ and the coupling; the paper gives neither).

## The published critiques (both in the upload folder)

1. **Damour, Deser and McCarthy, gr-qc/9207003.** "All such 'geometrical' theories homogeneous in second
   derivatives violate standard physical requirements: ghost-freedom, absence of algebraic inconsistencies
   or continuity of degree-of-freedom content. This no-go result applies in particular to the old unified
   theory of Einstein and its recent avatars" (abstract). The argument (Sec. 3, pp.10–14): expanded in powers
   of the antisymmetric part B about a symmetric background, a consistent theory must start with the
   gauge-invariant kinetic term H² (H = dB); a geometric action with two derivatives also contains
   undifferentiated B coupled to the curvature, which breaks that gauge invariance, and the result is a
   ghost as soon as the background is curved (Sec. 4, pp.16–17, for the NGT of 1979–1991). Their cure:
   add a non-derivative term that gives B a mass; the field then is "a fifth-force-like massive vector",
   short-ranged. The 1994 paper scored here is Moffat's adoption of that cure (its ref. 2 is this critique).
2. **Clayton, gr-qc/9505005.** In the massive theory "spherically symmetric systems are not guaranteed to
   be static, and hence Birkhoff's theorem is not valid in NGT. This implies that in general one must
   consider time dependent exteriors" (abstract). So the static Wyman exterior, and with it Eq. (5.10) used
   by this row, is rigorous only when the interior is static too.

The row is scored on Eq. (5.10) all the same: it is what the source paper states, and the critique does not
say that the weak field of the Sun differs measurably from it.

## What this means for the continuum rows of this repository

For `asymmetric-tensor` and `asymmetric-tensor-fork` (a medium whose state is a non-symmetric tensor) and,
less directly, for `fluid4d`:

- **What may be built on.** (a) The decomposition itself: the symmetric part can carry gravity and obey
  Einstein's linearized equations while the antisymmetric part is a separate field; Moffat's Sec. 3 is a
  worked example. (b) The only two ghost-free flat-space Lagrangians for an antisymmetric potential are
  the massless gauge-invariant one and the massive Proca-type one (van Nieuwenhuizen 1973, quoted by Moffat,
  p.6). A continuum model may pick either and stay consistent at the linear level. (c) A regular,
  horizonless static solution exists in the massive theory; a continuum row that wants "no singularity" has
  a published example to compare with, constant s and all.
- **What may not.** (a) The antisymmetric part of a *geometric* two-derivative action cannot be the Maxwell
  field: Damour, Deser and McCarthy's no-go applies to "the old unified theory of Einstein and its recent
  avatars", and a non-symmetric-metric continuum model whose antisymmetric part gets its dynamics from a
  curvature of the whole tensor is such an avatar. The Maxwell reading survives only if the antisymmetric
  part is given Maxwell's own gauge-invariant action separately (which is Einstein–Maxwell theory, nothing
  new) or is massive (which is then short-ranged and is not light). (b) If the antisymmetric part is made
  massive, the exterior of a spherical body is no longer guaranteed static (Clayton): "the metric outside
  a static mass" is then an assumption about the interior as well. (c) A massive antisymmetric field
  sourced by matter is a fifth force with, in general, composition dependence, local Lorentz violation
  through couplings to F_μν, and spin couplings (Damour, Deser and McCarthy, Sec. 5, pp.21 and 26); the
  evals `lorentz/free-fall-universality`, `lorentz/electron-isotropy` and
  `dynamics/solar-system-extra-acceleration` are where such a field would show.
- **For `fluid4d`** (a symmetric internal metric only): none of the above constrains it; the constraint on
  it is Lovelock's theorem, not this one.

## Who is favoured by this row existing

General relativity, slightly: the row shows that the best-known published non-symmetric theory, once made
consistent, predicts nothing different where we can measure. The row is owed the sentence that this is by
design of its author, who required agreement with the classical tests.
