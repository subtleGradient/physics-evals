# string-theory

String theory, scored on what it predicts for the evals of this repository and on nothing else.

## What is claimed

1. **Gravity at low energy is general relativity.** The closed string has a massless spin-2 state, and
   consistency of the string's propagation in a background gives Einstein's equations at lowest order in
   the string length. Corrections are suppressed by powers of (curvature x string length squared) and of
   (energy / string scale). For every eval of the gravity, dynamics and Lorentz packs these corrections
   are tens of orders of magnitude below the data if the string scale is near the Planck scale.
2. **Lorentz invariance is exact** in the vacuum, the graviton is massless, gravitational waves have the
   two tensor polarizations and travel at the speed of light. These are sharp, and they are the same
   statements general relativity makes.
3. **Nothing else on this board.** The gauge group, the particle spectrum, the couplings and masses of
   the Standard Model and the value of the cosmological constant depend on the choice of vacuum
   (compactification and fluxes). The theory as understood today does not select one.

## What is answered here

Nothing.  Statement 1 is a textbook result that this row would only take on trust: no string action is
solved here.  Answering the gravity, dynamics and Lorentz packs would repeat general relativity's
modules, and answering the cosmology pack would repeat flat Lambda-CDM with fitted inputs; neither is a
prediction of string theory.  Until turn 5 the row did exactly that, borrowing status-quo's modules (every
cell drawn as identical to the status quo's).  Under the turn-5 rule (no bolt-ons; docs/DECOMPOSITION.md)
those cells are out of scope with that reason; general relativity's and Lambda-CDM's answers are the rows
`general-relativity` and `lambda-cdm`.

| pack | answer | why |
|---|---|---|
| gravity, dynamics, lorentz | out of scope | would be general relativity's answers, taken on trust; nothing computed from a string action |
| cosmology, galaxies | out of scope | the cosmological constant and the matter content depend on the vacuum |
| particle (Higgs and W mass, running of the strong coupling) | declined | gauge group, couplings and masses depend on the vacuum |
| atoms, nuclei, other particle evals, matter | out of scope | the Standard Model's answers would be borrowed whole and say nothing about strings |

**No eval on this board distinguishes string theory from general relativity with a cosmological
constant**, and the row no longer pretends to answer the ones it cannot tell apart.

## One assumption that deserves its own sentence

The answer general relativity gives to `lorentz/free-fall-universality` and `dynamics/g-dot` (no violation, no drift)
assumes that all moduli, the dilaton included, have masses large enough that they mediate no
long-range force. A massless dilaton couples to matter with gravitational strength and in a
composition-dependent way; it would violate the universality of free fall far above the MICROSCOPE
bound unless it decouples (Damour and Polyakov 1994). Moduli stabilization is a property of the chosen
vacuum, not a prediction. Read this way, the free-fall and G-dot evals are constraints that string
vacua must satisfy, and the answer "zero" is general relativity's, not string theory's.

## What fails, and what is not tested

Nothing is answered, so nothing fails. What is not tested is everything that
is specific to strings. Data that would let the theory shine or fail on its own ground
(see also [docs/WISHLIST_alternatives.md](../../docs/WISHLIST_alternatives.md)):

- **Superpartner searches.** Low-energy supersymmetry is not required by string theory, but most
  phenomenological string vacua have it. An eval on the LHC exclusion limits (gluino, squark,
  neutralino masses against the naturalness expectation) would score `susy-mssm`-like rows; for string
  theory itself it is a test only of the subset of vacua with weak-scale supersymmetry.
- **Extra dimensions.** Short-range tests of the inverse-square law (Eot-Wash, down to tens of
  micrometres), and collider limits on Kaluza-Klein gravitons and on the fundamental scale in
  large-extra-dimension scenarios. Again a test of a family of vacua.
- **Swampland conjectures against dark energy.** The de Sitter conjecture (Obied, Ooguri, Spodyneiko
  and Vafa 2018) says a positive cosmological constant is not allowed and dark energy must roll,
  |V'|/V >= c of order one in Planck units, which bounds how close the equation of state w(z) can stay
  to -1. The DESI DR2 BAO and supernova evals already on this board could test a declared bound on w(z);
  this needs the conjecture's constant c fixed in advance, which its authors have not done, so it is
  not implemented. It is the nearest thing to a test of string theory with data in this repository.
- **The tensor-to-scalar ratio.** Large-field inflation is difficult in string theory (the distance
  conjecture); a detection of primordial B-modes at r above about 0.01 would be in tension with many
  constructions. Data: BICEP/Keck likelihoods.
- **Black-hole entropy.** The microscopic count of states of extremal black holes (Strominger and Vafa
  1996) reproduces the Bekenstein-Hawking area law. It is the theory's best internal result and there
  is no measurement to score it against.
- **Regge behaviour of hadrons.** String theory began as a model of hadrons; `regge-simple-pole` on this
  board is that older idea, not this theory.

## References

Cited from memory; none of these is on this machine, and page and equation numbers should be checked
before they are relied on.

- J. Polchinski, *String Theory*, Cambridge University Press (1998).
- C. G. Callan, D. Friedan, E. J. Martinec and M. J. Perry, Nucl. Phys. B 262, 593 (1985).
- T. Damour and A. M. Polyakov, Nucl. Phys. B 423, 532 (1994).
- G. Obied, H. Ooguri, L. Spodyneiko and C. Vafa, arXiv:1806.08362.
- A. Strominger and C. Vafa, Phys. Lett. B 379, 99 (1996).
