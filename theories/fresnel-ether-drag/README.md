# fresnel-ether-drag (historical)

**Claimed.** The ether is at rest; a moving transparent body carries light with the fraction 1 − 1/n² of its
own speed, because it carries only the excess of ether it contains (Fresnel 1818).

**Derived here.** `light.moving_medium_fringe_shift` with that coefficient (`modules/moving_media.py`).

**Borrowed.** Nothing. Constant: c. The function that turns a coefficient into a fringe shift is the same
geometry as in `theories/hertz-electrodynamics` and in the status quo's module; it is written out in each.

**Passes.** `electromagnetism/fizeau-drag-1886`. This is a wrong theory with a right number: relativity gives
the same coefficient (plus a dispersion term of 3 %, smaller than the error of 1886) from the addition of
velocities, with no ether. The eval was added knowing that it cannot tell the two apart.

Also `electromagnetism/stellar-aberration-1729` (pk-history's eval): a stationary ether gives arctan(v/c), the
observed aberration. That pass was known too.

**Would fail.** The stationary ether predicts a second-order ether wind; `theories/ether-rigid` carries that
prediction on `lorentz/light-speed-isotropy` and fails. This row does not answer that eval.
