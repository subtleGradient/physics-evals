# loop-quantum-gravity

Loop quantum gravity, scored on what it predicts for the evals of this repository.

## What is claimed

Loop quantum gravity quantizes general relativity itself, in connection variables, without new fields
or dimensions. Its results are about the Planck scale: areas and volumes have discrete spectra
(Rovelli and Smolin 1995), the entropy of a black hole is proportional to its horizon area once one
number (the Barbero-Immirzi parameter) is fixed, and in symmetry-reduced models the big-bang
singularity is replaced by a bounce. Its classical limit is intended to be general relativity.

## What is computed here

Nothing. No eval is answered from spin networks, and the one statement that would connect the programme
to the board, its classical limit, is an assumption: recovering general relativity from the quantum
theory is an open problem of the programme. Until turn 5 this row answered the gravity, dynamics and
Lorentz packs with general relativity's modules and the cosmology pack with flat Lambda-CDM and fitted
inputs, all borrowed from `status-quo` and identical to its cells. Under the turn-5 rule (no bolt-ons;
docs/DECOMPOSITION.md) they are out of scope, with that reason; those answers are the rows
`general-relativity` and `lambda-cdm`.

On `lorentz/vacuum-dispersion-grb` the programme's present-day position is no lag: a discrete area
spectrum does not by itself break Lorentz invariance (Rovelli and Speziale 2003), and no Lorentz
violation is derived from the full theory. The row does not compute that zero, so the cell is out of
scope. The earlier claim of a first-order energy dependence of the speed of light is on the board as
its own row, [lqg-linear-dispersion](../lqg-linear-dispersion/), kind `historical`.

Loop quantum cosmology predicts a bounce and, with an inflaton added, a suppression of power at the
largest angular scales of the CMB; no eval here asks for that.

## Out of scope, and why

- Galaxies: the matter content is an input; no dark sector is computed.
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
