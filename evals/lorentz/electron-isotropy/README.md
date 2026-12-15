# lorentz/electron-isotropy

**Question.** A laboratory moves at speed *v* through the frame in which the theory's medium (if it
has one) is at rest. An electron bound in an atom has momentum of a given magnitude. By what
fraction does its kinetic energy differ when the momentum points along the motion rather than
across it?

    kinetic_anisotropy = [E_kin(p ∥ v) − E_kin(p ⊥ v)] / E_kin        (at fixed |p|)

in laboratory coordinates in which the Coulomb force between charges at rest is isotropic. This is
the Michelson–Morley question put to matter: the "arms" are the lobes of a d or f electron
orbital, and the signal would be a shift between magnetic sublevels that follows the Earth's
rotation.

**Why, next to the cavity eval.** It is the same symmetry tested with a different object. A
cavity compares light with a rod; an atom compares the electron's inertia with the Coulomb field
that binds it. A theory can pass one by an assumption about rods and still fail the other. The
two are related by a factor of two for the simplest violations:
`kinetic_anisotropy` = 2 × `dc_over_c` when matter as a whole has limiting speed r·c.

| theory | answer |
|---|---|
| special relativity, Lorentz ether | 0; for the handle *r*: 1/q² − 1 ≈ β²(1 − 1/r²) |
| Maxwell's equations in an ether frame + Newtonian electrons | β²/(1 − β²): the kinetic energy is isotropic, the force between co-moving charges (Heaviside's convection potential) is weaker along the motion by √(1 − β²) |

## What a derivation of zero requires

The same handle as in [`light-speed-isotropy`](../light-speed-isotropy/README.md),
`matter_to_light_speed_ratio` = *r*, here the limiting speed of the electron over the speed of
light. The null is derived when the electron's dispersion relation and the field equations of the
force that binds it are invariant under one and the same group; then *r* = 1 is not a choice.
For a continuum model: the inertia of a defect and the field between two defects must come out of
one set of equations, and the model must be able to say what happens when they do not share a
characteristic speed.

## Data

| case | experiment | measured e = anisotropy/(v/c)² |
|---|---|---|
| `pruttivarasin2015-cmb` | pair of ⁴⁰Ca⁺ ions, 3d ²D₅/₂, 23 hours on 19 April 2014 (arXiv:1412.2194) | (0.0 ± 3.2) × 10⁻¹² |
| `sanner2019-cmb` | two ¹⁷¹Yb⁺ clocks, ²F₇/₂, April–September 2017 (arXiv:1809.10742) | (0.0 ± 2.0) × 10⁻¹⁴ |
| `pruttivarasin2015-sun` | the Ca⁺ run, laboratory velocity = Earth's orbital velocity that day (29.65 km/s) | (−1.5 ± 3.3) × 10⁻¹⁰ |

Both papers publish uncorrelated linear combinations of (c_XX − c_YY, c_XY, c_XZ, c_YZ), the
spatial components of the electron tensor of the Standard-Model Extension in the Sun-centred
frame, where δH = −c_jk p_j p_k/m. A preferred-frame effect is c_jk = −(e/2) β_jβ_k; we fit *e* to
the four combinations by least squares ([`../_shared.py`](../_shared.py), `project_electron`).

- The Earth's orbital velocity on the day of the Ca⁺ run comes from the analytic ephemeris in
  ERFA (`epv00`); at the March equinox it points to −Y, as it should.
- The right ascension of the CMB apex is treated as unknown (see the cavity eval). At the printed
  direction: Ca⁺ (−0.8 ± 3.3) × 10⁻¹², Yb⁺ (−0.8 ± 1.4) × 10⁻¹⁴; over all right ascensions |e|/σ stays
  below 0.9 and 1.6.

## Scores (2026-12-15)

| theory | verdict | closeness | chi2/dof | answered | flags |
|---|---|---|---|---|---|
| status-quo | PASS | 100.0% | 0.218/3 | 3/3 |  |
| ether-lorentz | PASS | 100.0% | 0.218/3 | 3/3 |  |
| newton | FAIL | -1.2% | 2.46e+27/3 | 3/3 |  |
| ether-rigid | FAIL | -1.2% | 2.46e+27/3 | 3/3 |  |

`asymmetric-tensor` does not implement the observable: the manuscripts make no statement about
the levels of an atom moving through the medium.

## Known weaknesses

- **Electron minus photon.** Only the combination c_jk − κ̃e−^jk/2 is observable; both papers say
  so. The output is defined so that an anisotropic Coulomb law counts with the opposite sign and
  twice the size of an anisotropic kinetic energy.
- **Atomic theory in the data.** The conversion from hertz to c_jk uses a computed quadrupole
  moment of the electron momentum distribution (2% for Ca⁺).
- **Yb⁺ over half a year.** The paper's model takes c_MN constant in the Sun-centred frame; for a
  CMB-frame effect the cross term between the Sun's and the Earth's velocities (up to 16% of the
  pattern, varying through the run) is neglected.
- **Same data, two frames.** The two Ca⁺ cases are two projections of the same four numbers.
- **Nuclei are not tested here.** The analogous tests with nuclear spins (comagnetometers) are
  stronger still; they need a statement about nuclear forces that none of the reference theories
  makes.
