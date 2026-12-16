# Session 3, helper pk-history: evals from the history-of-physics books

Written 2026-12-16 (UTC). Sources surveyed: `Uploads/19_gutenberg-history-of-physics-books`,
`21_archive-org-history-of-physics-computing`, `22_google-patents-electricity-radio-computing`.

## What was built

| eval | year | sectors | counted | what it ranks | status quo (last run) |
|---|---|---|---|---|---|
| mechanics/principia-third-law | 1726 | gravity | yes | inverse-square law against the Cartesian vortex and a 1/r attraction; 31 distances, 8 cases | PASS, chi2/dof 0.73 |
| mechanics/moon-test | 1726 | gravity | yes | the same force in the sky and on the ground, and its exponent | PASS, 0.04 |
| mechanics/sound-speed-air | 1726 | thermal | yes | adiabatic against Newton's isothermal sound | PASS, 0.50 (rests on a 10 K allowance in the error) |
| electromagnetism/stellar-aberration-1729 | 1729 | electromagnetism | yes | a finite speed of light and a moving observer against instantaneous light or a carried ether | PASS, 1.14 |
| electromagnetism/inverse-square-cavendish-1773 | 1773 | electromagnetism | no (superseded by 1879) | null test with the number of dimensions of space as handle | PASS, 0 |
| electromagnetism/units-ratio-light-speed | 1869 | electromagnetism | yes | whether a theory ties the electric units to light at all | PASS, 1.36 |
| electromagnetism/inverse-square-maxwell-1879 | 1879 | electromagnetism | yes | as 1773, 430 times tighter | PASS, 0 |
| electromagnetism/hertz-wave-speed-air | 1888 | electromagnetism | no (an exhibit; Hertz disowned the number) | Maxwell's field against action at a distance | PASS, 0.10 |
| electromagnetism/blackbody-radiation-constants | 1912 | thermal, quantum, electromagnetism | no (error model widened after a run, on review) | Planck against Wien 1896 and Rayleigh-Jeans | PASS 1.30 under the adopted rule; TENSION 3.43 under the first |
| matter/brownian-ne-fletcher-1911 | 1911 | thermal, electromagnetism | yes | whether the heat motion of a visible drop and the force on its counted charge give the N e of electrolysis; error from the scatter of nine published drops | PASS, 0.02 |
| atomic/rydberg-from-e-m-h-1924 | 1924 | quantum | yes | whether a theory gets the Rydberg constant from e, e/m and h measured without spectroscopy; errors as Millikan states them | PASS, 0.20 |

Rows added: `descartes-vortex`, `inverse-distance-attraction`, `wien-1896`, `rayleigh-jeans`,
`weber-action-at-a-distance`, `newton-earth-density-guess` (all historical); `maxwell-electrodynamics`
(status-quo-part, borrows). Additive files in existing rows: `newton` (mechanics), `newton-sound` (air), `bohr`
(rydberg), `status-quo` (history_mechanics, history_radiation, history_em, history_atomic, history_thermal). Also: `year` and `sectors` on the 80 evals that
existed, with `evals/ERAS.md`.

## Data wish list

In order of what each would change.

1. **Black-body spectra with errors.** The isotherms of Lummer and Pringsheim (1899-1901) and the residual-ray
   measurements of Rubens and Kurlbaum (1900), as tables; Kurlbaum's 1898 and Westphal's 1912 papers for the error
   budget of the total emission. With them the one three-sector eval on the board becomes countable and tests the
   shape of the spectrum (where Wien's law and Planck's differ by tens of per cent) instead of two constants where
   they differ by a few. A modern radiometric sigma with an uncertainty (for instance a cryogenic-radiometer
   determination of the Stefan-Boltzmann constant from before 2019) would do the same job more simply.
2. **Bradley's and Roemer's own papers** (Phil. Trans. 1729; Journal des Scavans 1676, or Bradley's value of the
   light-time, 8 min 12 s in the secondary literature). The aberration eval would then rest on published numbers
   instead of Newton's "seven or eight minutes" and a lecture of 1893.
3. **Joule 1850 and Rowland 1879** with their error estimates, and Regnault's specific heats. The uploads have only
   Planck's summary (Treatise on Thermodynamics, secs. 60-61 and 86-89). See "not built".
