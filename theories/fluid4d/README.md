# fluid4d — the vacuum as a four-dimensional second-gradient fluid

**What this row is (version 0.5).** General relativity, flat ΛCDM with its two fitted numbers, and
Starobinsky's inflation, read as the mechanics of one classical continuous medium, with the one-body
Schrödinger equation set next to it. Of its 38 answers on counted evals (final board), 31 are identical to the status
quo's, and most of those are the status quo's own modules, borrowed; every line of code that ran is
either in a borrowed file or is declared to be another row's physics. It has **no firm pass of its own**
where the status quo is silent or worse. What the postulates add to the status quo is (a) a reading:
Einstein's equations as the equations of motion of a fluid that has no reference configuration;
(b) one number the status quo fits and this model computes, the primordial tilt, which is
Starobinsky's result (since this version with the number of e-folds computed from a bracket of reheating
histories instead of typed); and (c), new in this version, the failures that follow from taking the
reading at its word. A classical medium is local, so the row answers the Bell tests with Bell's bound and
fails them (29.8σ on `quantum/bell-chsh`, 101σ on `quantum/ghz-mermin`); a flow has no spin, so it fails
Stern–Gerlach, the anomalous Zeeman effect and the gyromagnetic factor; its light is a wave that divides at
every beam splitter, so it fails the two photon-counting evals (389σ on `quantum/hom-quantum-dot`, 9340σ on
`quantum/photon-antibunching`; cells added after review, see "Known failures and gaps", item 10). Version 0.5 was made by removal:
the liquid drop, the atoms beyond one body, and the galaxy law of version 0.4, which contradicted the
model's own dark component, are gone. The row covers less than 0.4 did and no longer contradicts itself.

**The numbers, before and after** (the harness's, all packs, with probes; the column for 0.5 is the output of
[derivations/readme_numbers.py](derivations/readme_numbers.py), which reads `scoreboard/scoreboard.json`; the steps
are in [docs/REMOVALS.md](docs/REMOVALS.md)):

