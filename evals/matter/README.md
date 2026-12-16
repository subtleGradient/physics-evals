# evals/matter — ordinary matter in bulk (a preview: shown, not counted)

**Status.** All three evals of this pack are marked `counts: false`. The pack is drawn on the board and
moves no total and no theory's unified closeness. It becomes a counted pack when it holds evals on
measured data with error models that were not set by someone who had seen the answer; the last section
says which data that takes.

Every other pack asks about fundamental physics. This one asks about a kettle and a jar of oil: matter
in bulk, where the working theory is classical thermodynamics and the mechanics of continua, and where
general relativity and the Standard Model have, in practice, nothing to say. A theory that claims to be
a theory of everything is asked the same questions as everyone else and is drawn as out of scope if it
has no answer.

| eval | observable | data | cases | counted |
|---|---|---|---|---|
| [glass-maxwell-loss-peak](glass-maxwell-loss-peak/README.md) | `viscoelastic.shear_loss_peak` | measured shear spectra of four glass-forming liquids (Roskilde, 2012 and 2021) | 4 liquids, 42 temperatures (+2 off-grid) | no (measured; error model set after seeing the data) |
| [water-clausius-clapeyron](water-clausius-clapeyron/README.md) | `phase.coexistence_slope` | NIST WebBook, water on the saturation line, 278 K to 638 K | 37 (+4) | no (table obeys the identity by construction) |
| [water-sound-speed](water-sound-speed/README.md) | `fluid.sound_speed` | NIST WebBook, water at 0.1 MPa, liquid and steam, 290 K to 590 K | 30 (+4) | no (the same) |
| [bec-vortex-dipole](bec-vortex-dipole/README.md) | `superfluid.vortex_dipole` | a vortex pair in a trapped condensate of rubidium-87: where it stands still and how fast it oscillates (Middelkamp et al. 2011, arXiv:1104.0092; Freilich et al. 2010) | 1 case, 2 numbers | no (measured, with the published errors; not summed while the pack is a preview: its `counts_note`) |

The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md).

## Why the two water evals are not counted

The NIST WebBook tables of water are not measurements. They are computed from one fitted free energy
(the IAPWS-95 formulation), so every thermodynamic identity holds in them by construction. The two
water evals put exact identities to such a table. The data cannot disagree with thermodynamics there,
and counting them would hand the status quo a free pack and lower every other theory's average for a
test that tests nothing about nature. They are marked `counts: false`: shown on the board, not summed.

They are kept because they do test two things. A theory either contains this piece of thermodynamics
or it does not. And an approximate rival is graded against a consistent description of a real
substance: Newton's isothermal sound fails the sound eval by 13 % in steam and by a factor of 150 in
the liquid. They become counted evals when their targets are raw measurements; each README says which.

## Why the glass eval is not counted yet

The glass eval uses measured numbers. It asks where the shear loss peak of a viscous liquid lies,
given the liquid's viscosity over its instantaneous shear modulus. The only answer continuum
mechanics has without a fitted spectrum is Maxwell's one-relaxation-time model, and the measurements
disagree with it by up to 50 %. No error bars are published for these quantities, so the error model
is ours, it was fixed after the measured ratios had been seen, and the verdict depends on it (the
README gives the sensitivity). One such eval of 42 numbers would also be the whole pack, and a pack
weighs as much as any other in a theory's average. So it is shown and not summed for this round.

## Standings (2026-12-15)

| | glass loss peak | Clausius-Clapeyron | sound speed |
|---|---|---|---|
| status-quo | TENSION, χ²/dof 3.2, closeness 82 % (Maxwell's model, flagged approximate) | PASS, 0.94 | PASS, 0.82 |
| thermodynamics (borrows the status quo's module) | the same | the same | the same |
| newton-sound (historical) | out of scope | out of scope | FAIL, closeness 20 % |
| every other theory in the repository | out of scope | out of scope | out of scope |

## Known weaknesses of the pack

- One eval on measured data, four liquids, one laboratory, and an error model that is not published.
- The two water evals cannot fail thermodynamics (see above).
- Nothing here tests transport (viscosity, heat conduction), surfaces, solids or cavitation, although
  the tables carry viscosity, thermal conductivity and surface tension and the uploads hold cavitation
  theses. Those need a status-quo theory that predicts them from something, and for water it does not.

## What data would make this a counted pack

Nothing below is on this machine.

- **Water, vapour pressure against calorimetry.** Measured saturation pressures and, from a separate
  experiment, calorimetric heats of vaporization and the saturated volumes, with their published
  uncertainties (the NBS work of Osborne, Stimson and Ginnings is the classic set; the primary data
  selected for IAPWS-95 are listed in Wagner and Pruss 2002). Then Clausius-Clapeyron is a test of
  the second law against two independent experiments.
- **Water, sound against calorimetry and density.** Measured sound speeds in liquid water and in
  steam, measured p-ρ-T along isobars or isotherms, and measured heat capacities, each from its own
  apparatus. Any archive of primary thermophysical measurements with uncertainties would do (NIST's
  ThermoML archive is one), for water or for simpler fluids such as argon and nitrogen.
- **Glass-forming liquids, error bars.** The uncertainties of the loss-peak positions and of η/G∞ in
  the two Roskilde papers used here, or the authors' word on them; and the viscosity measured
  independently (a rheometer), so that the input and the target do not come from one spectrum.
- **Glass-forming liquids, G∞(T) as numbers** on the samples whose relaxation times are tabulated,
  which would allow the harder question of the temperature dependence of the relaxation time
  (the shoving model and its rivals) to be asked.
- **Anything measured about ordinary solids and flows:** elastic constants against sound speeds in
  crystals, pipe-flow friction factors against Reynolds number, critical exponents of fluids. Each
  has a status-quo prediction that can fail and rivals that do.

## A historical eval added in the third session (shown, not counted)

[brownian-ne-fletcher-1911](brownian-ne-fletcher-1911/README.md) (`brownian.avogadro_times_charge`, year 1911, sectors
thermal and electromagnetism): Avogadro's number times the elementary charge from the Brownian movement of nine charged
oil drops in air, against the value from electrolysis. It is measured data (Fletcher 1911, as tabulated by Millikan), its
error is the standard error of the nine published values, and it was committed before any theory was run on it. It is
shown and not counted (`counts: false`): the per-drop values were reduced with the law under test, and the status quo's
prediction is its input. The statement at the top of this file about the pack as a whole therefore still holds.