4. **Richardson's and Langmuir's tables** of thermionic current against temperature and voltage (Phil. Trans. 1903;
   Phys. Rev. 1913). The books here give fitted constants and figures.
5. **Johnson 1928 and Nyquist 1928** (thermal noise of a resistor: thermal and electromagnetism in one formula,
   and a measurement of Boltzmann's constant with a stated error), and a **Landauer-limit measurement** (Berut et
   al. 2012 or later): the two "physics of computing" evals that would be real tests. Nothing in the three
   folders has a measured number for either.
6. **A measured diode characteristic** (current against voltage at known temperature, for the ideality of the
   exponential law: thermal and quantum), for the matter pack. The transistor patents have figures only.
7. **Sarasin and de la Rive 1893** (the clean repetition of Hertz's wave-speed experiment), to replace the exhibit.
8. **Austin's 1911 long-distance radio measurements** (received current against distance over sea water). Pierce's
   1910 book in the uploads predates them. It would be the Marconi-era eval: diffraction round a conducting sphere
   fails by orders of magnitude, and the status quo needs the ionosphere.

## Not built, and why

- **Joule, the mechanical equivalent of heat.** Planck's Treatise gives Joule's 423.55 m (419e5 erg per calorie)
  and the inputs of Mayer's route through the specific heats of air (cp = 0.2375, sound at 33280 cm/s, m = 28.8,
  R = 826e5). Worked through, Mayer's route gives 412e5, 1.7 % low, because the formula amplifies the errors of
  its inputs 3.4 times and the book prints no errors. The verdict would be set by an error model of ours.
- **Michelson 1879** (100 raw runs and a published error of 51 km/s, in the uploads). Every theory on the board
  takes the speed of light as a constant; the eval would rank nothing, and today's defined value is three of
  Michelson's sigmas below his result.
- **Pendulum lengths by latitude** (Principia, Book III, Prop. XX). The observers disagree by as much as the
  effect, and the rival predictions differ by less.
- **Galileo, Two New Sciences.** Prose, no table of times.
- **Millikan's oil drops and the photoelectric effect** are another helper's (pk-tabletop); only the Rydberg test
  of *The Electron* was taken from that book here.
- **Faraday's law of electrolysis** (*Experimental Researches*, Series VII, 1834, arts. 789-799 and 864-866, in the
  uploads). The numbers are there: electrochemical equivalents of tin 57.9 (one experiment) and 58.53 (mean of
  four) against a chemical 58; of lead 100.85 (mean of three, chloride) and 101.29 (borate) against 103.5, with
  93.17 from the oxide, which Faraday rejects; of zinc 32.31 against 32.5. Not built: the only internal evidence of
  the error is two pairs of determinations that agree to about 1 %, while lead is 2.5 % low for a cause Faraday
  names (gas dissolved in the voltameter). An error model from the pairs fails the law; one wide enough to pass it
  would be chosen knowing the answer. It is the black-body problem again, and it would rank no rival with a number.
  With an independent error budget for the volta-electrometer it would be a good eval of the atomicity of charge.
- **Ohm, Edison's lamps.** No table of Ohm's measurements or of lamp measurements was found in the three folders.
- **Thermionic emission and the three-halves power law** (Thomson 1906, van der Bijl 1920). Fitted constants,
  computed tables and figures; no measured table.
- **Transistor, integrated-circuit and ENIAC documents.** Figures and specifications, no measured physics.
- **The Fermi-Szilard reactor patent** (US 2,708,656). The HTML in the uploads holds the abstract and the claims only;
  the full text is a 6.6 MB scan that was not read. It is the one document in the three folders likely to hold
  measured nuclear numbers of the 1940s (reproduction factors of uranium-graphite lattices, the critical size of the
  first pile), and so the one candidate here for the era 1930-1974, which this work leaves empty.
- **Maxwell's paraffin test** (refractive index against the square root of the dielectric capacity: 1.422 against
  1.405, "greater than can be accounted for by errors of observation"). In the data file, not scored: no errors,
  and the two numbers are for the solid and for the melt.
- **Hertz's measurement as a counted eval**: see its README. It is shown.

## What a classical continuum model of space would have to say about each eval

