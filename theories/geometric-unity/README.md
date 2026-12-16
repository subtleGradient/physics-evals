# geometric-unity

Eric Weinstein's Geometric Unity (GU). The only material on this machine is a critique: T. Nguyen and T. Polya,
*A Response to Geometric Unity* (23 February 2021), `~/Uploads/08_timothynguyen-org/geometric-unity/`, which
reconstructs the theory from Weinstein's video presentation of April 2020. Page numbers are of that PDF. No text by
Weinstein is on this machine; everything below is the theory as the critique reports it.

## What is claimed (as reported)

- Space-time is a four-manifold X. The fields live on U = Met(X), the space of all metrics at all points of X, a
  14-dimensional bundle over X which Weinstein calls the "observerse" (p. 2).
- On U there is a 128-dimensional spinor bundle with structure group U(128), a group of "inhomogeneous" gauge
  transformations and a "tilted" subgroup of it (pp. 3-4).
- One equation of motion, built from the curvature, an "augmented torsion" and a family of "shiab" operators
  (p. 5), is said to unify Einstein's equations, the Yang-Mills equations and the Dirac equation (p. 8).
- A supersymmetric extension, with spin-1/2 and Rarita-Schwinger spin-3/2 fields (p. 7).

## What the critique found

1. The theory "is not quantum" (p. 1).
2. The shiab operator needs an isomorphism that exists only after complexification, a step the presentation omits;
   with it, the quantum theory is not unitary or has an energy spectrum unbounded in both directions (pp. 5-6).
3. The gauge group U(128) has a chiral anomaly; replacing it by Spin(14) removes the anomaly and makes the shiab
   operator impossible to define, "thereby rendering GU inconsistent" (pp. 6-7).
4. Supersymmetry in 14 dimensions forces a spin-3 field and with it an infinite tower of higher-spin fields, which
   a U(128) structure group cannot accommodate (pp. 7-8).
5. The details of the claimed unification "are hardly provided", and, from Weinstein's own list of open issues,
   "it is unclear how to recover a theory that is applicable to our 4-dimensional universe" (p. 8).

## What the row does

It declines every eval, with one of four reasons and the page (`modules/out_of_scope.py`): gravity and cosmology
(Einstein's equations are claimed, not derived, and the reduction to four dimensions is open); particles and forces
(no gauge group of the observed forces, coupling or mass is derived); quantum experiments (the theory is not
quantum); everything else (the presentation is silent). `derivations/sync_out_of_scope.py` regenerates the list
when evals are added.

The row does not borrow general relativity's or the Standard Model's modules. Rows such as `string-theory` borrow
them because their authors derive those theories as limits; here the derivation is what the critique says is
missing.

## What is honest to claim, and what is not

- **Zero cells answered is the finding.** On the published material, as reported by its critics, GU makes no
  quantitative statement this board can score.
- This is a statement about one critique of one video. The authors of the critique are critics, and the row has
  not seen Weinstein's own paper (a draft was released in April 2021, after the critique; recalled from memory; it
  is not on this machine). If that text derives a four-dimensional field content, the out-of-scope reasons for
  the particle evals should be revisited against it.
- The row does not say the idea is wrong. The critique's closing line asks for "further clarity ... ideally as a
  technical paper" (p. 8).

## What would decide it

Not a measurement yet: a written derivation of the four-dimensional fields, their gauge group and couplings, from
which any number on this board could be computed. Data wished for: Weinstein's own manuscript.
