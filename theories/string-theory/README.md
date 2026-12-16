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

**Cosmology is answered with fitted inputs, on the same terms as the status quo.** General relativity
does not predict the cosmological constant, the matter density or the Hubble constant either: the
status quo fits them and collects the cosmology pack. It would be lopsided to let one theory fit those
numbers and make another predict them. So this row answers the cosmology pack with its classical limit
and the same fitted inputs as Lambda-CDM (copied from `status-quo` with their status words, and charged
to this row). **Nothing in those cells is a prediction of string theory.** They are drawn as identical
to the status quo's.

## What is computed here

Nothing is computed from a string action. Statement 1 is taken as a postulate of this implementation
(it is a textbook result, not re-derived here), and the answers are produced by general relativity's
modules:

| pack | answer | how |
|---|---|---|
| gravity (perihelion, deflection, Shapiro delay, redshift, gyroscopes, shadows) | general relativity's | borrowed from `status-quo` (`modules/gravity.py`) |
| dynamics (wave speed, binary pulsars, Nordtvedt effect, G-dot, preferred frames) | general relativity's | borrowed from `status-quo` (`modules/dynamics.py`) |
| lorentz (isotropy, time dilation, vacuum dispersion, free fall, polarizations) | general relativity's | borrowed from `status-quo` (`modules/lorentz.py`) |
| cosmology (supernovae, BAO, acoustic scale, distance ladder, chronometers, primordial tilt) | flat Lambda-CDM's, with its fitted Omega_m, H0, n_s | borrowed from `status-quo` (`modules/cosmology.py`); inputs, not predictions |
| particle (Higgs and W mass, running of the strong coupling) | declined | gauge group, couplings and masses depend on the vacuum |
| galaxies | not implemented | needs a recipe for dark-matter halos (abundance matching, concentration relations), which is phenomenology of the status quo and no part of this theory's limit |
| atoms, nuclei, other particle evals, matter | not implemented | the Standard Model's answers would be borrowed whole and say nothing about strings |

Every answered cell is flagged `borrows status-quo` and is drawn on the board as an answer identical to
the status quo's: it shows that string theory is consistent with these measurements in the way general
relativity is, and it cannot favour either. **No eval on this board distinguishes string theory from
general relativity with a cosmological constant.** The row is here so that this is visible rather than assumed.

## One assumption that deserves its own sentence

The borrowed answer to `lorentz/free-fall-universality` and `dynamics/g-dot` (no violation, no drift)
assumes that all moduli, the dilaton included, have masses large enough that they mediate no
long-range force. A massless dilaton couples to matter with gravitational strength and in a
composition-dependent way; it would violate the universality of free fall far above the MICROSCOPE
bound unless it decouples (Damour and Polyakov 1994). Moduli stabilization is a property of the chosen
vacuum, not a prediction. Read this way, the free-fall and G-dot evals are constraints that string
vacua must satisfy, and the answer "zero" is the status quo's, borrowed.

## What fails, and what is not tested

Nothing fails here that the status quo does not also fail (`cosmology/shoes-distance-ladder` is in
tension for both: the Hubble tension). What is not tested is everything that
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

## Stances, what the theory invokes, and its sharp statements (version 0.3)

`theory.yaml` now carries `invokes` and `stances`, each with a page of a paper in
`~/Uploads/04b_arxiv-quantum-gravity-programs/string-m-theory/`.

Sharp statements of the theory and whether anything here can score them:

| statement | source | scored? |
|---|---|---|
| space-time has ten dimensions (eleven at strong coupling) | hep-th/9503124, abstract | no eval; a stance. Short-range tests of the inverse-square law constrain only large extra dimensions |
| every particle has a superpartner | hep-th/9503124 (superstrings throughout) | no: the mass scale is not predicted. In `invokes` |
| a positive cosmological constant is not allowed: the slope of the potential is at least c times the potential, c of order one | arXiv:1806.08362, Eq. (1.1) | not as printed: c is not fixed. The paper notes that data require c below about 0.6 (p.3), while the values from its string constructions are all above the square root of 2 (p.9) and do not accelerate at all |

The critics in the same folder say the third column is the whole story: "String theory not only makes no
predictions about physical phenomena at experimentally accessible energies, it makes no predictions whatsoever"
(Woit, physics/0102051, p.2). On this board that is what the row shows: every answered cell is borrowed.

**Quantum pack.** The foundations evals (Bell, GHZ, Leggett, delayed choice) are now answered by quantum
mechanics' module, borrowed from `status-quo` and flagged, on the same rule that gave the row general
relativity's cells: string theory is a quantum theory and does not modify quantum mechanics. Nothing there is a
prediction of string theory.

**The swampland conjecture now has a row of its own.** [string-swampland](../string-swampland/README.md) takes the one slope the paper derives (the square root of 3/2, its Eq. 2.14) and puts the resulting rolling-field cosmology against the distance data: jointly 18.8 in chi-squared worse than flat Lambda-CDM. Its README also gives this board's own range for the conjecture's constant, 0.41 < c < 0.98 at 95%, with a cosmological constant (c = 0) disfavoured at about 2.7 standard deviations. The statement earlier in this README that the conjecture 'is not implemented' is superseded by that row.

## Changelog

- 0.3 (2026-12-15): `invokes` and `stances` with page citations from the upload folder; the swampland citation
  is no longer from memory; the foundations evals of the quantum pack borrowed from `status-quo`
  (`modules/quantum_foundations.py`) and flagged.
