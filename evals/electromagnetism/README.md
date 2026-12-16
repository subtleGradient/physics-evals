# evals/electromagnetism — electricity, magnetism and light on the table top

The classic experiments, scored on the numbers their authors printed, with the year of the experiment as the
eval's year. Each eval was committed with its error model before any theory was run on it.

| eval | year | observable | data | cases | counted |
|---|---|---|---|---|---|
| [gyromagnetic-barnett-1915](gyromagnetic-barnett-1915/README.md) | 1915 | `magnetism.rotation_field` | Barnett, Phys. Rev. 6, 239: field equivalent to rotation, steel rod | 1 number | yes |
| [photoelectric-millikan-1916](photoelectric-millikan-1916/README.md) | 1916 | `photoelectric.stopping_potential_difference` | Millikan, Phys. Rev. 7, 355: slopes of stopping potential against frequency, sodium and lithium | 6 | yes |
| [fizeau-drag-1886](fizeau-drag-1886/README.md) | 1886 | `light.moving_medium_fringe_shift` | Michelson and Morley, Am. J. Sci. 31, 377: fringe shift in moving water, three series | 3 numbers, one case | yes |
| [stern-gerlach-1922](stern-gerlach-1922/README.md) | 1922 | `atomic_beam.magnetic_splitting` | Gerlach and Stern, Z. Phys. 9, 349 and 353: silver beam, number of beams and moment | 3 numbers, two cases | yes |
| [compton-shift-1923](compton-shift-1923/README.md) | 1923 | `scattering.scattered_wavelength` | Compton, Phys. Rev. 21, 483: Mo K-alpha at 90°, gamma rays at three angles | 4 numbers, two cases | yes |
| [cathode-rays-thomson-1897](cathode-rays-thomson-1897/README.md) | 1897 | `cathode_rays.mass_to_charge` | J. J. Thomson, Phil. Mag. 44, 293: m/e of cathode rays by two methods in three gases | 11 numbers, four cases | yes |
| [triboelectric-series-polymers](triboelectric-series-polymers/README.md) | 2019 | `contact.charge_density` | Zou et al., Nat. Commun. 10, 1427: charge density of 49 insulators against mercury | 49 (15 held out) | yes |
| [triboelectric-sign-inorganic](triboelectric-sign-inorganic/README.md) | 2020 | `contact.charge_sign` | Zou et al., Nat. Commun. 11, 2093: sign of the charge of 16 inorganic solids, given work functions | 16 | no (a sign with a scoring convention; same campaign as the polymers) |

Other helpers add evals to this pack; this table lists the ones built from the original table-top papers and the
triboelectric data. The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md).

## What the pack is for

Six of these experiments were decisive because a well-developed classical theory gave a definite, different
answer: charged molecules have a thousand times the mass-to-charge ratio Thomson found for cathode rays;
orbiting electrons give twice Barnett's field; a classical magnetic atom gives a broadened beam where Gerlach
and Stern found two; a wave without quanta gives no linear law of stopping
potential against frequency and no change of wavelength on scattering; an ether fully carried by water gives
more than twice the observed fringe shift, an ether not carried at all gives none. The rows
`crookes-radiant-matter`, `classical-orbital-magnetism`, `sommerfeld-space-quantization`, `classical-wave-light`,
`hertz-electrodynamics` and `fresnel-ether-drag` put
those answers on the board so that the evals can be seen to rank something.

The last, rubbing two things together, is the oldest experiment in electricity and the one nobody can
compute. The triboelectric series is measured to a few percent and no theory on the board turns the name of a
material into its place in the series. The polymer eval is counted, and every row is expected to be out of
scope on it; that dark column is the result.

## Honest limits

- **Every classic here was chosen knowing who wins.** The six historical evals were added knowing the textbook
  answer and knowing that the classical rival fails; the status quo's passes here show that its calculation is
  on the board and agrees, not that a prediction could have failed. By the board's rule `selected_for` names
  only rows other than the reference row whose pass was known: `fresnel-ether-drag` on the Fizeau eval.
