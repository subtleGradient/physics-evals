# classical-wave-light (historical)

**Claimed.** Light is a continuous electromagnetic wave; electrons are classical point charges. No quanta.

**Derived here.** Two observables, both in `modules/light.py`:

- `scattering.scattered_wavelength`: a driven electron radiates at the driving frequency, so scattered
  radiation keeps its wavelength at every angle (J. J. Thomson).
- `photoelectric.stopping_potential_difference`: zero. This one is **our reading** of the classical theory
  (`stated: false`): no author printed "zero volts"; the theory has no term that makes the stopping potential
  rise with frequency, and the row answers accordingly. A reader who thinks the honest classical answer is
  "no prediction" should read the cell as out of scope.

**Borrowed.** Nothing. No constants.

**Fails.** `electromagnetism/compton-shift-1923` and `electromagnetism/photoelectric-millikan-1916`. Both
evals were added knowing that.

**Out of scope.** Everything else. In particular the theory is silent on light in moving water (that is
`hertz-electrodynamics` and `fresnel-ether-drag`) and on what carries magnetism.
