# loop-quantum-gravity

Loop quantum gravity, scored on what it predicts for the evals of this repository.

## What is claimed

Loop quantum gravity quantizes general relativity itself, in connection variables, without new fields
or dimensions. Its results are about the Planck scale: areas and volumes have discrete spectra
(Rovelli and Smolin 1995), the entropy of a black hole is proportional to its horizon area once one
number (the Barbero-Immirzi parameter) is fixed, and in symmetry-reduced models the big-bang
singularity is replaced by a bounce. Its classical limit is intended to be general relativity.

## What is computed here

Nothing is computed from spin networks. The one statement used is the assumed classical limit, and it
is an assumption: recovering general relativity from the quantum theory is an open problem of the
programme. With that postulate, the gravity, dynamics and Lorentz packs are answered by general
relativity's modules, borrowed from `status-quo` (`modules/gravity.py`, `modules/dynamics.py`,
`modules/lorentz.py`) and flagged as borrowed on every cell. Those cells are identical to the status
quo's and can favour neither theory.

On `lorentz/vacuum-dispersion-grb` this row gives zero lag (borrowed). That is the programme's
present-day position: a discrete area spectrum does not by itself break Lorentz invariance (Rovelli and
Speziale 2003), and no Lorentz violation is derived from the full theory. The earlier claim of a
first-order energy dependence of the speed of light is on the board as its own row,
[lqg-linear-dispersion](../lqg-linear-dispersion/), kind `historical`.

**Cosmology is answered with fitted inputs, on the same terms as the status quo.** General relativity
does not predict the cosmological constant, the matter density or the Hubble constant: the status quo
fits them and collects the cosmology pack. This row answers the cosmology pack with its classical
limit and the same fitted inputs as Lambda-CDM (copied from `status-quo` with their status words, and
charged to this row), borrowed from `status-quo` (`modules/cosmology.py`). **Nothing in those cells is a
prediction of loop quantum gravity.** They are drawn as identical to the status quo's. Loop quantum cosmology predicts a
bounce and, with an inflaton added, a suppression of power at the largest angular scales of the CMB;
no eval here asks for that, and the spectral index that `cosmology/planck2018-primordial` asks for
depends on the inflaton potential and not on the quantum geometry (the borrowed cell is a restated
fit, as the status quo's is).

## Out of scope, and why

- Galaxies: not implemented. They need a recipe for dark-matter halos, which is phenomenology of the
  status quo and no part of this theory's limit.
- Atoms, nuclei, particles, matter: not implemented. The matter content and its couplings are inputs of
  the theory; it adds nothing to the Standard Model at these scales.

## What would test it

See [docs/WISHLIST_alternatives.md](../../docs/WISHLIST_alternatives.md). In short: the low-multipole
CMB power spectrum (loop quantum cosmology's pre-inflationary bounce), gamma-ray-burst and
polarization (birefringence) limits on Planck-suppressed dispersion for any variant that claims it, and
black-hole spectroscopy (echoes or area-quantization lines in ringdowns, claimed by some authors and
not by the core programme). Black-hole entropy has no data.

## References

Cited from memory; none is on this machine.

- C. Rovelli, *Quantum Gravity*, Cambridge University Press (2004).
- T. Thiemann, *Modern Canonical Quantum General Relativity*, Cambridge University Press (2007).
- C. Rovelli and L. Smolin, Nucl. Phys. B 442, 593 (1995).
- C. Rovelli and S. Speziale, Phys. Rev. D 67, 064019 (2003).

## Stances, what the theory invokes, and its sharp statements (version 0.3)

`theory.yaml` now carries `invokes` and `stances`, each with a page of a paper in
`~/Uploads/04a_arxiv-quantum-gravity-programs/lqg-lqc/`.

| statement | source | scored? |
|---|---|---|
| the theory is Lorentz invariant: no energy-dependent speed of light | arXiv:1012.4707 p.2 | yes, `lorentz/vacuum-dispersion-grb` (zero lag; borrowed, the status quo's answer). The early opposite claim is the row `lqg-linear-dispersion` |
| area and volume are quantized, with a smallest non-zero area | arXiv:1012.4707 p.4 | no eval can reach the Planck scale; in `invokes` |
| the big bang is replaced by a bounce at 0.41 Planck densities | arXiv:1108.0893 p.32 and Eq. (3.26) | unscorable here: a sharp number of loop quantum cosmology, a symmetry-reduced model, with no observable consequence computed in the folder's papers that an eval on this board measures. No separate row `loop-quantum-cosmology` was made for that reason |
| the classical limit is general relativity | arXiv:1012.4707 p.2 and p.18: a conjecture | this is what every borrowed cell of the row rests on |

The critique in the same folder (Nicolai, Peeters and Zamaklar, hep-th/0501114) says that the last line is open:
how "to properly derive the classical Einstein equations and their quantum corrections" is not known (p.4), and
the Hamiltonian constraint has "a large number of ambiguities" (p.1). The borrowed gravity cells should be read
with that sentence next to them.

**Quantum pack.** The foundations evals (Bell, GHZ, Leggett, delayed choice) are now answered by quantum
mechanics' module, borrowed from `status-quo` and flagged, on the same rule that gave the row general
relativity's cells. Nothing there is a prediction of loop quantum gravity.

## Changelog

- 0.3 (2026-12-15): `invokes` and `stances` with page citations from the upload folder; the foundations evals of
  the quantum pack borrowed from `status-quo` (`modules/quantum_foundations.py`) and flagged; the bounce density
  of loop quantum cosmology named as a sharp statement that nothing here can score.