| | 0.4 | 0.5 |
|---|---|---|
| description length, bits (own code + borrowed code + parameters + charges + command line) | 122.6 kbit | 112,275 |
| of which own code / borrowed code (the SDK's physics helpers included) / command line | 38.5 kbit / – / – | 24,456 / 87,656 / 120 |
| knob bits (fitted or carried) | – | 83 |
| declared parameters | 18 | 4 (2 fitted, 1 measured, 1 postulated) |
| charged choices | 4 | 0 bits |
| firm passes on counted evals (strict passes) | – | 30 (31) |
| of those, its own (N) / known beforehand (S) / not its own | – | 0 / 0 / 30 |
| answers on counted evals (identical to the status quo's) | – | 38 (31) |
| where they differ from the status quo's: better / same / worse | – | 1 / 1 / 5 |
| breadth (mean closeness over counted packs, out of scope = 0) | – | 38.0% |
| all evals: PASS / TENSION / FAIL / declined | – | 46 / 4 / 18 / 97 |
| imported share of the executed code (in borrowed files / own lines that are another row's physics) | – | 1.00 (0.66 / 0.34) |
| unseen share of the cosmic energy | – | 0.953 |

From the final board: generated 2026-12-16T06:14:34+0000, commit 4903aae; 165 evals, 84 counted; version 0.5.

The description length is by the measure of the final board, which changed meaning during the evening (borrowed
files are charged in full, the SDK's physics helpers are charged, and the command line is charged): by this measure
version 0.4 was 122.6 kbit (own code 38.5 kbit, 18 parameters, 4 declared choices) and version 0.5 is 112.3 kbit
(own code 24.5 kbit, 4 parameters, no declared choice). Version 0.4 is not a row of the final board, so its other
cells in the table are left empty (its four numbers are those of
[journal/0008](../../journal/0008-ages-entanglement-codes-and-what-a-complexity-score-can-punish.md)). The board's N is
the number of firm passes of a row's own on counted evals that were not known beforehand. The row has none: the
board counts all 30 of its firm passes as borrowed.

**The same comparison on the earlier board** (a record, not comparable with the table above: the earlier measure
of length, 145 evals of which 75 were counted; 0.4 from the run at 19:38 PST on 2026-12-15, 0.5 from the run at
20:08 PST, scoreboard of commit a78191c at 20:14 PST). Description length 74,756 → 51,979 bits (own code
39,248 → 23,112, borrowed code 35,312 → 28,824); knob bits 220 → 57; firm passes on counted evals 27 (24 on the
counted set of 20:14) → 25, none from its own code where the status quo is silent or worse; answers on counted
evals 38 (28 identical to the status quo's) → 33 (26); breadth 58.9% → 40.9%; all evals PASS / TENSION / FAIL /
declined 44 / 2 / 15 / 61 → 41 / 4 / 13 / 87; imported share of the executed code 0.51 → 1.00. No removal cost a
firm pass. These are the numbers of [docs/REMOVALS.md](docs/REMOVALS.md) and of the table of steps in the
changelog below, which were not recomputed.

**What moved between that board and the final one.** The board grew from 145 to 165 evals and from 75 to 84
counted ones, and the row gained cells after review:
- 20:57 PST: `quantum/photon-antibunching` and `quantum/hom-quantum-dot`, both FAIL, both shown and not counted,
  both answered with one borrowed file (`classical-wave-light/modules/coincidences.py`); "Known failures and
  gaps", item 10. The refusals of the row carry their reasons on the board since then (`modules/out_of_scope.py`,
  which the harness does not charge as calculation).
- 21:07 PST: six cells after a second batch of late ledger entries (item 11). Four of them stand:
  `electromagnetism/fizeau-drag` and `sagnac-earth-rotation` (PASS, counted; the status quo's answers, borrowed,
  identical to the last digit: passes of special relativity's kinematics, not of the medium; the board counts both
  as borrowed), `cosmology/tolman-surface-brightness` and `atomic/muonic-lamb-shift` (FAIL, shown and not
  counted). They bring two more of the status quo's files (`modules/classic_em.py`, `outsider_tests.py`), each
  charged whole.
- 21:20 PST: the other two of the six, `mechanics/hist-kepler-third-law` and `mechanics/hist-moon-test`, borrowed
  at 21:07 from the status quo's Newtonian-limit module (PASS, identical), **were declined again on review**
  ([LEDGER.md](LEDGER.md), "Withdrawn on review"): no other row built on borrowed general relativity was given
  these cells, and the mechanics pack became a counted pack that evening. The row answers nothing in
  `mechanics`; both cells are ABSTAIN on the final board, with that reason.
- Later the same evening five evals were added that the row declines with its reason for the pack
  (`atomic/sodium-valence-levels`, `sodium-series-terms`, `sodium-fine-structure`,
  `nuclear/alpha-decay-half-lives`, `nuclear/magnetic-moments-odd-a`).

Read next: [LEDGER.md](LEDGER.md) (what the postulates predict, written before the new evals were read,
with kill conditions, and predictions for measurements not yet made: the primordial tensor ratio, no
gravity-mediated entanglement, the primordial non-Gaussianity, no evolution of dark energy);
[docs/KNOBS.md](docs/KNOBS.md) (the inventory of version 0.4 that the removals started from);
[docs/REMOVALS.md](docs/REMOVALS.md) (each removal with its cost).

## Lineage

| version | idea | what killed it |
|---|---|---|
| [`fluid3d-sink`](../fluid3d-sink/) | a classical fluid in absolute time; masses are sinks; gravity is the inflow; light is a wave carried by the flow | detectable motion through the medium (`lorentz/*`), no perihelion advance, no time dilation |
| [`fluid3d-river`](../fluid3d-river/) | all matter is waves of the medium, so rods and clocks are made of the same stuff and motion is undetectable; the inflow at escape speed gives the acoustic metric | its waves are longitudinal (gravitational-wave polarization), the inflow violates conservation for a medium of uniform density, no rotation |
| `fluid4d` 0.3 | the medium is four-dimensional and has no reference configuration; a response law for galaxies (P6) | P6 used the dark component of P5 as if it had no gravity |
| `fluid4d` 0.4 | 0.3 extended to atoms and nuclei by adopting textbook results as postulates and borrowing a fit | a fixture with no idea, [`_patchwork`](../_patchwork/), scored the same; nothing it added was its own |
| **`fluid4d` 0.5** (this) | what is left when everything the medium does not give is removed | as a theory of matter: the Bell tests, Stern–Gerlach, the Zeeman effect (below). As a theory of gravity and cosmology it stands exactly where the status quo stands |

## Postulates

The numbers are those of version 0.4; removed postulates keep their numbers so that older notes still
read correctly.

**P1 — One medium, no container.** There is one continuous medium. Its state at a point is the spacing
of neighbouring elements in four independent directions: a symmetric tensor *g* (ten numbers), the
medium's internal metric. Lengths and durations are relations between elements of the medium, not
properties of a background. The medium is classical.

**P2 — Fluid symmetry in four dimensions.** The medium has no preferred reference configuration: its
action is unchanged by any smooth relabelling of its elements. In three dimensions this is Noll's
definition of a fluid as opposed to a solid. Here it holds in four.

**P3 — Second gradient, stable.** At leading order in curvature the action density depends on *g* and
its first and second derivatives (a second-gradient material, like Korteweg's capillary fluids), and
the equations of motion are second order.

**P4 — Matter is excitation.** Matter and radiation are excitations of the medium. At wavelengths long
compared with its microstructure they are fields on *g*, coupled to it universally. (Which fields
exist, and charge, are not explained.)

**P5 — The elements are conserved.** The number of elements is conserved, so the medium has a phase θ
with a shift symmetry and an excitation pressure *P(X)*, *X* = −*g*^{μν}∂_μθ∂_νθ, with an equilibrium
*P′(X₀)* = 0. Near equilibrium this is a cosmological constant plus a cold component that gravitates
(Scherrer 2004).

**P6 — removed in 0.5.** (A response law that multiplied the pull of visible matter in galaxies by
ν(g_N/a₀), with a₀ tied to Λ. See "The one-medium attempt" below.)

**P7 — The next gradient order.** The only correction at the next order that P2 allows and that keeps
the medium stable is ℓ²R² (the other invariant, the square of the Weyl tensor, brings a ghost). It adds
one massive scalar mode, the medium's breathing mode, and makes the early universe inflate. This is
Starobinsky's model of 1980, adopted.

**P8 — One matter excitation is a flow with a compact phase (postulated; Madelung 1927, Schrödinger
1926; cut back in 0.5).** A single matter excitation in a given potential is an irrotational flow with
the second-gradient pressure of capillarity ħ²/(4*m*²ρ), whose phase is compact (circulation in whole
multiples of *h*/*m*). That is the one-body Schrödinger equation, non-relativistic and without spin,
and nothing more. Three things in it are put in by hand and none follows from P1–P7: the capillarity
with the same ħ for every mass; the compact phase (without it the flow equations have solutions that
are not wave functions; Wallstrom 1994); and the flow itself, which is a field of one electron and is
not the gravitational medium. The Dirac form of 0.4 is gone.

**P9, P10, P11 — removed in 0.5.** (The zero-point electromagnetic field with Bethe's and Welton's
shift; the two-electron Schrödinger equation; the liquid drop.)

## What follows

| from | consequence | status | evals |
|---|---|---|---|
| P1–P3 | Lovelock's theorem (1971): in four dimensions the only such action is ∫√−g (R − 2Λ)/2κ. The medium has two material constants: a curvature stiffness 1/κ = c⁴/8πG and an equilibrium tension Λ. Its equations of motion are Einstein's. | derived, given the theorem; the calculations are the status quo's, borrowed | `gravity/*`, `dynamics/*`. The slow-motion limit is Newton's, but `mechanics/hist-kepler-third-law` and `hist-moon-test` are declined: borrowed at 21:07 PST, declined again at 21:20 (LEDGER.md, "Withdrawn on review") |
| P1–P3 | Waves of the medium are transverse, two polarizations, speed *c*. A longitudinal mode exists only at the next gradient order and is massive. | derived | gravitational-wave speed, polarization, the Shapiro delay of GW170817 |
| P2, P4 | The ground state has stress −(Λ/κ) *g*: isotropic in four dimensions, so it has no rest frame. Rods and clocks are excitations on the same cone, and motion through the medium is undetectable. | derived; borrowed calculation | `lorentz/*`, `electromagnetism/michelson-morley`, `fizeau-drag`, `sagnac-earth-rotation` |
| P4 | One cone for all species; universal free fall; the mass that bends light is the mass that holds the stars. | postulated | free fall; `galaxies/slacs-light-vs-matter` |
| P1, P4, P5 | Every interval at a source at redshift z is seen 1 + z longer, and the surface brightness of identical objects falls as (1 + z)⁻⁴ (Tolman). | derived; the status quo's statements | `cosmology/supernova-time-dilation`; `cosmology/tolman-surface-brightness`: **fail**, as every expanding row |
| P5 | Near equilibrium the excitation has energy density ρ_Λ + ρ_m a⁻³ to relative accuracy ε/4, ε the fractional departure from equilibrium: one fluid gives a cosmological constant and a cold component. The expansion history is flat ΛCDM's. | derived, with the same two fitted numbers as ΛCDM; borrowed calculation | `cosmology/*` |
| P3, P7 | The scalar mode of P7 adds a Yukawa term to Newton's law, of strength 1/3 (the known result for an R² term; from memory, unchecked) and range ħ/Mc = 6 × 10⁻³⁰ m, fixed by the same length that fixes the primordial amplitude (`modules/inflation.py` serves both). No departure from the inverse square at any distance a laboratory can reach. | derived | `gravity/inverse-square-short-range` |
| P7 | The tilt and the tensor ratio of the primordial fluctuations follow from the number N of e-folds (to leading order n_s = 1 − 2/N, r = 12/N²; the module uses the full slow-roll expressions). N is computed from the measured amplitude of the fluctuations and today's black body, between two bounds on when the breathing mode's energy became heat: instantly (N = 55.9 at 0.05/Mpc) or as late as nucleosynthesis allows (41.8). The relation between N and the field is the exact homogeneous solution, integrated in `modules/inflation.py`. The answer is the middle, n_s = 0.9595 ± 0.0060 and r = 0.0041 at 0.002/Mpc. Starobinsky's result. | derived in slow roll; the amplitude is consumed | `cosmology/planck2018-primordial` |
| P1, P4 | **The model is a local classical field theory.** For two systems measured far apart Bell's bounds hold: CHSH at most 2, the Clauser–Horne ratio at most 1, the local limits for four photons. Light is a wave with a definite polarization passed by Malus's law, which is inside Leggett's class too. | derived; the explicit local models are Bell's, borrowed from `local-hidden-variables` | `quantum/bell-*`, `ghz-mermin`: **fail** (`bell-munich-raw`: tension); `leggett-inequality`: tension |
| P4 | A wave takes both arms of an interferometer; the visibility depends on the final configuration only. | derived; the same answer as the status quo's | `quantum/delayed-choice` |
| P1, P4 | **The same wave divides at every beam splitter.** Two detectors behind one beam splitter click together at least as often as chance: the zero-delay coincidence fraction is at least 1 (the mean of the squared intensity over the square of its mean). Two pulses that meet on a beam splitter leave at least half of the chance coincidences, and the peaks one period away are not lowered. | derived, given that a detector responds to the intensity on it (W1 of `classical-wave-light`, whose calculation this is, borrowed) | `quantum/photon-antibunching`, `quantum/hom-quantum-dot`: **fail** |
| P8 | One-electron levels E_n = −μc²(Zα)²/2n², the same for every l and j. Fringes behind two slits. | postulated; Bohr's and Schrödinger's formula | `atomic/hydrogen-*` (strict FAIL: no fine structure, no Lamb shift), `atomic/muonic-lamb-shift` (FAIL: zero), `quantum/double-slit-electrons` |
| P8 | **A flow has no spin.** Its only magnetic moment is orbital: gyromagnetic factor 1, one undeflected beam for an atom with l = 0, g = 1 or no splitting for every level in a magnetic field. | derived from P8 | `quantum/stern-gerlach`, `quantum/zeeman-lande-g`, `electromagnetism/barnett`: **fail** |

Checks by machine: numerical and computer-algebra scripts in [derivations/](derivations/) (01: defects
are curvature; 02: one fluid gives Λ plus matter; 03 and 06: the choice of the removed P6 and its dark
budget, kept as the record of how that law was chosen; 07: the one-medium attempt; 08: what a fluid
with pressure P(X) can and cannot do around a galaxy), and Lean theorems in
[derivations/lean/](derivations/lean/). **The Lean files were not touched in this version.** What they
cover of 0.5: the identities around P1–P5 (not Lovelock's theorem, which is cited), the slow-roll
formulas of P7 for the tilt and the tensor ratio at a given field value (the slow-roll relation between
N and the field, which `Inflation.lean` also proves, is no longer what the module uses: it integrates
the exact solution), the kinematics of the null tests, and the one-body levels of P8. `Galaxies.lean` still
proves the limits of the response function and the tie a₀(Λ) of the removed P6; those theorems are now
about version 0.4 and about nothing this row answers.

## Every observable, and whose calculation it is

| observables | evals | status | whose calculation |
|---|---|---|---|
| `orbit.perihelion_advance`, `light.deflection`, `light.shapiro_delay`, `clock.gravitational_redshift`, `gyro.precession`, `bh.shadow_diameter` | `gravity/*` | derived | the status quo's (general relativity), borrowed |
| `gravity.graviton_mass`, `binary.gravity_boost` | `dynamics/graviton-mass-bound`, `galaxies/wide-binaries` | derived | the status quo's, borrowed: zero, and Newton's attraction |
| `gravity.inverse_square_deviation_range` | `gravity/inverse-square-short-range` | derived from P7 | own: the scalar mode's Yukawa term, strength 1/3, range 6 × 10⁻³⁰ m computed from the primordial amplitude; for the strengths the eval asks about the answer is zero, as the status quo's |
| `gw.speed`, `gw.potential_delay`, `binary.orbital_decay`, `binary.post_keplerian`, `freefall.self_gravity`, `gravity.constant_drift`, `gravity.preferred_frame`, `orbit.anomalous_acceleration` | `dynamics/*` | derived | the status quo's, borrowed (the last one had a term of its own in 0.4; it went with P6) |
| `lorentz.*`, `gw.polarization_content`, `freefall.eotvos_parameter` | `lorentz/*`, `electromagnetism/michelson-morley` | derived (free fall: postulated) | the status quo's, borrowed |
| `light.drag_coefficient`, `light.sagnac_beat_frequency` | `electromagnetism/fizeau-drag`, `sagnac-earth-rotation` | derived (kinematics) | the status quo's (`modules/classic_em.py`, these two observables only), borrowed |
| `orbit.distances_from_periods`, `gravity.surface_fall_from_orbit` | `mechanics/hist-kepler-third-law`, `hist-moon-test` | declined with the reason (ABSTAIN on the final board) | – (borrowed from the status quo's `modules/eras_mechanics.py` at 21:07 PST, PASS and identical; declined again at 21:20 on review, LEDGER.md, "Withdrawn on review": the question tests Newton's inverse square, which every metric theory contains, and no other row that contains general relativity is given these cells) |
| `galaxy.surface_brightness_dimming` | `cosmology/tolman-surface-brightness` | derived | the status quo's (`modules/outsider_tests.py`, this observable only), borrowed |
| `cosmo.distance_modulus*`, `cosmo.bao*`, `cosmo.hubble_rate`, `cosmo.cmb_acoustic_scale`, `cosmo.cmb_temperature` | `cosmology/*` | fitted (Ω_m, H₀) | the status quo's (flat ΛCDM), borrowed |
| `cosmo.time_dilation` | `cosmology/supernova-time-dilation` | derived | one own line; the status quo's statement |
| `cosmo.primordial_spectrum` | `cosmology/planck2018-primordial` | derived; the amplitude is consumed | own code; Starobinsky's model (`same_physics_as: starobinsky-inflation`), with the e-folds computed instead of typed |
| `lensing.mass_ratio` | `galaxies/slacs-light-vs-matter` | derived | own (one metric: the ratio is 1); identical to the status quo's answer |
| `galaxy.rotation_curve`, `galaxy.radial_acceleration`, `galaxy.tully_fisher`, `lensing.galaxy_acceleration` | the rest of `galaxies/*` | declined with the reason | – |
| `bell.chsh`, `bell.ch_ratio`, `ghz.four_photon` | `quantum/bell-*`, `ghz-mermin` | derived (locality) | `local-hidden-variables`' models, borrowed |
| `bell.leggett` | `quantum/leggett-inequality` | derived | one own line; the law of the row `leggett-nonlocal-realism` |
| `interference.delayed_choice`, `matterwave.two_slit_fringes` | `quantum/delayed-choice`, `double-slit-electrons` | derived; postulated (P8) | own lines; the status quo's physics |
| `photon.zero_delay_coincidences`, `photon.pulse_train_interference` | `quantum/photon-antibunching`, `hom-quantum-dot` | derived (a wave divides) | `classical-wave-light`'s bounds, borrowed |
| `atom.beam_magnetic_deflection`, `atom.lande_g_factor`, `magnet.gyromagnetic_g_factor` | `quantum/stern-gerlach`, `zeeman-lande-g`, `electromagnetism/barnett` | derived from P8 | own; the answers of a flow without spin |
| `atom.level_energy`, `atom.ionization_energy` (one electron) | `atomic/hydrogen-*`, `hydrogenlike-ionization` | postulated | own lines; Bohr's and Schrödinger's formula, the same cells as `bohr` and `quantum-mechanics` |
| `atom.muonic_lamb_shift` | `atomic/muonic-lamb-shift` | postulated | one own line: zero, the statement of the hydrogen Lamb-shift cell for a bound muon |

Also declined: `cosmology/cosmological-constant-magnitude` (the equilibrium tension is one of the two fitted
numbers, not derived from the expansion rate).

Everything else is out of scope and scores zero: all of `nuclear`, `particle`, `matter`, `thermal` and
`devices` and `mechanics`; atoms with two or more electrons (sodium's valence levels among them) and x-ray lines; the
fine-structure constant and the mass ratio; the photoelectric effect, Compton scattering, Kaufmann's
experiment, cathode rays and the other evals that need charge coupled to the electromagnetic field (the
model has no account of charge); Franck–Hertz, the quantum Hall effect, diffraction of molecules. Kepler's
third law and the Moon test follow from P1–P3 in the Newtonian limit, and the row declines them all the same:
they were borrowed from the status quo at 21:07 PST (PASS, identical) and declined again at 21:20 on review
([LEDGER.md](LEDGER.md), "Withdrawn on review"), because no other row built on borrowed general relativity is
given these cells; the reason is on the board. Fizeau's and Sagnac's experiments, answered at the same time,
stay: they are the classic tests of a medium, and this row is one.

Since 2026-12-15, 20:58 PST, every such refusal shows the row's own reason on the board instead of "observable
not implemented by this theory": `modules/out_of_scope.py` registers the 78 observables (86 evals of the final
board) the row does not answer and declines each with a text copied from [LEDGER.md](LEDGER.md) or, where the
ledger names none, from this file. (77 observables at first; six were answered at 21:07 PST, item 11 below; two of
those six, Kepler's third law and the Moon test, came back at 21:20; five observables of evals added late the same
evening were added at 22:15: three of sodium, alpha-decay half-lives and nuclear magnetic moments.) For 15
observables (16 evals) it is the ledger's specific reason (the charge coupling that went
with P9; a many-electron state; no account of charge; G is consumed; a classical medium has no finite radiation
constants). For 2 (Kepler's third law, the Moon test) it is the ledger's account of the withdrawal. For 2 it is
this file's (the cosmological
constant's magnitude; Millikan's drops). For 45 (53 evals: the atomic, nuclear, particle and matter packs) it is
the one line the ledger or this file has for the whole pack; the five late observables are among these, and the
ledger, written before their evals existed, names none of them. For 5 (photon attenuation and the devices pack)
the ledger says "No statement." without a reason, and the text says that. For 9 (8 evals on the final board)
neither file says
anything and the text is "not covered by the ledger: the model has no statement"; no reason was made up for
them. No physics and no answer is in that file. The other 11 of the row's 97 refusals on the final board are
raised by the modules that answer the neighbouring questions (8 galaxy evals: the distribution of the dark
component is not computed; 3 two-electron evals).

### The row's cells on the final board

Every eval on which the board has an answer of this row, as the board has it (the output of
`python3 theories/fluid4d/derivations/readme_numbers.py cells`; the other 97 cells are ABSTAIN). "Counts as" is
the board's word for what a firm pass is: wherever the board gives a word for this row it is `borrowed`; a dash
is a cell the board does not class as a firm pass.

| eval | counted | verdict | sigma | closeness | counts as |
|---|---|---|---|---|---|
| `atomic/hydrogen-fine-structure` | no | FAIL | 5.86e+07 | -17.5% | – |
| `atomic/hydrogen-lamb-shift` | no | FAIL | 9.1e+06 | -16.6% | – |
| `atomic/hydrogen-levels` | yes | FAIL | 7.67e+08 | 46.6% | – |
| `atomic/hydrogenlike-ionization` | no | FAIL | 1.26e+07 | 41.8% | – |
| `atomic/muonic-lamb-shift` | no | FAIL | 6.42e+03 | 16.4% | – |
| `cosmology/cmb-temperature` | yes | PASS | 0.00967 | 98.6% | borrowed |
| `cosmology/cosmic-chronometers` | yes | PASS | 0.0331 | 98.7% | borrowed |
| `cosmology/des-dovekie` | no | PASS | 0.00116 | 96.7% | – |
| `cosmology/des-dovekie-nodes` | yes | PASS | 1.04 | 97.6% | borrowed |
| `cosmology/des-sn5yr` | no | PASS | 0.00174 | 96.7% | – |
| `cosmology/des-sn5yr-nodes` | no | PASS | 2.5 | 95.8% | – |
| `cosmology/desi-dr1-bao` | no | PASS | 0.962 | 95.9% | borrowed |
| `cosmology/desi-dr2-bao` | yes | PASS | 0.544 | 97.1% | borrowed |
| `cosmology/desi-dr2-bao-absolute` | no | PASS | 0.433 | 97.4% | borrowed |
| `cosmology/pantheonplus` | no | PASS | 0.000514 | 97.0% | borrowed |
| `cosmology/pantheonplus-nodes` | yes | PASS | 2.06 | 94.8% | borrowed |
| `cosmology/planck2018-acoustic-scale` | yes | PASS | 0.233 | 100.0% | – |
| `cosmology/planck2018-primordial` | yes | PASS | 0.776 | 96.5% | borrowed |
| `cosmology/sdss-eboss-bao` | no | PASS | 0.514 | 97.2% | borrowed |
| `cosmology/shoes-distance-ladder` | yes | TENSION | 3.92 | 71.5% | – |
| `cosmology/supernova-time-dilation` | yes | PASS | 0.176 | 94.4% | borrowed |
| `cosmology/tolman-surface-brightness` | no | FAIL | 70.1 | -5.9% | – |
| `cosmology/union3-nodes` | no | PASS | 1.64 | 99.2% | borrowed |
| `dynamics/binary-pulsar-orbital-decay` | yes | PASS | 0.678 | 99.2% | borrowed |
| `dynamics/double-pulsar-post-keplerian` | yes | PASS | 0.0991 | 100.0% | borrowed |
| `dynamics/g-dot` | yes | PASS | 0.162 | 100.0% | borrowed |
| `dynamics/graviton-mass-bound` | no | PASS | 0 | 100.0% | borrowed |
| `dynamics/gw170817-shapiro-delay` | no | PASS | 1.13 | 99.2% | borrowed |
| `dynamics/gw170817-speed` | yes | PASS | 1.13 | 99.6% | borrowed |
| `dynamics/llr-nordtvedt` | yes | PASS | 1 | 100.0% | borrowed |
| `dynamics/preferred-frame-gravity` | no | PASS | 0 | 100.0% | borrowed |
| `dynamics/solar-system-extra-acceleration` | no | PASS | 0 | 100.0% | borrowed |
| `dynamics/solar-system-perihelion-residuals` | yes | PASS | 0.0585 | 100.0% | borrowed |
| `dynamics/solar-system-quadrupole` | yes | PASS | 1 | 100.0% | borrowed |
| `electromagnetism/barnett` | yes | FAIL | 14.7 | 11.1% | – |
| `electromagnetism/fizeau-drag` | yes | PASS | 0.592 | 100.0% | borrowed |
| `electromagnetism/michelson-morley` | no | PASS | 0 | 100.0% | borrowed |
| `electromagnetism/sagnac-earth-rotation` | yes | PASS | 1.3 | 96.0% | borrowed |
| `galaxies/slacs-light-vs-matter` | yes | PASS | 0.19 | 100.0% | borrowed |
| `galaxies/wide-binaries` | no | FAIL | 6.87 | 63.6% | – |
| `gravity/black-hole-shadows` | yes | PASS | 0.604 | 100.0% | borrowed |
| `gravity/cassini-shapiro-delay` | yes | PASS | 0.679 | 100.0% | borrowed |
| `gravity/gravitational-redshift` | yes | PASS | 0.269 | 99.9% | borrowed |
| `gravity/gyroscope-precession` | yes | PASS | 0.0323 | 100.0% | borrowed |
| `gravity/inverse-square-short-range` | no | PASS | 0 | 100.0% | borrowed |
| `gravity/mercury-perihelion` | yes | PASS | 0.148 | 100.0% | borrowed |
| `gravity/solar-light-deflection` | yes | PASS | 0.771 | 99.7% | borrowed |
| `lorentz/electron-isotropy` | yes | PASS | 0.0317 | 100.0% | borrowed |
| `lorentz/free-fall-universality` | yes | PASS | 0.146 | 100.0% | borrowed |
| `lorentz/gw-polarization` | yes | PASS | 0 | 100.0% | borrowed |
| `lorentz/light-speed-isotropy` | yes | PASS | 0.461 | 99.5% | borrowed |
| `lorentz/time-dilation-ives-stilwell` | yes | PASS | 0.641 | 100.0% | borrowed |
| `lorentz/vacuum-dispersion-grb` | yes | PASS | 0.394 | 99.8% | borrowed |
| `lorentz/vacuum-dispersion-lhaaso` | yes | PASS | 0.00406 | 100.0% | borrowed |
| `quantum/bell-chsh` | yes | FAIL | 29.8 | 44.8% | – |
| `quantum/bell-human-choices` | yes | FAIL | 65.3 | 10.4% | – |
| `quantum/bell-innsbruck-raw` | no | FAIL | 32.4 | 4.4% | – |
| `quantum/bell-munich-raw` | no | TENSION | 4.14 | 68.6% | – |
| `quantum/bell-nist-published` | no | FAIL | 5.42 | 49.6% | – |
| `quantum/bell-nist-raw` | no | FAIL | 5.39 | 81.0% | – |
| `quantum/delayed-choice` | no | PASS | 0.515 | 100.0% | borrowed |
| `quantum/double-slit-electrons` | no | TENSION | 1.77 | 75.7% | – |
| `quantum/ghz-mermin` | yes | FAIL | 101 | -18.2% | – |
| `quantum/hom-quantum-dot` | no | FAIL | 389 | 2.2% | – |
| `quantum/leggett-inequality` | no | TENSION | 3.22 | 70.9% | – |
| `quantum/photon-antibunching` | no | FAIL | 9.34e+03 | 0.8% | – |
| `quantum/stern-gerlach` | yes | FAIL | 737 | -16.1% | – |
| `quantum/zeeman-lande-g` | no | FAIL | 5.69e+05 | 10.6% | – |

From the final board: generated 2026-12-16T06:14:34+0000, commit 4903aae; 165 evals, 84 counted; version 0.5.

## The one-medium attempt (what became of P6)

Version 0.4 used the dark component twice in opposite ways: in cosmology it was five sixths of the
matter and gravitated; in galaxies it only multiplied the pull of visible matter and had no gravity of
its own. This session tried once more to get both from one set of equations, with the cosmology's two
numbers and nothing per galaxy, and scored every variant on both packs
([derivations/07](derivations/07_one_medium_attempt.py), full table in
[07_output.txt](derivations/07_output.txt); the arguments in
[derivations/08](derivations/08_static_response_of_a_fluid.py); the account in
[docs/REMOVALS.md](docs/REMOVALS.md), step 3). Which variants the postulates pick, and the rule for
what to do with the result, were committed before the galaxy scores were read (LEDGER.md, addendum).

- **Gravity alone cannot do it.** A fluid at rest in a potential has a density that is a function of
  the potential, so the speed of its flat rotation curve is a constant of its equation of state: the
  same for every visible mass, where the measured relation is v ∝ M_b^(1/4). P6 does not follow from P5.
  Scored as Newton's law plus the cosmic share of dark mass (5.25 times the visible): strict FAIL on
  every SPARC and lensing eval.
- **The route of the literature** (Berezhiani and Khoury's superfluid dark matter) fixes the law with
  no interpolating function, g = g_N + √(a₀ g_N), at the price of an exponent chosen to give flat
  rotation curves (P ∝ X^(3/2); the quadratic minimum of P5 gives the wrong power), a coupling of the
  phase to matter that breaks P5's symmetry and P4's universality, and a force that light does not
  feel. Scored with this model's numbers: rotation curves about as in 0.4 (χ²/dof 4.75 against 4.47),
  the solar system FAIL by five orders of magnitude, every lensing eval FAIL. Making light follow needs
  a coupling with a factor set to 2 by hand, which its authors call unprotected by any symmetry; that
  variant was declared a non-candidate before its score was read.
- **The other half alone** (P6 kept, no dark matter in cosmology) fails 12 of the 16 cosmology evals.

No variant passes both packs, so P6 was removed. The regularity it encoded (rotation curves follow the
visible matter) is now an unexplained fact for this model, as it is for the status quo. The recorded
result of version 0.4 on the lensing evals built last session stands as it was: the shape of the law
held to 1 Mpc and its zero point was low by 14–15% in speed (`mond`: 9–10%); nothing was retuned.

## What is and is not claimed

- **As a theory of gravity it is general relativity**, by Lovelock's theorem. Every gravity eval is
  passed or failed exactly as general relativity passes or fails it, with the status quo's code. The
  reading buys an answer to "why is motion through the medium undetectable" that is a symmetry of the
  material, and it evades the Weinberg–Witten obstruction to emergent gravity the same way general
  relativity does: the relabelling symmetry is exact, not emergent. It buys no number.
- **P4 assumes what a microscopic theory would have to prove**: that every excitation sees the same
  cone. Condensed-matter analogues generically give each species its own speed (Volovik; see
  [`superfluid-vacuum-volovik`](../superfluid-vacuum-volovik/)), and an effective metric for
  excitations is kinematics, not Einstein's dynamics. This model gets the dynamics by postulating the
  symmetry (P2) and the gradient order (P3), not from a microscopic medium. A medium with a reference
  configuration (an elastic solid; [`elastic-spacetime`](../elastic-spacetime/)) would have a second
  metric and longitudinal waves; P2 is what excludes both, at the price that the model is then general
  relativity.
- **P5 reproduces ΛCDM's expansion and does not improve on it.** The two numbers are ΛCDM's, fitted. A
  single-valued flow cannot pass through itself, so the fluid picture of the dark component fails where
  its streams cross in collapsing structures, and the model has no statement about what replaces it.
- **P7 is Starobinsky's inflation**, equally available to the status quo, whose implementation here
  fits the tilt instead. The cell is marked `same_physics_as: starobinsky-inflation`: the number now
  differs from that row's (which types N = 55) only because the e-folds are computed here from the
  amplitude and a reheating bracket. That computation is Starobinsky's model done more carefully, not
  something the medium adds; it is offered to the row `starobinsky-inflation`, which was not edited
  (its answer must not change after the data were seen).
- **P8 is quantum mechanics for one body, postulated**, not derived from the medium, and it is all the
  quantum mechanics the row has. Its cells are `same_physics_as: status-quo` and cannot favour this
  model.
- **No stated uncertainty anywhere except the tilt**, where it is the half-width of the computed bracket of
  reheating histories and nothing else.
- **The row says nothing of its own about galaxies, nuclei, particles or matter in bulk.**

## Known failures and gaps

Numbers are from the runs of 2026-12-15 at version 0.5 (`./pe run -t fluid4d -j 3`, with probes; the late cells
from the runs named in items 10 and 11). Every verdict and σ below was compared by script with the row's cell on
the final board (the table "The row's cells on the final board" above) and is the board's.

1. **The Bell tests kill the model as a theory of matter.** P1 with P4 makes it a local hidden-variable
   theory, and it answers with the most locality allows. `quantum/bell-chsh`: FAIL, 29.8σ (five
   experiments; most of it from Innsbruck 1998, with the loophole-free cases 1.3 to 3.5σ above the
   bound each with that eval's errors). `quantum/bell-human-choices`: FAIL, 65σ.
   `quantum/bell-nist-published` and `bell-nist-raw`: FAIL, 5.4σ each. `quantum/bell-munich-raw`:
   TENSION, 4.1σ. `quantum/ghz-mermin`: FAIL, 101σ. `quantum/leggett-inequality`: TENSION, 3.2σ
   (the ledger expected FAIL). `quantum/bell-innsbruck-raw` (added to the board after the row's builder finished; answered by the
   same cell, run at 20:58 PST): FAIL, 32.4σ. These cells are the row `local-hidden-variables`' cells; the failure is
   this model's because its first postulate is a classical medium. The known repair is to presuppose
   quantum mechanics (the medium as a quantum liquid, Volovik). It was not made: it would turn every
   quantum cell into the status quo's by assumption and add nothing that is this model's.
2. **A flow without spin fails the magnetic experiments.** `quantum/stern-gerlach`: FAIL, 737σ,
   closeness −16.1% (one beam predicted for silver, two seen). `quantum/zeeman-lande-g` (not counted): FAIL, 5.7 × 10⁵σ (g = 1 or 0 where 1.5 and other
   values are measured to six digits). `electromagnetism/barnett`: FAIL, 14.7σ (g′ = 1 where about 2
   is measured).
3. **Every atomic cell fails strictly.** `atomic/hydrogen-levels` (counted): closeness 46.6%, Bohr's.
   The fine-structure and Lamb-shift intervals are answered as zero and score below the floor
   (−17.5%, −16.6%; both FAIL, not counted). `atomic/hydrogenlike-ionization` (not counted): FAIL, closeness
   41.8%. Two-electron atoms are declined, and so are sodium's valence levels.
4. **Most of what the model says is another row's answer**: 31 of its 38 answers on counted evals are
   identical to the status quo's (final board); 66% of the code that ran is in borrowed files and the other
   34% is own lines declared as another row's physics; no line of its own code ran for two packs (shared
   bytes 0; `modules/inflation.py` is imported by the cosmology and the gravity modules, but the one gravity
   eval that reaches it asks about strengths above the scalar's 1/3, for which its lines do not run). Of
   the remaining seven answers, six are failures (five where the
   status quo passes, which the board counts as worse: two Bell evals, the four-photon eval, Stern–Gerlach
   and the gyromagnetic factor; and the hydrogen levels, where both fail) and one is Starobinsky's tilt
   (a firm pass that the board counts as borrowed: the cell is declared `same_physics_as:
   starobinsky-inflation`).
5. **Galaxies are unexplained.** The model declines rotation curves, the acceleration relation,
   Tully–Fisher and galaxy–galaxy lensing. It asserts a dark component 5.25 times the visible matter
   and cannot compute where it sits. On `galaxies/wide-binaries` (not counted; two analyses of one
   catalogue that disagree by 7σ) it answers Newton's attraction, which agrees with Banik et al. and
   not with Chae: FAIL, 6.9σ on the board, the status quo's cell to the digit; the response law of version 0.4 would have answered above 1.
6. **It inherits the Hubble tension** with the ΛCDM background (`cosmology/shoes-distance-ladder`:
   TENSION, 3.9σ, identical to the status quo's).
7. **The primordial tilt passes, more weakly than before, and the change was made with the data in
   view.** Versions 0.3 and 0.4 typed N = 55 ± 5 and scored 0.9650 ± 0.0031 against the measured
   0.9649 ± 0.0042. Version 0.5 computes N from the measured amplitude between two bounds on reheating
   and answers 0.9595 ± 0.0060 (PASS, 0.8σ over the two cases; the tilt alone is 1.3σ low). The low end
   of the bracket (0.9527) would be 2.9σ low. A first form of the computation used the slow-roll
   relation between N and the field and gave 0.9606; a check against the exact solution
   ([derivations/09](derivations/09_efolds_check.py)) showed that the approximation put the tilt 0.001
   too high, in the direction of the measurement, and the module now integrates the exact solution. The eval is listed as `changed_after_data`: the answer
   moved away from the measurement, but the person who changed it knew the measurement. The model
   cannot narrow the bracket because the decay of the breathing mode depends on which matter fields
   exist, and it has no particle content.
8. **`quantum/double-slit-electrons`** (not counted): TENSION, 1.8σ, the same answer as the status quo's
   (0.886 d/a = 4.96 against a figure reading of 3.97 ± 0.5). The ledger expected PASS.
9. **Two ledger entries were wrong before any eval was opened and were corrected after review**: the
   photoelectric slope and the Compton shift were first listed as answered; both need the charge
   coupling that went with P9, and are declined.
10. **Failures taken on the quantum pack after review: light that is a wave divides at every beam
    splitter.** The ledger said at 19:44, under `quantum/delayed-choice`, that a classical wave "gives
    coincidences between the two outputs where single photons give none" and that "an anticorrelation
    parameter below 1 for single photons kills P4 as written". Two evals added later ask exactly that, and
    the row had no cell on either while it kept its PASS on delayed choice (the reviewer's finding F5).
    The cells were added by a second builder, ledger entry first (commit 76a713a), with the bounds of the
    row `classical-wave-light`, borrowed; run of 2026-12-15 at 20:55 PST, these two evals only:
    - `quantum/photon-antibunching` (shown, not counted): **FAIL, 9340σ**, closeness 0.8%. Answered 1.021
      and 1.008 for the zero-delay coincidence fraction; 0.0214 ± 0.0001 and 0.0233 ± 0.0007 are measured.
    - `quantum/hom-quantum-dot` (shown, not counted): **FAIL, 389σ** (388.7), closeness 2.2%. Answered
      0.504 for the zero-delay fraction and 1.004 for the peaks one period away; 0.0364 ± 0.0012 and
      0.767 ± 0.006 are measured.

    Both verdicts are the ledger's. The PASS on `quantum/delayed-choice` stands, and is worth what it
    says: that eval asks for the visibility and gives the anticorrelation of single photons as an input;
    the input is what these two evals measure and what this model cannot produce. The failure is
    `classical-wave-light`'s, to the digit; it is this model's because P4 makes light a wave of a
    classical medium. One assumption comes with the borrow and is not in P1–P8: that a detector responds
    to the intensity that falls on it (the model has no account of charge, so none of a detector).
11. **Six more cells the row was silent on, answered after a second batch of late ledger entries** (commit
    bf55103 first; run of 2026-12-15 at 21:07 PST, these evals only); **two of the six were declined again
    thirteen minutes later**, so four stand on the final board. None is a result of the medium.
    - `cosmology/tolman-surface-brightness` (not counted): **FAIL, 70.1σ**, closeness −5.9%. The exponent 4 of
      any metric expansion, the status quo's cell (identical answer and χ²), borrowed. The two published
      analyses disagree with each other and neither is corrected for the evolution of galaxies.
    - `atomic/muonic-lamb-shift` (not counted): **FAIL, 6415σ**, closeness 16.4%. Answered zero, as the
      hydrogen Lamb-shift cell is: a level of the flow depends on n alone. The status quo is in TENSION at
      4.6σ here. The row had refused this eval at pack level while answering the same question for hydrogen.
    - `electromagnetism/fizeau-drag`: PASS, 0.6σ. `electromagnetism/sagnac-earth-rotation`: PASS, 1.3σ. Both
      are the status quo's answers, borrowed (identical answers and χ²), which the ledger of 19:44 expected and
      had tied to the borrowed modules having the observables; the status quo has them now. They are passes
      of special relativity's kinematics and add nothing that is this model's; the board counts both as borrowed.
    - `mechanics/hist-kepler-third-law` and `mechanics/hist-moon-test`: **ABSTAIN on the final board.** At 21:07
      both were borrowed from the status quo's Newtonian-limit module and passed (0.0σ and 0.1σ, identical to
      it). At 21:20 PST they were declined again on review (commit 0f11f86; [LEDGER.md](LEDGER.md), "Withdrawn
      on review"): no other row built on borrowed general relativity was given these cells, the fork had been
      made to decline them an hour earlier, and the mechanics pack became a counted pack that evening, so the
      borrow would have shown this row passing Newton's age where other rows that contain general relativity
      show nothing. The rule is one for every such row: the added gravity tests (graviton mass, short-range
      law, the solar-system quadrupole, wide binaries) are answered by all of them; Kepler and the Moon by
      none. They are not passes of this row.

    Left refused in the same modules of the status quo: Kaufmann's experiment and the neutrality of matter
    (the charge coupling went with P9), the measured G and the Earth's density (G is consumed).

## What remains to be tuned, and what is invoked

Four declared parameters and 83 knob bits on the final board: 57 of the row's own, as listed here, and 26.6 bits
that the board charges for the literals of the borrowed files (`borrowed_bits` in the row's metadata). The 57: Ω_m and H₀ (fitted, ΛCDM's, 23 bits), N_eff (a Standard-Model
number the borrowed cosmology module needs, 13 bits), the measured amplitude of the primordial
fluctuations (7 bits), and two coefficients of the calculation (the 16 of slow roll and the 11 of the
neutrino temperature, 13 bits). No charged choice and no typed choice is left; the two fitted numbers
are the only ones an eval on this board informed. The manifest's `invokes` lists what
the model needs that has not been observed directly: the equilibrium tension (dark energy, 0.705 of the
cosmic energy), the cold excitation (dark matter, 0.248), the breathing mode (an inflaton), and the
medium itself; together the dark sector is 0.95, the same share as ΛCDM's. Its `stances`: signals
faster than light forbidden; four dimensions; entanglement by local hidden variables (killed, item 1);
deterministic; dark matter is the medium's excitation; singularities present as in general relativity;
gravity is classical, so two masses that interact only through gravity do not become entangled
(LEDGER.md, prediction 2: the one statement of this row that differs from what most of the field
expects and that no experiment has yet decided).

## What it would take to do better (a roadmap, not a claim)

Each item names the postulate that blocks, the known way round it, what that way costs, and the
measurement that would decide. None of it is implemented.

1. **Matter.** A classical medium in four dimensions is local, and the Bell tests exclude that. The ways
   round are known and each gives up a postulate: (a) presuppose quantum mechanics for the medium itself
   (Volovik's quantum liquid): P1's "classical" goes, every quantum cell becomes the status quo's by
   assumption, and the medium explains none of it; (b) let the flow of P8 live in configuration space,
   which is Bohm's theory (rows [`pilot-wave`](../pilot-wave/) and
   [`quantum-hydrodynamics`](../quantum-hydrodynamics/)): then the "medium" of matter is not in
   space-time and P1's "one medium" goes; (c) give up the freedom of the settings
   ([`superdeterminism`](../superdeterminism/)). No experiment on this board separates (a), (b) and (c)
   from each other; the one open experiment on which this row's present form differs from (a) is
   gravity-mediated entanglement (LEDGER.md, prediction 2).
2. **Spin.** A scalar flow has none. A medium whose excitations are spinors needs an order parameter
   with internal structure (as in ³He-A), which is a different medium from P1's.
3. **Galaxies.** A fluid acting through gravity alone cannot tie rotation curves to the visible mass
   (derivations/08). The ways round: a medium with a reference configuration, whose strain remembers
   the displaced mass (Verlinde; elastic space-time): P2 goes, and with it the argument that gives
   Einstein's equations and no rest frame; or a second field, a unit time-like vector, with a free
   function chosen to give the law (Skordis and Złośnik 2021, whose scalar is dust-like in cosmology by
   the same mechanism as P5): one more field and one function more than this model has. Deciding
   measurements that are not on this board: wide binary stars (Newtonian here; Banik et al.,
   arXiv:2311.03436, in the upload folder, report exactly that against the law version 0.4 used), the
   Tully–Fisher zero point at redshift 1 to 2, and the mass profiles of clusters.
4. **The two fitted numbers.** Nothing in the medium fixes how much of it is excitation and how much is
   tension. A model that did would predict Ω_m; none on this board does.

## Changelog

**0.5 (2026-12-15, third session).** Removal, one commit per step, with a ledger of predictions
committed before the new evals were read. The table at the top of this file has the totals;
[docs/REMOVALS.md](docs/REMOVALS.md) has each step.

The bits and counts in this table are those of the boards of that evening as they stood at each step (the earlier
measure of length; 75 counted evals at the end). They were not recomputed by the final board's measure, by which
0.4 is 122.6 kbit and 0.5 is 112.3 kbit (the table at the top).

| step | description (bits) | knob bits | firm passes | own-code firm passes | answers (counted) |
|---|---|---|---|---|---|
| 0.4 as found | 74,756 | 220 | 27 | 0 | 38 |
| P11 (liquid drop) and the borrowed thermodynamics removed | 62,485 | 100 | 27 | 0 | 34 |
| P9, P10, the Dirac form of P8 removed | 40,370 | 80 | 26 (an eval was uncounted by a reviewer) | 0 | 31 |
| P6 (the galaxy law) removed after the one-medium attempt | 33,663 | 53 | 26 | 0 | 29 |
| the quantum pack answered by the ledger (borrows Bell's local models) | 43,471 | 53 | 26 | 0 | 34 |
| supernova time dilation and the Shapiro delay of GW170817 answered | 43,871 | 53 | 27 | 0 | 35 |
| the typed N = 55 ± 5 replaced by a computed bracket (3,300 bits of own code, one measured input) | 47,171 | 57 | 27 | 0 | 35 |
| graviton mass, wide binaries (borrowed) and the short-range law (own) answered; final run, on a board whose counted set had changed | 49,043 | 57 | 25 | 0 | 33 |
| the count of e-folds taken from the exact homogeneous solution instead of the slow-roll formula (the tilt moves from 0.9606 to 0.9595) | 51,979 | 57 | 25 | 0 | 33 |

Cells lost, all told: four counted nuclear cells and two counted two-electron cells (strict FAILs), two
counted galaxy cells (marginal passes, one of them in-sample), and twelve uncounted cells. Cells
gained: eleven quantum-pack cells and one electromagnetism cell, of which eleven fail or are in tension
(ten as the ledger said they would; the double slit was expected to pass and is in tension, as the
status quo is) and one passes with the status quo's answer; two passes, in cosmology and dynamics, that are the
status quo's statements; and three cells on evals added late in the evening (the graviton mass and the
short-range law pass; the wide binaries agree with one of two analyses that contradict each other).

**0.4 (2026-12-15, second session).** P8 revised to Dirac's equation; P9 (Bethe–Welton), P10 (two
electrons) and P11 (liquid drop) added, all postulated or borrowed; after review the atomic cells were
marked as the status quo's physics at lower order. Unified closeness 63% to 77%, knob bits 76 to 220, no
new firm pass; the fixture `_patchwork` landed at 76% with 252. All of it was removed in 0.5.

**0.3.** P7 (R² term, primordial tilt), P8 in its non-relativistic form; see
[journal/0004](../../journal/0004-a-continuum-model-by-invalidation.md).

**0.5, late cells (2026-12-15, 20:55 PST, by a second builder after the final review).** Reviewer's finding
F5: the ledger's delayed-choice entry predicts a failure on anticorrelation, and two evals that test it had
no cell. LEDGER.md gained a late entry first (commit 76a713a); then `photon.zero_delay_coincidences` and
`photon.pulse_train_interference` were borrowed from `classical-wave-light`: FAIL at 9340σ and FAIL at
389σ, as expected. The refusals that read "observable not implemented by this theory" on the board got the
ledger's reasons (`modules/out_of_scope.py`, `observables.d/out_of_scope.yaml`); no answer changed.

**0.5, late cells, second batch (2026-12-15, 21:07 PST, the same second builder, on the lead's instruction).**
Ledger entry first (commit bf55103), then six cells the row had been silent on: Fizeau, Sagnac, Kepler's third
law and the Moon test borrowed from the status quo (PASS, identical to it, as the 19:44 ledger expected);
Tolman's test borrowed from the status quo (FAIL at 70.1σ, identical to it); the muonic Lamb shift answered
zero by `modules/atomic.py` (FAIL at 6415σ). Their six refusals were removed from `modules/out_of_scope.py`.

**0.5, two of the six withdrawn (2026-12-15, 21:20 PST, by the lead on the reviewer's finding E1; commit 0f11f86).**
Kepler's third law and the Moon test are declined again, with the reason on the board ([LEDGER.md](LEDGER.md),
"Withdrawn on review"). Fizeau, Sagnac, Tolman and the muonic Lamb shift stand. The two are ABSTAIN on the final
board and are not passes of this row.

**0.5, documentation brought to the final board (2026-12-15, 22:15 PST, by a third hand; no answer changed).**
The table at the top, the counts in the text, item 4 and the verdicts of "Known failures and gaps" are those of
the final board (`derivations/readme_numbers.py` prints them); every place that called Kepler's third law and the
Moon test passes says what the ledger says now; the five observables of evals added late in the evening (three of
sodium, alpha-decay half-lives, nuclear magnetic moments) are declined in `modules/out_of_scope.py` with the
reason of their pack instead of "observable not implemented by this theory".

## References

For P8: E. Madelung, Z. Phys. 40, 322 (1927); T. C. Wallstrom (1994) on the quantization condition
being an extra postulate of the hydrodynamic form (named in the reviewer's finding; the paper is not on
this machine and its reference is not given here from memory). For locality: Bell 1964, Clauser and
Horne 1974, Leggett 2003 and Gröblacher et al. 2007, as cited with their equations in the rows
[`local-hidden-variables`](../local-hidden-variables/) and
[`leggett-nonlocal-realism`](../leggett-nonlocal-realism/), whose models and bound this row uses. For the one-medium attempt: L. Berezhiani
and J. Khoury, arXiv:1507.01019 (Eqs. 23–27 and 109–113; in the upload folder); T. Mistele, S. McGaugh
and S. Hossenfelder, arXiv:2303.08560 (superfluid dark matter against weak lensing; in the upload
folder); C. Skordis and T. Złośnik, arXiv:2007.00082 (a relativistic theory with a dust-like scalar and
a vector field that does both, with a free function; in the upload folder, not implemented here).

For P1–P7:


- D. Lovelock, J. Math. Phys. 12, 498 (1971); 13, 874 (1972).
- W. Noll, Arch. Rational Mech. Anal. 2, 197 (1958) (material symmetry; fluids).
- M. O. Katanaev and I. V. Volovich, Ann. Phys. 216, 1 (1992) (defects in solids as geometry).
- T. G. Tenev and M. F. Horstemeyer, Int. J. Mod. Phys. D 27, 1850083 (2018) (general relativity as solid mechanics).
- R. J. Scherrer, Phys. Rev. Lett. 93, 011301 (2004) (one kinetic fluid as dark matter and dark energy).
- L. Berezhiani and J. Khoury, Phys. Rev. D 92, 103510 (2015) (superfluid dark matter; phonon force).
- M. Milgrom, Astrophys. J. 698, 1630 (2009) (scale invariance of the low-acceleration limit).
- S. McGaugh, F. Lelli and J. Schombert, Phys. Rev. Lett. 117, 201101 (2016) (the fitting function used in P6).
- A. Jenkins, arXiv:0904.0453 (constraints on emergent gravity); G. E. Volovik, arXiv:gr-qc/0005091; C. Barceló, S. Liberati and M. Visser, arXiv:gr-qc/0505065; A. J. S. Hamilton and J. P. Lisle, arXiv:gr-qc/0411060.