- **Old papers print few errors.** Thomson, Barnett and Compton print none for the numbers scored (Gerlach and Stern give an "error limit"); the error models are
  ours, stated in each `eval.yaml` under `theory_laden` before any theory was run, and those evals use a
  chi-squared band as verdict. Millikan and Michelson and Morley state uncertainties, which are used.
- **One or a few numbers each.** None of the historical evals can be probed seriously; they are guarded by the
  answer scan and by reading the theories' sources.
- **Quantum theory and electromagnetism in one calculation is not a crossing of sectors** as the board counts
  them (both are "fields"). Nothing in this pack tells a unified theory from a stapled one.
- **Not built, and why.** Kaufmann's deflection of fast electrons (the data are in Planck's 1906 paper in the
  uploads, and they at first favoured the wrong theory): the question needs the field integrals of the
  apparatus. Millikan's oil drops: the elementary charge is an input of every theory here. Franck and Hertz
  (1914): one number, in a German scan; left for a later round.
  Michelson and Morley 1887: the table of fringe readings is in the uploads; reducing it to an anisotropy needs
  a fit of ours and the observable exists already in `evals/lorentz`; left for a later round.

## Evals from the history-of-physics books (added by another helper)

| eval | year | observable | data | cases | counted |
|---|---|---|---|---|---|
| [stellar-aberration-1729](stellar-aberration-1729/README.md) | 1729 | `light.annual_aberration` | Bradley's aberration (as in Lodge 1893) from Roemer's light-time (as in Newton's *Opticks*) | 1 number | yes |
| [hertz-wave-speed-air](hertz-wave-speed-air/README.md) | 1888 | `em.propagation_delay` | Hertz, *Electric Waves*, paper VII: the delay of electromagnetic action through 7.5 m of air, with his own bounds | 1 number | no (an exhibit: the printed speed rests on a period and a ratio that Hertz later disowned; it tests "not instantaneous" and nothing finer) |
| [blackbody-radiation-constants](blackbody-radiation-constants/README.md) | 1912 | `blackbody.radiation` | Planck, *The Theory of Heat Radiation*: total emission (Kurlbaum 1898, 1912; Westphal 1912) and spectral peak (Lummer and Pringsheim; Paschen) | 2 numbers | no (the error model of the peak was widened once after a first run, on review; both verdicts are in its README) |
| [inverse-square-cavendish-1773](inverse-square-cavendish-1773/README.md) | 1773 | `em.force_law_exponent` | Cavendish's globe and hemispheres: the exponent of the law of electric force differs from 2 by less than 1/50 | 1 number (null test) | no (superseded by the repetition of 1879; shown for its era) |
| [inverse-square-maxwell-1879](inverse-square-maxwell-1879/README.md) | 1879 | `em.force_law_exponent` | Maxwell's repetition with a quadrant electrometer: less than 1/21600 | 1 number (null test) | yes |
| [units-ratio-light-speed](units-ratio-light-speed/README.md) | 1869 | `em.light_speed_from_units_ratio` | Maxwell, *Treatise*, Art. 787: three electrical determinations of the ratio of the units against three optical determinations of the speed of light | 3 predictions, one case | yes |

The first ranks Maxwell's field against the action-at-a-distance electrodynamics of Weber and Neumann (row
`weber-action-at-a-distance`). The second needs heat, light and the quantum in one calculation
(`sectors: [thermal, quantum, electromagnetism]`) and ranks Planck's law above Wien's law of 1896 (row
`wien-1896`) and classical equipartition (row `rayleigh-jeans`). Neither moves a total; what each would need to be
counted is in its README. `units-ratio-light-speed` is Maxwell's own test of the electromagnetic theory of light; no rival
on the board gives a different number there, only no number.

The two inverse-square evals take the number of dimensions of space as their input: the status quo's zero is
Gauss's law in three dimensions, and a theory of space with another number has to answer for it.

`stellar-aberration-1729` is the oldest test of a light-carrying medium: an ether at rest passes it, an ether carried
along by the Earth fails it, and the Fizeau and Michelson-Morley experiments press from the other side.