- **principia-third-law, moon-test.** The first continuum model of space, Descartes' vortex, is on the board and
  fails the first by the square law and has no answer to the second. A fluid model has to produce a force on
  bodies that falls as the inverse square of the distance from a mass (a pressure or flow field with that
  profile: a sink flow does it, a rotating vortex does not), that is the same force for a stone and for the Moon,
  and that leaves the bodies' orbits free of drag. Newton's argument in Book II is that a fluid dense enough to
  carry the planets would stop the comets.
- **sound-speed-air.** Nothing about space; but it is the calibration of the method. A medium theory of light
  computes wave speeds as sqrt(stiffness/density), as Newton did for sound, and this eval shows what happens
  when the wrong modulus is used. A continuum model should state which modulus its waves see and why.
- **stellar-aberration-1729.** The model must say whether the medium near the Earth is at rest or is carried
  along. At rest: it passes here and must explain the null results of the lorentz pack. Carried along: it fails
  here by 14 sigma unless the flow is irrotational in Stokes's special sense, which a viscous or vortical medium
  is not. Together with `electromagnetism/fizeau-drag-1886` and `lorentz/light-speed-isotropy` this is the triangle
  that no mechanical ether survived.
- **inverse-square-cavendish-1773, inverse-square-maxwell-1879.** The input is the number of dimensions of space.
  A model whose medium has four spatial dimensions (the name of `fluid4d` says so) has to explain why the flux of
  a charge spreads over a two-dimensional sphere to one part in 21600 at laboratory distances: either charges
  and their fields are confined to a three-dimensional sheet, with a stated reason, or the answer is q = 1 and the
  row fails. Answering zero without responding to the handle is flagged.
- **units-ratio-light-speed.** The medium's two constants (what plays the part of permittivity and of
  permeability: a compliance and a density) must give both the force between charges and the force between
  currents, and their ratio must be the speed of its transverse waves. Maxwell's own ether did exactly this; a
  model in which light and electric force have separate mechanisms has no answer.
- **hertz-wave-speed-air.** Easy for any medium theory: disturbances travel at the wave speed. The test is against
  action at a distance, which a continuum model does not use. Gravity is the sector where the same question bites
  (`dynamics/gw170817-speed`).
- **rydberg-from-e-m-h-1924.** A continuum model that pictures the electron as a vortex, a soliton or a defect of the
  medium has three measured numbers to connect: the charge, the inertia and the quantum of action. The eval asks
  whether the model's own dynamics of that object in the field of a proton gives the frequency 2 pi^2 m e^4 / h^3 to
  0.7 %. Reproducing the Schroedinger equation as an effective description (as hydrodynamic formulations do) passes
  and must be declared as the same physics as the status quo; a classical orbiting object radiates and has no
  discrete frequency; anything else has to produce the factor 2 pi^2 and the powers 1, 4 and -3.
- **brownian-ne-fletcher-1911.** A medium that fluctuates on its own account (zero-point agitation, turbulence, a
  stochastic background invoked to produce quantum behaviour) shakes a 300 nm drop as well as an electron. The
  Brownian value of N e would then fall below the electrolysis value; it does not, to 2.6 %. The model has to show
  that its fluctuations do not move a neutral or singly charged body of that size at room temperature, or are
  already counted in kT. It also has to contain the atom of charge: a continuous electric fluid has no N e.
- **blackbody-radiation-constants.** The hardest of the eleven for a classical continuum. A continuous medium has
  infinitely many modes; classical statistics gives each kT; the emission is infinite (row `rayleigh-jeans`).
  To pass, the model needs one of: a physical cutoff of the modes at high frequency with exactly the Planck
  form (a lattice spacing gives a cutoff but the wrong spectrum, and shows up as dispersion in
  `lorentz/vacuum-dispersion-grb`); a reason why the modes do not come to equilibrium (then the spectrum would
  depend on the age and material of the cavity, and it does not); or quantization of the modes, which is adopting
  Planck's postulate and must be declared as postulated. Borrowing the status quo's module is the third option
  without the declaration.

## What is honest to claim and what is not

- Honest: the board now has measurements from 1726 to 1924, eleven evals of which eight are counted, and six
  historical rivals that fail where history says they failed (plus one guess that passes by the accident of a midpoint). Every typed number was re-read in its source by the independent
  reviewer (review/typed_numbers_checked_3.md); the quotations from Hertz's Introduction were compared with the OCR
  text only, not with the page image.
