# causal-dynamical-triangulations

**Nothing in this repository tests this programme.** The row is out of scope on every eval and is on the board
for its stances.

## What is claimed

The path integral of gravity is defined as a sum over space-times built from four-simplices, each with a global
proper-time foliation (that is the "causal" in the name), and evaluated by Monte Carlo simulation with a positive
cosmological constant as an input. Two results are printed in the source papers of
`~/Uploads/04b_arxiv-quantum-gravity-programs/cdt/`:

- a macroscopic four-dimensional universe emerges from the sum (hep-th/0404156), where earlier Euclidean sums
  gave crumpled or branched geometries;
- the spectral dimension, measured by letting a random walker diffuse on the simulated geometry, is
  4.02 ± 0.1 at large scales and 1.80 ± 0.25 at short distances (hep-th/0505113, Eqs. 14 and 15, p.8; the fit is
  D_S(σ) = 4.02 − 119/(54 + σ), Eq. 11, for a universe of 181,000 four-simplices).

## Why nothing is scored

The spectral dimension at the Planck scale is a sharp number with an error bar, and no experiment measures it.
The large-scale value, four, agrees with the world, and no eval here has "the number of dimensions" as a
measurement with a published error. The numbers are recorded as a stance, with the page, and in
`data/qg-programmes/claims.yaml`.

## Which treatment the row got

None of the three (general relativity's cells borrowed, quantum mechanics' cells borrowed, own calculation): the
row is out of scope everywhere. The simulations contain no matter, so no Bell or Lorentz test can be posed; and
the sources claim the emergence of a four-dimensional geometry, not the recovery of general relativity's
solar-system or binary-pulsar tests. Borrowing those cells would claim more than the papers do.

## References

See `theory.yaml`. Pages are pages of the PDF files.
