# evals/matter — ordinary matter in bulk

Every other pack asks about fundamental physics. This one asks about a kettle and a jar of oil: matter
in bulk, where the working theory is classical thermodynamics and the mechanics of continua, and where
general relativity and the Standard Model have, in practice, nothing to say. A theory that claims to be
a theory of everything is asked the same questions as everyone else and is drawn as out of scope if it
has no answer.

| eval | observable | data | cases | counted |
|---|---|---|---|---|
| [glass-maxwell-loss-peak](glass-maxwell-loss-peak/README.md) | `viscoelastic.shear_loss_peak` | measured shear spectra of four glass-forming liquids (Roskilde, 2012 and 2021) | 4 liquids, 42 temperatures (+2 off-grid) | **yes** |
| [water-clausius-clapeyron](water-clausius-clapeyron/README.md) | `phase.coexistence_slope` | NIST WebBook, water on the saturation line, 278 K to 638 K | 37 (+4) | no |
| [water-sound-speed](water-sound-speed/README.md) | `fluid.sound_speed` | NIST WebBook, water at 0.1 MPa, liquid and steam, 290 K to 590 K | 30 (+4) | no |

The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md).

## Why two of the three are not counted

The NIST WebBook tables of water are not measurements. They are computed from one fitted free energy
(the IAPWS-95 formulation), so every thermodynamic identity holds in them by construction. The two
water evals put exact identities to such a table. The data cannot disagree with thermodynamics there,
and counting them would hand the status quo a free pack and lower every other theory's average for a
test that tests nothing about nature. They are marked `counts: false`: shown on the board, not summed.

They are kept because they do test two things. A theory either contains this piece of thermodynamics
or it does not. And an approximate rival is graded against a consistent description of a real
substance: Newton's isothermal sound fails the sound eval by 13 % in steam and by a factor of 150 in
the liquid. They become counted evals when their targets are raw measurements; each README says which.

## The counted eval

The glass eval uses measured numbers. It asks where the shear loss peak of a viscous liquid lies,
given the liquid's viscosity over its instantaneous shear modulus. The only answer continuum
mechanics has without a fitted spectrum is Maxwell's one-relaxation-time model, and the measurements
disagree with it by up to 50 %. No error bars are published for these quantities, so the error model
is ours and the verdict depends on it; the README gives the sensitivity.

## Standings (2026-12-15)

| | glass loss peak (counted) | Clausius-Clapeyron | sound speed |
|---|---|---|---|
| status-quo | TENSION, χ²/dof 3.2, closeness 82 % (Maxwell's model, flagged approximate) | PASS, 0.94 | PASS, 0.82 |
| thermodynamics (borrows the status quo's module) | the same | the same | the same |
| newton-sound (historical) | out of scope | out of scope | FAIL, closeness 20 % |
| every other theory in the repository | out of scope | out of scope | out of scope |

## Known weaknesses of the pack

- One counted eval, four liquids, one laboratory, and an error model that is not published.
- The two water evals cannot fail thermodynamics (see above).
- Nothing here tests transport (viscosity, heat conduction), surfaces, solids or cavitation, although
  the tables carry viscosity, thermal conductivity and surface tension and the uploads hold cavitation
  theses. Those need a status-quo theory that predicts them from something, and for water it does not.
