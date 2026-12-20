# evals/electromagnetism — electricity, magnetism and light, 1729 to 2020

Fifteen evals. Twelve are classic experiments scored on the numbers their authors printed (six from the original
table-top papers of 1886 to 1923, six from the history-of-physics books in the owner's uploads), with the year
of the experiment as the eval's year; two are modern measurements of the triboelectric series. Each was committed
with its error model before any theory was run on it. The observables and their fields are in
[OBSERVABLES.md](OBSERVABLES.md).

In the table, "answered by" lists the rows that had an answer in `results/` on 2026-12-15 at 20:23 PST (runs without
probes), with the strict verdict; every other row is out of scope. The board is the current record. "The status quo
and its parts" means `status-quo` with those of `standard-model`, `maxwell-electrodynamics`, `general-relativity`,
`lambda-cdm` and `thermodynamics` that are named: they run the status quo's own code, so their passes are one
pass, not several. The last column is the famous wrong theory the eval calibrates: a row with a definite, different
answer that the eval has to fail for the eval to be worth anything.

| eval | year | scored data | numbers | counted | answered by | wrong theory it calibrates |
|---|---|---|---|---|---|---|
| [stellar-aberration-1729](stellar-aberration-1729/README.md) | 1729 | Bradley's aberration (as in Lodge 1893) from Roemer's light-time (as in Newton's *Opticks*) | 1 | yes | PASS: the status quo and its parts (standard-model, maxwell-electrodynamics, general-relativity, lambda-cdm), newton, fresnel-ether-drag, fluid4d, asymmetric-tensor-fork, asymmetric-tensor-fork-plus-gr, eng-astropy. FAIL: hertz-electrodynamics, descartes-vortex | an ether carried along by the Earth (`hertz-electrodynamics`); Descartes' instantaneous light (`descartes-vortex`) |
| [inverse-square-cavendish-1773](inverse-square-cavendish-1773/README.md) | 1773 | Cavendish's globe and hemispheres: the exponent of the law of electric force differs from 2 by less than 1/50 | 1 (null test) | no (superseded by the repetition of 1879; shown for its era) | PASS: the status quo and its parts (standard-model, maxwell-electrodynamics), asymmetric-tensor-fork, asymmetric-tensor-fork-plus-gr | none on the board: no row gives another exponent |
| [units-ratio-light-speed](units-ratio-light-speed/README.md) | 1869 | Maxwell, *Treatise*, Art. 787: three electrical determinations of the ratio of the units against three optical determinations of the speed of light | 3, one case | yes | PASS: the status quo and its parts (standard-model, maxwell-electrodynamics), asymmetric-tensor-fork, asymmetric-tensor-fork-plus-gr | none: no rival on the board gives a different number, only no number |
| [inverse-square-maxwell-1879](inverse-square-maxwell-1879/README.md) | 1879 | Maxwell's repetition of Cavendish with a quadrant electrometer: less than 1/21600 | 1 (null test) | yes | as for Cavendish 1773 | none on the board |
| [fizeau-drag-1886](fizeau-drag-1886/README.md) | 1886 | Michelson and Morley, Am. J. Sci. 31, 377: fringe shift in moving water, three series | 3, one case | yes | PASS: the status quo and its parts (standard-model, maxwell-electrodynamics, general-relativity, lambda-cdm), fresnel-ether-drag, fluid4d, asymmetric-tensor-fork, asymmetric-tensor-fork-plus-gr. FAIL: hertz-electrodynamics | an ether fully carried by the water (`hertz-electrodynamics`: more than twice the shift). `fresnel-ether-drag` passes, as it did in 1886 |
| [hertz-wave-speed-air](hertz-wave-speed-air/README.md) | 1888 | Hertz, *Electric Waves*, paper VII: the delay of electromagnetic action through 7.5 m of air, with his own bounds | 1 | no (an exhibit: the printed speed rests on a period and a ratio that Hertz later disowned; it tests "not instantaneous" and nothing finer) | PASS: the status quo and its parts (standard-model, maxwell-electrodynamics), fluid4d, asymmetric-tensor-fork, asymmetric-tensor-fork-plus-gr. FAIL: weber-action-at-a-distance | instantaneous action at a distance (`weber-action-at-a-distance`) |
| [cathode-rays-thomson-1897](cathode-rays-thomson-1897/README.md) | 1897 | J. J. Thomson, Phil. Mag. 44, 293: m/e of cathode rays by two methods in three gases | 11, four cases | yes | PASS: the status quo and its parts (standard-model, maxwell-electrodynamics). FAIL: crookes-radiant-matter | cathode rays as charged molecules (`crookes-radiant-matter`: a thousand times the ratio) |
| [blackbody-radiation-constants](blackbody-radiation-constants/README.md) | 1912 | Planck, *The Theory of Heat Radiation*: total emission (Kurlbaum 1898, 1912; Westphal 1912) and spectral peak (Lummer and Pringsheim; Paschen) | 2 | no (the error model of the peak was widened once after a first run, on review; both verdicts are in its README) | PASS: the status quo and its part thermodynamics, eng-astropy. FAIL: rayleigh-jeans, wien-1896 | classical equipartition (`rayleigh-jeans`) and Wien's law of 1896 (`wien-1896`) |
| [gyromagnetic-barnett-1915](gyromagnetic-barnett-1915/README.md) | 1915 | Barnett, Phys. Rev. 6, 239: field equivalent to rotation, steel rod | 1 | yes | PASS: the status quo and its part standard-model. FAIL: classical-orbital-magnetism | magnetism from orbiting electrons (`classical-orbital-magnetism`: twice the field) |
| [photoelectric-millikan-1916](photoelectric-millikan-1916/README.md) | 1916 | Millikan, Phys. Rev. 7, 355: slopes of stopping potential against frequency, sodium and lithium | 6 | yes | PASS: the status quo and its part standard-model, relativistic-light-quanta. FAIL: classical-wave-light, maxwell-electrodynamics | light as a wave without quanta (`classical-wave-light`, which is also classical electrodynamics' answer) |
| [stern-gerlach-1922](stern-gerlach-1922/README.md) | 1922 | Gerlach and Stern, Z. Phys. 9, 349 and 353: silver beam, number of beams and moment | 3, two cases | yes | PASS: the status quo and its part standard-model. FAIL: classical-orbital-magnetism, sommerfeld-space-quantization | a classical magnetic atom (`classical-orbital-magnetism`: a broadened beam) and space quantization without spin (`sommerfeld-space-quantization`) |
| [quantum-hall-graphene-gaas-2011](quantum-hall-graphene-gaas-2011/README.md) | 2011 | Janssen et al., arXiv:1202.2985 (New J. Phys. 13, 093026): the Hall resistance of graphene against GaAs on the step of index 2, (−4.7 ± 8.7) × 10⁻¹¹ | 1, one case (a null test with a handle) | yes | PASS: the status quo (0.5 σ). FAIL: classical-carrier-hall | classical carriers (`classical-carrier-hall`: the field over the density, tens of per cent apart) |
| [compton-shift-1923](compton-shift-1923/README.md) | 1923 | Compton, Phys. Rev. 21, 483: Mo K-alpha at 90°, gamma rays at three angles | 4, two cases | yes | PASS: the status quo and its part standard-model, relativistic-light-quanta. FAIL: classical-wave-light, maxwell-electrodynamics, newtonian-light-quanta | scattering of a classical wave (`classical-wave-light`: no change of wavelength); light quanta with Newtonian kinematics (`newtonian-light-quanta`) |
| [casimir-parallel-plates-2002](casimir-parallel-plates-2002/README.md) | 2002 | Bressi et al., PRL 88, 041804: the force coefficient between parallel chromium plates, (1.22 ± 0.18) × 10⁻²⁷ N m² | 1 | yes | PASS: standard-model (0.4 σ). FAIL: maxwell-electrodynamics (6.8 σ) | a classical field with no zero-point modes (`maxwell-electrodynamics`: no force) |
| [triboelectric-series-polymers](triboelectric-series-polymers/README.md) | 2019 | Zou et al., Nat. Commun. 10, 1427: charge density of 49 insulators against mercury | 49 (15 held out) | yes | nobody: every row is out of scope | none: no theory on the board turns the name of a material into its place in the series |
| [triboelectric-sign-inorganic](triboelectric-sign-inorganic/README.md) | 2020 | Zou et al., Nat. Commun. 11, 2093: sign of the charge of 16 inorganic solids, given work functions | 16 | no (a sign with a scoring convention; same campaign as the polymers) | FAIL: the status quo and its part standard-model (the work-function rule) | none; the status quo's own rule of thumb fails |

## What the pack is for

Six of these experiments (Thomson, Barnett, Gerlach and Stern, Millikan, Compton, and Michelson and Morley's repetition of Fizeau) were decisive because a well-developed classical theory gave a definite, different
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
- **Two declared sectors, one theory.** Six evals here declare both `quantum` and `electromagnetism` as sectors and the
  black body adds `thermal` to the two (the keys are in each `eval.yaml` and in [../ERAS.md](../ERAS.md)). In the status quo
  the first two are one theory, quantum electrodynamics, so a pass here does not tell a unified theory from a
  stapled one in the way an eval that needs gravity and the quantum in one calculation would. The black body is
  the nearest this pack comes to it, and it is not counted.
- **Not built, and why.** Kaufmann's deflection of fast electrons (the data are in Planck's 1906 paper in the
  uploads, and they at first favoured the wrong theory): the question needs the field integrals of the
  apparatus. Millikan's oil drops: the elementary charge is an input of every theory here. Franck and Hertz
  (1914) was built later and sits in the atomic pack (`atomic/franck-hertz-1914`).
  Michelson and Morley 1887: the table of fringe readings is in the uploads; reducing it to an anisotropy needs
  a fit of ours and the observable exists already in `evals/lorentz`; left for a later round.

## What the six evals from the history books add

`hertz-wave-speed-air` ranks Maxwell's field against the action-at-a-distance electrodynamics of Weber and Neumann (row
`weber-action-at-a-distance`). `blackbody-radiation-constants` needs heat, light and the quantum in one calculation
(`sectors: [thermal, quantum, electromagnetism]`) and ranks Planck's law above Wien's law of 1896 (row
`wien-1896`) and classical equipartition (row `rayleigh-jeans`). Neither is counted, so neither moves a total; what
each would need to be counted is in its README. `units-ratio-light-speed` is Maxwell's own test of the electromagnetic theory of light; no rival
on the board gives a different number there, only no number.

The two inverse-square evals take the number of dimensions of space as their input: the status quo's zero is
Gauss's law in three dimensions, and a theory of space with another number has to answer for it.

`stellar-aberration-1729` is the oldest test of a light-carrying medium: an ether at rest passes it, an ether carried
along by the Earth fails it, and the Fizeau and Michelson-Morley experiments press from the other side.