- Honest: every error model in these evals is ours, with two exceptions: Hertz's bounds, and the accuracies Millikan
  states for e, h and e/m in the Rydberg eval, and the Brownian eval, whose error is the standard error of nine
  published values.
  Each rule was written down before the theories were run, except the black-body peak, which was widened on
  review after one run; that eval is not counted and its README gives both verdicts.
- Not honest to claim: that the status quo "passes the history of physics". Its passes here were all known in
  advance; two of them (sound, black body) rest on allowances in the error; the Hertz number is near c by a
  cancellation of errors its author admitted. What the evals measure is whether the rivals of each era are ranked
  below it, and they are.
- Honest, with its limit: there is now one counted eval from this work that needs two sectors in one relation,
  `matter/brownian-ne-fletcher-1911` (thermal and electromagnetism). Its limit: the status quo's prediction is its
  input (N e from Brownian movement equals N e from electrolysis), so the cell tests whether a row makes that
  identification, to 2.6 %; it is one number; and the per-drop values were reduced with the relation under test.
- Not honest to claim: that the three-sector black-body eval counts. It is shown, not counted. `sound-speed-air` needs mechanics and heat but is tagged `thermal` alone under the
  fixed list of sectors, and the Rydberg eval, whose inputs are electrical and whose formula is quantum, is tagged
  `quantum` alone by the convention of `evals/ERAS.md` (the Coulomb force inside an atom belongs to that sector).
  If the lead's convention differs, those two tags are the ones to change.
- A second lesson of the Rydberg eval: it was typed as "1917" from a file that is the 1924 edition, and the
  reviewer found the 1917 scan with different numbers. A Gutenberg text is an edition, and the edition has to be
  read off its title page before a year is written down.
- A pattern worth stating: wherever an old measurement could be compared with today's constants at the per cent
  level (Kurlbaum's radiation, the Lummer-Pringsheim peak, Mayer's route to Joule's equivalent, Michelson 1879),
  it was off by one to three of its own apparent errors. Evals on historical data are good for ranking rivals
  that differ by tens of per cent and poor for testing the status quo.

## What the parts of the status quo need at integration

- `general-relativity` and `lambda-cdm` are generated by `derivations/sync_from_status_quo.py`. To let
  `general-relativity` answer `orbit.distance_from_period` and `gravity.surface_fall_from_orbit`, add
  `modules/history_mechanics.py` to its list of borrowed modules and re-run the sync; `gas.sound_speed` in that
  module should then be listed as out of scope for it (it is thermodynamics). Alternatively split the module in two.
- `thermodynamics` (generated the same way) could take `gas.sound_speed` only together with the statement that
  air is diatomic with frozen vibrations, which is kinetic theory and a quantum fact, not classical
  thermodynamics; as it stands it should be out of scope there, with that reason.
- `maxwell-electrodynamics` was written by hand (it borrows `modules/history_em.py` whole). It does not declare
  `light.annual_aberration`, which the module also contains, because the status quo's derivation there is special
  relativity's. If the lead wants a generated part, the sync script needs the same out-of-scope table as the others.
- `newton` answers the two gravitational evals with its own additive module; `newton-sound` answers
  `gas.sound_speed` with its own. No change is needed.
- `fluid4d`, the fork and the collaborator's row were not touched. Each new observable they do not declare is
  drawn as out of scope.
- All the rows named above were run with probes on their evals (2026-12-16, about 03:45 UTC). Flags seen: `insensitive`
  on `rayleigh-jeans`, `weber-action-at-a-distance` and `descartes-vortex` (aberration), which answer a constant by
  their nature; none on the status quo. `newton` also answers the aberration eval (light as corpuscles, Bradley's own
  explanation; PASS 1.14, named under `selected_for`).
- Eras after this work: before 1800, five evals of mine (three mechanics, aberration, Cavendish 1773) and one of
  another helper; 1800-1899, three (units ratio, inverse square 1879, Hertz); 1900-1929, two (black body, Rydberg);
  1930-1974, none. (Brownian 1911 is a third eval of 1900-1929.)
