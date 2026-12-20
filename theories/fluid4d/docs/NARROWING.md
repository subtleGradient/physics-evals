# fluid4d 0.5 → 0.6: narrowed to what the medium computes itself

The rule (Tom, turn 5): eliminate anything in this row that violates the spirit of the theory; do not import
another theory or copy it and bolt it on; narrow each theory to what it actually covers, and widen it only
where its core concept earns it ([docs/DECOMPOSITION.md](../../../docs/DECOMPOSITION.md)).

Applied here as: a cell is kept only if this directory's code computes it from P1 to P7. A cell that ran
another row's module (`borrows:`) or typed another row's calculation again (`same_physics_as`) is removed.
Where the postulates claim the domain, the removed cell is a **TODO**: it abstains with a reason that begins
"todo:" and says what the row would need ([modules/todo.py](../modules/todo.py)). No new physics code was
written to replace a removed cell. No postulate, parameter or charge changed.

## Before and after

Both runs: `./pe run -t fluid4d --no-probes --no-board`, 2026-12-20, same machine, same board (159 evals,
105 counted; 8 skipped for want of data). Counted figures from [derivations/ledger.py](../derivations/ledger.py).

| | 0.5 (before) | 0.6 (after) |
|---|---|---|
| evals answered (all / counted) | 61 / 43 | 15 / 8 |
| PASS / TENSION / FAIL (all) | 49 / 3 / 9 | 10 / 2 / 3 |
| firm passes (all / counted) | 44 / 34 | 6 / 4 |
| counted firm passes run from borrowed code | 30 | 0 |
| counted FAILs | 5 (three Bell, GHZ, the Sun's quadrupole) | 1 (the Sun's quadrupole) |
| abstentions (out of scope + TODO) | 90 (90 + 0) | 136 (89 + 47) |
| description length, bits | 144,858 | 69,474 |
| borrowed code, bits / imported share | 52,128 / 56% | 0 / 0% |

The four counted firm passes left are all twins of a published answer (the primordial tilt is
`starobinsky-inflation`'s; lensing mass = dynamical mass and the short-range zero are every metric theory's;
the extra acceleration at Saturn is zero and in-sample). The ledger's column "not identical to a published
row's answer" reads 4 because it sees only borrow flags; the twins are not borrowed, they coincide.

## Cells kept (15), all computed in this directory, numbers unchanged to the digit

| eval | verdict | from |
|---|---|---|
| `galaxies/sparc-rotation-curves`, `sparc-rar-binned`, `sparc-btfr`, `sparc-outer-from-inner`, `kids-lensing-rar`, `lensing-rar-deprojected`, `lensing-btfr`, `lensing-circular-velocity`, `kmos3d-peak-speed` | as at 0.5 (PASS marginal / TENSION / FAIL as listed in the README) | P5, P6 (`modules/galaxies.py`) |
| `galaxies/slacs-light-vs-matter` | PASS | one metric (`modules/galaxies.py`) |
| `dynamics/saturn-external-field-quadrupole` | **FAIL** 7.6σ | P6 in the Galaxy's field (`modules/galactic_field.py`) |
| `dynamics/solar-system-extra-acceleration` | PASS (in-sample) | P6 and the medium's tension; the tension term Λc²r/3 is now computed from `medium.equilibrium_tension` instead of read from the status quo's module (same number) |
| `cosmology/planck2018-primordial` | PASS | P7, slow roll on the R² potential (`modules/cosmology.py`) |
| `gravity/short-range-inverse-square` | PASS | P7, the breathing mode's Yukawa term (`modules/short_range.py`) |
| `quantum/delayed-choice-single-photon-2006` (shown) | FAIL | P4 read as a classical wave (`modules/quantum.py`) |

## Cells dropped (46 evals, 41 observables), each now a TODO

