# evals/matter — ordinary matter in bulk (a preview: shown, not counted)

**Status.** The pack holds eight evals. Two are counted, the triboelectric ones (measured charges with
published standard deviations); the other six are marked `counts: false`, each for the reason in the last
column of the table. A pack enters the means with three counted evals, so the pack is still a preview: it
is drawn on the board and moves no total and no theory's unified closeness. It becomes a counted pack with
one more eval on measured data whose error model was not set by someone who had seen the answer; the last
section says which data that takes. (`bec-vortex-dipole` has two measured numbers with published errors
and is held back by its own note only because the pack was a preview when it was written; whether it now
counts, which would bring the pack into the means, is a decision for the integration and was not taken
here.) The standings table below covers all eight evals.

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
| [kramers-kronig](kramers-kronig/README.md) | `optics.index_from_absorption` | n and k of eleven metals and eight semiconductors (Johnson and Christy; Aspnes and Studna), as tabulated in a database | 19 materials, 649 values (+2) | no (the tables carry no uncertainties; the error model is the eval author's) |
| [drude-metals](drude-metals/README.md) | `optics.metal_index_extrapolation` | n and k of ten metals from the far infrared to the visible (Ordal et al. compilations) | 30 (ten metals, three bands; 726 values) (+1) | no (compiled tables without published errors; the error model is the eval author's) |
| [triboelectric-series](triboelectric-series/README.md) | `triboelectric.charge_density` | Zou et al. 2020: charge left on 27 inorganic solids by contact with liquid mercury, standard deviations published | 27 (+2), 30 % held out | **yes** (the answer of `work-function-rule` was known: its cell is `selected`) |
| [triboelectric-polymers](triboelectric-polymers/README.md) | `triboelectric.charge_density` | Zou et al. 2019: charge left on 50 polymers, rubbers and other everyday sheets by contact with liquid mercury, standard deviations published | 50 (+3) | **yes** |
| [bec-vortex-dipole](bec-vortex-dipole/README.md) | `superfluid.vortex_dipole` | Middelkamp et al. 2011, Freilich et al. 2010: rest separation and oscillation frequency of a vortex dipole in a rubidium-87 condensate | 1 (+4) | no (two measured numbers with published errors; held back by its author until the pack has three such evals) |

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

## Standings (run of 2026-12-15, session 3)

Every eval of the pack, from the cells of the last run (`results/`; the board has the same numbers). Rows
that give the same answer share a line; a part of the status quo that borrows its module is named next to it.
Words in brackets are the flags the harness attaches. Every theory not named on a line is out of scope there
or declines. The status quo declines both triboelectric evals and `drude-metals` (it has no calculation of
contact charge and no model of a metal's interband absorption), so on the two counted evals of the pack the
only scored row is a rule of thumb, and it fails.

| eval | rows that answer | verdict, chi2/dof, closeness |
|---|---|---|
| glass-maxwell-loss-peak | `status-quo`, `thermodynamics` | TENSION, 3.16, 82 % (approximate) |
| water-clausius-clapeyron | `status-quo`, `thermodynamics` | PASS, 0.941, 99 % |
| water-sound-speed | `newton-sound` | FAIL, 7.2e+05, 20 % |
| water-sound-speed | `status-quo`, `thermodynamics` | PASS, 0.817, 99 % |
| kramers-kronig | `cauchy-dispersion` | FAIL, 73.4, 71 % |
| kramers-kronig | `linear-response-causality`, `status-quo` | PASS, 0.795, 98 % (approximate) |
| drude-metals | `drude-free-electron` | FAIL, 338, 60 % (approximate) |
| triboelectric-series | `work-function-rule` | FAIL, 3.2e+04, 33 % (in-sample, approximate, implied) |
| triboelectric-polymers | none (every row declines or is out of scope) | |
| bec-vortex-dipole | `quantum-hydrodynamics` | PASS, 4.23, 84 % |
| bec-vortex-dipole | `status-quo` | PASS, 4.23, 84 % (approximate) |

`bec-vortex-dipole` reads PASS at a χ²/dof of 4.2 because it has two numbers and its pass criterion is a
p-value above 0.0027 (here p = 0.014); its README calls the pass marginal.

## Known weaknesses of the pack

- Two counted evals, both from one laboratory's contact-charging method (Zou et al.); one more is needed
  before the pack enters the means. The glass eval has four liquids, one laboratory, and an error model
  that is not published.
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
