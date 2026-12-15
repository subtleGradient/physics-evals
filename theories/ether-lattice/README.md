# ether-lattice

A vacuum with a microscopic length. Light is the long-wavelength elastic wave of a medium whose
elements are a distance *a* apart. This is the oldest mechanical explanation of dispersion
(Cauchy's molecular ether) and the generic behaviour of any lattice, crystal or condensate: waves
whose length approaches the structure travel at a different speed.

It is here as the **known-wrong theory** of `lorentz/vacuum-dispersion-grb`, and as the warning for
any continuum model with a healing length, a core radius or a cutoff: the scale has to be stated,
and the gamma-ray bursts bound it.

## Postulates

1. The medium is a regular array with spacing *a* (parameter `spacing_m`, postulated: 1e-20 m) and
   nearest-neighbour elastic coupling; its long waves have speed *c*.
2. A photon of energy *E* is a wave of angular frequency *E/ħ*.

## What follows

ω = (2c/a) sin(ka/2), so the group speed is c·cos(ka/2) ≈ c[1 − (3/2)E²/E_s²] with
E_s = √12·ħc/a. High energies arrive late, by

    τ₂ = (3 / (2 H₀)) κ₂ / E_s²      (seconds per GeV²),

and there is no term linear in *E*. For a = 1e-20 m, E_s = 6.8e4 GeV and τ₂ is about 2e8 s/GeV² at
the distance of GRB 090510, where the data allow 6e-4.

## What it would take to pass

E_s above 3–4 × 10¹⁰ GeV, that is a below about 2 × 10⁻²⁶ m. A medium whose dispersion is linear
in *E* (no inversion symmetry) needs a length below the Planck length.

## Not implemented

The other observables of the Lorentz pack. An elastic ether without contraction fails the
isotropy evals exactly as [`ether-rigid`](../ether-rigid/README.md) does.
