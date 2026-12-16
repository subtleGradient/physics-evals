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
