# causal-dynamical-triangulations

The three papers of `~/Uploads/04b_arxiv-quantum-gravity-programs/cdt/`.

## What the programme computes

A sum over four-dimensional triangulated geometries with a global time foliation, by Monte Carlo,
with Newton's constant and a positive cosmological constant as inputs and no matter.

| result | where | measured? |
|---|---|---|
| a macroscopic four-dimensional universe emerges; spatial Hausdorff dimension 3.10 +- 0.15 | hep-th/0404156 abstract, p.7 | the dimension of space is 3: agrees, and is not an eval |
| its large-scale shape is a de Sitter space (a four-sphere after rotation to Euclidean time) | 1203.3591 pp.86-92 | no eval: Lambda is put in |
| spectral dimension D_S(sigma) = 4.02 - 119/(54 + sigma): 4.02 +- 0.1 at large scales, 1.80 +- 0.25 at short ones | hep-th/0505113 Eqs. 11, 14, 15, pp.7-8 | no measurement exists |

## Cells

No cell of its own, and nothing borrowed.  The programme assumes general relativity as its classical
limit but computes neither the field of a body nor waves or binaries from the triangulations, so the
gravity and dynamics packs are out of scope; general relativity's answers are the row
`general-relativity`'s.  (Until turn 5 they were borrowed here from status-quo as `postulated`.)

Out of scope, on the programme's own statement: the lorentz pack and
`dynamics/preferred-frame-gravity`.  The review (1203.3591 p.13) says that to be viable the approach
"will need to show that the spacetime asymmetry is not in contradiction with observed physics like,
for example, the Lorentz invariance of an (approximately) Minkowskian solution at sufficiently
large distance scales".  It also notes the kinship with Horava-Lifshitz gravity, where local
Lorentz invariance is broken (p.83).  Until the programme states an answer, the honest cell is empty.

## Lorentz invariance, gravitational waves, entanglement

Open; not computed; not addressed (pure gravity).

Generated files: `python3 theories/causal-dynamical-triangulations/derivations/sync.py`.
