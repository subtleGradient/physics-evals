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

## Optical constants as measured, added in the third session (four evals; shown, not counted)

From the refractiveindex.info database in the owner's uploads, using only values its files mark as tabulated
measurements (never a fitted formula as a target). All four were committed with their error models before any
theory was run. **None is counted**, by the independent reviewer's ruling: no file prints an uncertainty, the papers
are not on this machine, the error models are this repository's (one unit of the last printed digit; scatter about
a smooth curve; the ratio of two laboratories where their tables overlap), and the data themselves show the
allowance for the gas scale to be too tight (Koch's krypton table sits 0.3 to 0.5 % above two other laboratories'
formulas; 0.12 % was allowed). So the statement at the top of this file still holds.

| eval | observable | data | numbers | what it asks |
|---|---|---|---|---|
| [helium-refractivity-1976](helium-refractivity-1976/README.md) | `gas.refractivity` | Smith, Huber and Parkinson 1976, helium at 0.168 to 0.288 µm | 25, one case | n − 1 of helium gas from the atom (two electrons, Z = 2) and the number density: quantum mechanics and electromagnetism in one calculation |
| [noble-liquids-clausius-mossotti-1969](noble-liquids-clausius-mossotti-1969/README.md) | `dielectric.liquid_index_from_gas` | Sinnock and Smith 1969 (liquid Ar, Kr, Xe); gas tables of Larsén 1934 and Koch 1949; densities from reference equations of state | 117, three cases | the index of the liquid from the refractivity of the gas and the two densities |
| [noble-condensed-dispersion-1969](noble-condensed-dispersion-1969/README.md) | `dielectric.condensed_dispersion_from_gas` | the same paper, liquids and solids | 291, six cases | the dispersion of the liquid or solid from that of the gas, no density used |
| [gas-dispersion-vacuum-uv-1976](gas-dispersion-vacuum-uv-1976/README.md) | `gas.refractivity_extrapolation` | Smith et al. 1976 (Kr, H₂) below 0.23 µm; Koch 1949 and 1913 above | 56, two cases | n − 1 in the vacuum ultraviolet from the table at longer wavelengths |

What they are good for now is a **ranking by closeness, not by verdict** (under these errors almost every row FAILs).
Numbers of the run of 2026-12-16 04:52 UTC, with probes; the deviation is (predicted − measured)/(n − 1), case by case:

| row | helium | liquids from the gas | condensed dispersion | vacuum UV |
|---|---|---|---|---|
| status-quo (atom computed here; Lorentz–Lorenz with the atom unchanged; two fitted resonances) | TENSION, χ²/dof 2.94, −0.19 % to +0.16 % across the range | closeness 79.7 %: Ar +1.1 %, Kr −0.5 %, Xe −0.4 % | 86.5 % | 84.0 %: Kr −0.74 % at 0.164 µm, H₂ −0.26 % |
| gladstone-dale-1863 (n − 1 ∝ density) | – | 38.1 %: −3.8 %, −6.9 %, −9.1 % | 88.2 % | – |
| newton-emission-refraction (n² − 1 ∝ density) | – | 22.0 %: −12.7 %, −17.2 %, −21.2 % | 78.0 % | – |
| cauchy-dispersion-1836 (A + B/λ²) | – | – | – | 52.5 %: Kr −7.6 %, H₂ −5.1 % at the short end |
| non-dispersive-ether (one index for all colours) | declines | declines | 54.2 % | 31.1 %: −24 %, −21 % |
| independent-electron-atom (helium without the electrons' repulsion) | FAIL, closeness 12.2 %: −61 % | – | – | – |

Two things the table shows that were not assumed. The Lorentz–Lorenz relation carries the refractivity of a gas to
its liquid, across a factor of 500 to 800 in density, to about one per cent, where the two older rules miss by 4 to
21 per cent. And for the *shape* of the dispersion in the condensed phase the same relation is not the best of the
three: it overshoots the blue end (the atom does not keep its gas-phase resonances when condensed), and the
empirical Gladstone–Dale rule comes closer in four of six cases.

Not built, because the database does not hold the measurements: the Drude model against a measured DC
conductivity, Fresnel reflectance against a measured reflectance, and Kramers–Kronig consistency of independently
measured n and k. See [docs/session3/pk-optics2.md](../../docs/session3/pk-optics2.md).