| evals | 0.5 answer | why dropped | TODO: what the row would need |
|---|---|---|---|
| `gravity/mercury-perihelion`, `solar-light-deflection`, `cassini-shapiro-delay`, `gravitational-redshift`, `gyroscope-precession`, `black-hole-shadows` | 6 PASS | the status quo's `gravity.py` (general relativity), borrowed | the static field of a body as a solution of the medium's equations (Einstein's, by Lovelock), written here |
| `mechanics/moon-test`, `principia-third-law` | 2 PASS | the status quo's `history_mechanics.py`, borrowed | the weak-field limit of the medium's equations, written here |
| `dynamics/binary-pulsar-orbital-decay`, `double-pulsar-post-keplerian`, `pulsar-white-dwarf-orbital-decay`, `gw170817-speed`, `gw170817-shapiro-delay`, `gw-graviton-mass`, `llr-nordtvedt` | 7 PASS | the status quo's `dynamics.py`, `gw_dispersion.py`, `white_dwarf_binaries.py`, borrowed | waves of the medium and bodies that radiate them, solved here |
| `dynamics/g-dot`, `preferred-frame-gravity` | 2 PASS | the status quo's `dynamics.py`, borrowed | P3 (stiffness a material constant) and P2 (no rest frame) turned into the asked number here |
| `lorentz/light-speed-isotropy`, `electron-isotropy`, `time-dilation-ives-stilwell`, `vacuum-dispersion-grb`, `vacuum-dispersion-lhaaso`, `free-fall-universality`, `gw-polarization` | 7 PASS | the status quo's `lorentz.py`, borrowed | the null tests from P2 and P4, written here for each apparatus |
| `electromagnetism/stellar-aberration-1729`, `hertz-wave-speed-air` | 2 PASS | the status quo's `history_em.py`, borrowed | kinematics of light on the one cone, written here |
| `electromagnetism/fizeau-drag-1886` | PASS | the status quo's calculation retyped (`same_physics_as: status-quo`) | the same |
| `cosmology/union3-nodes`, `cosmic-chronometers`, `desi-dr1-bao`, `desi-dr2-bao`, `desi-dr2-bao-absolute`, `sdss-eboss-bao`, `planck2018-acoustic-scale`, `cmb-temperature` | 8 PASS | flat ΛCDM, the status quo's `cosmology.py`, borrowed | the medium's expansion integrated here; for BAO and the acoustic scale also a sound horizon, which needs a photon–baryon plasma the postulates do not describe |
| `cosmology/supernova-time-dilation`, `supernova-spectral-aging`, `tolman-surface-brightness` | 3 PASS | the status quo's `time_dilation.py`, `surface_brightness.py`, borrowed | light on the null rays of the uniform medium's metric, written here |
| `galaxies/wide-binaries-chae2023`, `wide-binaries-banik2024` (shown) | TENSION, FAIL | `mond`'s `external_field.py` (its flux integral), borrowed | P6's flux integral about the pair, written here |
| `quantum/bell-atoms-munich-2016`, `bell-photons-nist-2015`, `bell-photons-innsbruck-1998`, `ghz-four-photons-2003` (counted); `bell-spins-delft-2015` (shown) | 4 FAIL, 1 PASS | `local-hidden-variables`' `local_realism.py` (Bell's sawtooth model fitted to calibration samples, harmonic fits), borrowed | sources, analysers and detectors as excitations of the medium; the reason states that a local model cannot exceed the bounds the measurements violate: a FAIL when written |
| `quantum/photon-antibunching-quantum-dot` (shown) | FAIL | `semiclassical-radiation`'s `pulsed_coincidences.py`, borrowed | an emitter of the medium's own; the reason states the classical bound (ratio ≥ 1) against 0.02 measured |

`quantum/hong-ou-mandel-quantum-dot` was out of scope at 0.5 and is the same observable as antibunching, so it
now carries that TODO reason too (47 TODO cells in all).

## Judgment calls

1. **General relativity and ΛCDM became TODOs, not out of scope.** P1 to P3 are the core of the model and
   give Einstein's equations by Lovelock's theorem; the domain is claimed. But the row never solved them in
   its own terms: it ran the status quo's code. Writing those solutions now would be general relativity
   retyped, which is the bolt-on the rule forbids, so the cells wait for a calculation that is the medium's.
2. **P6 is kept.** Its function is McGaugh's fitting function and nothing in it is derived (the README has
   always said so), and it contradicts the cold, collisionless component of P5 in three places (README,
   "P6 inside a galaxy's field"). It is still one of the row's seven postulates, it is computed in this
   directory, its a₀ is tied to the medium's own tension, and it carries the row's one counted FAIL of its
   own. Removing it would remove that FAIL along with the postulate. That decision is the owner's, not a
   narrowing.
3. **P7 is kept.** The R² term is Starobinsky's, but the row reaches it as the next gradient order of a
   second-gradient medium, the one correction its symmetry allows without a ghost: an extension its core
   concept earns. Both cells are computed here.
4. **The Bell, GHZ and antibunching cells are TODOs, not answers.** The fluid's own statement is an
   inequality (no answer beyond the local bound), not a number; the numbers 0.5 scored were
   `local-hidden-variables`' model of each experiment. The four counted FAILs leave the tallies with them.
   The TODO reasons say the cells would fail; the board no longer counts it.
5. **The delayed-choice cell is kept.** Its three numbers follow from P4 read as a classical wave and were
   always this directory's code, although they equal `semiclassical-radiation`'s.
6. **The Saturn cell's tension term was rewritten, not removed** (one line: Λc²r/3 from `modules/medium.py`).
   It is the medium's own constant; the cell is P6's test in the solar system and is in P6's `fitted_on`.
7. **Ω_m and H₀ stay as fitted parameters** with the values flat ΛCDM's expansion takes, although the row no
   longer answers the expansion cells: they fix Λ, hence a₀ and P7's range.
8. **Scope** (`theory.yaml`): gravity, dynamics, mechanics, lorentz, cosmology, galaxies, quantum. The three
   light-cone cells of the electromagnetism pack are TODOs, but the pack is not claimed (the medium has no
   charge).
