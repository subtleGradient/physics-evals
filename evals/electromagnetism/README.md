# evals/electromagnetism — charges, currents, fields and light as a wave

The classic experiments of electricity, magnetism and optics asked of every theory: what moving matter
does to light, what a magnet does to a current and to light, how the momentum of a fast electron grows,
what rotation does to a magnet. The working theory is Maxwell's and Lorentz's electrodynamics with special
relativity and, where magnetism needs it, the electron's spin; the status quo contains it. A theory of
everything is asked the same questions and is drawn as out of scope where it has no answer.

Two helpers add evals here (the classic experiments, and the experiments of the history books). Each eval
has one row in the table below; add rows at the end.

| eval | observable | data | cases | counted |
|---|---|---|---|---|
| [fizeau-drag](fizeau-drag/README.md) | `light.drag_coefficient` | Michelson and Morley's repetition of Fizeau's experiment, 1886 (three series, water) | 1 (3 values, common error) | yes |
| [hist-light-speed-from-units](hist-light-speed-from-units/README.md) | `light.speed_from_unit_ratio` | the table of Maxwell's *Treatise*, art. 787: three electrical determinations of the ratio of the units against three optical determinations of the velocity of light | 1 (3 values, full covariance) | yes; errors from the printed replicates (5 %); the answer was known (cells `selected`) |
| [barnett](barnett/README.md) | `magnet.gyromagnetic_g_factor` | Barnett 1915 (steel); Gd, Tb, Dy and FeCo granules from arXiv:2211.02241 | 5 (+5 unscored materials) | yes |
| [kaufmann-1906](kaufmann-1906/README.md) | `electron.speed_from_magnetic_rigidity` | Kaufmann's nine points for radium β rays as re-reduced by Planck (1906) | 1 (9 values) | no: a historical record; no published errors, and the data put the fastest rays above c |
| [hist-cathode-ray-rigidity](hist-cathode-ray-rigidity/README.md) | `cathode_rays.magnetic_rigidity` | J. J. Thomson 1897, first method: W/Q and Hρ of 26 runs in three tubes and three gases | 3 tubes, 26 values (in log10, common error per tube) | yes; errors from the scatter of the paper's four apparatus (a factor 1.7 in m/e); the answer was known (cells `selected`) |
| [hist-cathode-ray-crossed-fields](hist-cathode-ray-crossed-fields/README.md) | `cathode_rays.equal_deflexion_angle` | J. J. Thomson 1897, second method: F, H, l and the deflexion of 7 runs | 1 (7 values, in log10) | no (same paper as the row above; one apparatus with an uncorrected error of a factor two) |
| [sagnac-earth-rotation](sagnac-earth-rotation/README.md) | `light.sagnac_beat_frequency` | GINGERINO ring laser, mean beat over 70 days of 2019 (arXiv:2003.11819) | 1 | yes |
| [charge-neutrality](charge-neutrality/README.md) | `charge.net_charge_of_matter` | acoustic resonator filled with SF₆ (arXiv:1102.2766) | 1 (+3 unscored ions) | yes; a null test with the number of electrons as handle |
| [michelson-morley](michelson-morley/README.md) | `lorentz.light_speed_anisotropy` (the observable of the Lorentz pack) | Michelson and Morley 1887; Morley and Miller 1907: the authors' bounds on the fringe displacement | 2 | yes (three rows named under `selected_for`) |

The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md). Numbers typed or copied from
papers are in `data/classic-experiments/`, each with the string as printed, and are checked against the
sources by `python3 data/classic-experiments/check_typed_numbers.py`.

## Who is favoured by this pack existing

Maxwell-Lorentz electrodynamics with special relativity, and so the status quo: these are the experiments
that established it, chosen because rivals of their day gave other numbers. The rivals are on the board as
historical rows and are expected to fail where history says they failed. Where the historical data
favoured the theory now held to be wrong, the eval says so and is shown without being counted.

## Known weaknesses of the pack

- See each eval's README. Entries below are added by the eval's author.
- `hist-light-speed-from-units` has three numbers with errors of five per cent, and nobody fails it: it separates the theories that connect electricity to light from those that do not.
- The two `hist-cathode-ray-*` evals are tests to a factor of two, because Thomson's four apparatus of 1897 agree to a factor of two; their targets and errors are in decimal logarithms. They separate the electron from the ion by three orders of magnitude and nothing finer.
