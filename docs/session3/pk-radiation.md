# Session 3, helper pk-radiation: gamma spectroscopy and photons in matter

Written 2026-12-16 (UTC). Sources surveyed: `Uploads/01_becquerel-gamma-spectra-hpge-nai`,
`06_iaea-gamma-decay-data`, `07_nist-photon-cross-sections-xcom`.

## What was built

New pack `evals/radiation/` ([README](../../evals/radiation/README.md)). Numbers are from first runs of
single rows; the lead's full run is the record.

| eval | year | sectors | counted | numbers | what it ranks | status quo |
|---|---|---|---|---|---|---|
| radiation/compton-edge-hpge | 2013 | quantum, electromagnetism | yes | 1 | relativistic recoil against a Newtonian electron and against no recoil; edge measured here from a raw spectrum by a scan that is not told where to look | PASS, 0.1 σ |
| radiation/pair-escape-peaks-hpge | 2013 | quantum, electromagnetism, particle | yes | 5 | rest energy of the electron-positron pair to 0.03 keV; measured here from three raw spectra | PASS, χ²/dof 0.26 |
| radiation/k-alpha-x-ray-lines | 2003 | quantum, electromagnetism | yes | 178 (89 elements) | Moseley's law against Sommerfeld's relativistic formula; NIST measured column | out of scope (no many-electron relativistic code here) |
| radiation/alpha-decay-half-lives | 2020 (nominal) | nuclear, quantum, electromagnetism | yes | 100 | tunnelling (one fitted radius) against one fitted straight line, over 32 decades | FAIL strictly; closeness 54 %, holdout 46 % |
| radiation/compton-cross-section-xcom | 1987 | quantum, electromagnetism | no (a calculation) | 574 | Klein–Nishina against Thomson | FAIL, χ²/dof 4.8, closeness 98 % (no binding) |

Rows added: `newtonian-light-quanta` (built here, calibration), `moseley-1913`, `sommerfeld-1916` (historical),
`geiger-nuttall-law` (built here, calibration), `relativistic-light-quanta` (status-quo-part, borrows).
Additive files in existing rows: `status-quo` (modules and fragments `gamma_rays`, `photon_cross_sections`,
`xray_lines`, `alpha_decay`; fit script `derivations/alpha_decay_fit.py`), `classical-wave-light` (module and
fragment `gamma_rays`). Data vendored: `data/becquerel-samples`, `data/iaea-gamma-decay`,
`data/nist-xray-transitions`, `data/nist-xcom` (the last two are CSVs written by committed parsers).

## Data wish list

In order of what each would change.

1. **Spectra of single-line sources with a stated geometry** (caesium-137, manganese-54, zinc-65,
   sodium-22, yttrium-88, a thorium source for 2615 keV), germanium or a good scintillator, a few
   million counts each. The Compton-edge eval has one number because only one line dominates one of the
   sample spectra. Five lines would test the energy dependence of the edge, where the Newtonian
   calculation saturates and the relativistic one does not, and would show the backscatter peak.
2. **A Compton coincidence run**: energy of the scattered photon against angle (the standard teaching
   experiment with caesium-137 and two detectors), as a table with errors. That is the direct
   measurement; an edge is its end point seen through a detector.
3. **Measured photon attenuation coefficients**, not XCOM: for example the compilation of measurements
   that XCOM was checked against (Saloman and Hubbell 1986, recalled from memory), or any set of
   narrow-beam measurements with errors for a light and a heavy element from 0.1 to 10 MeV. The
   cross-section eval would then be counted, and the photoelectric and pair columns could be asked.
4. **A relativistic atomic-structure code or its output with the method stated** (Dirac–Fock with
   Breit and QED corrections for inner-shell holes). The status quo is out of scope on the X-ray
   eval only because that calculation is not in the repository. The theoretical column of the NIST
   database is such output; whether the status quo may carry it as a declared table is a decision for
   the lead (it did so for glueball masses). It would cost the row several thousand bits.
5. **Primary measurements of crossover and cascade gamma energies with their covariance** (the
   wavelength-standard papers of Helmer and van der Leun and their sources; from memory). The ENSDF
   table cannot test nuclear recoil in a decay scheme because its precise crossover energies are
   derived from the scheme.
6. **Annihilation-line shape in a known material** (Doppler broadening of the 511 keV line in
   aluminium or copper, with the detector resolution). The width is set by the momenta of the
   electrons in the metal: a question that needs the annihilation and the electron gas in one
   calculation. In the sample spectra the line is 1.1 keV wide against a resolution of 0.55 keV, and
   the material it comes from is not known.
7. **Detector characterisation runs** (pulser plus sources at fixed settings) if the owner wants
   resolution scaling as an eval; the sample spectra are not clean enough for it.

## Not built, and why

- **Decay-scheme consistency with recoil.** By construction in the evaluated table; see the pack
  README. The Ritz combination without the recoil term holds for 1631 triplets in the 32 files with a
  median pull of 0.6, but no rival on the board disputes it.
- **Peak positions against evaluated line energies.** These are the residuals of the energy scale
  (0.02 to 0.10 keV rms). They test a detector.
- **Resolution scaling.** Looked at in four spectra; widths scatter by several standard deviations
  around a variance linear in energy; the coefficients would be fitted.
- **Backscatter peak.** Not resolved in these spectra.
- **CsI and NaI sample spectra, the list-mode file.** The caesium-137 edge lies under barium-133
  lines at CsI resolution; the list-mode file has 7272 events.
- **Photoelectric Z and E scaling, pair threshold from XCOM.** Calculated columns; the threshold is
  an input of the table. The measured version of the pair question is the escape-peak eval.
- **Odd-mass alpha emitters, beta decay half-lives.** Large, irregular hindrance factors from nuclear
  structure that no row computes; for beta decay, matrix elements.

## What a classical continuum model of space would have to say

For the helpers who will make `fluid4d` and the fork answer these evals. "Out of scope" with a reason
is an honest answer to each; what follows is what an answer would have to contain.

- **compton-edge-hpge.** Three things at once. (1) Light arrives in portions that act on one electron
  each: a continuous wave that shakes many electrons gives no edge at all, which is the classical-wave
  row's failure. (2) A portion of energy E carries momentum E/c. (3) The electron's energy and
  momentum are related as E² = (pc)² + (mc²)². A medium whose defects and waves share one limiting
  speed can give (2) and (3): solitons of a Lorentz-covariant wave equation obey exactly this. It
  does not give (1) for free. A model that has (1) and (2) and Newtonian inertia says 1022 keV and
  fails by 36 σ.
- **pair-escape-peaks-hpge.** The model must say what an electron and a positron are (a defect and
  its mirror image, for instance), that a wave of more than 2mc² can create the pair near a nucleus,
  and that their annihilation at rest returns two waves of mc² each, where m is the same inertial
  mass that enters the Compton edge. The test is that equality, to 5 parts in 10⁵ (0.028 keV on
  511 keV). Kink and antikink of a covariant field equation do annihilate into radiation with the
  full rest energy; the model has to show that its electron is such an object and why exactly two
  quanta of equal energy come out.
- **k-alpha-x-ray-lines.** It needs an atom: electrons bound to a charge Z, one missing from the
  innermost shell. Z² scaling with a screening constant is Moseley's level and is wrong by 11 % at
  lead. The doublet needs two L levels split by an amount growing as Z⁴: relativistic mass increase
  on an ellipse (Sommerfeld) or spin-orbit coupling (Dirac). A continuum model with neither says
  zero. No formula with a screening constant passes; a pass needs the many-electron calculation.
- **alpha-decay-half-lives.** In classical mechanics, and in any continuum model where a lump cannot
  cross a region of negative kinetic energy, the answer is "never". An answer needs the lump to leak
  through the barrier at a rate exponentially sensitive to Z/√Q, with the coefficient fixed by ħ, the
  charge and the alpha mass: the slope is not adjustable. A model that reproduces the Schrödinger
  equation for the relative motion inherits Gamow's answer, should say so, and declare it as the
  same physics as the status quo.
- **compton-cross-section-xcom** (not counted). A rate is needed, not only kinematics. A classical
  charge in a wave gives Thomson's constant cross section and fails by a factor of 3 at 1 MeV. The
  fall with energy comes from recoil; its exact form also depends on the electron's spin (a
  spinless charged particle scatters differently at these energies), so this is one of the few places
  on the board where a model has to say what the electron's spin is in its picture.

## What is honest to claim, and what is not

Honest:

- The Compton edge of the 1461 keV line was found by a scan that was not told where to look, at
  1243.0 keV with a step width of 6 keV. Relativistic kinematics says 1243.3; a Newtonian electron
  1022; no recoil, nothing. One number, from one spectrum.
- The escape peaks and the annihilation line sit where 2mc² and mc² put them, within 0.03 to 0.27 keV,
  in three independent raw spectra.
- Sommerfeld's 1916 formula gives the K-alpha doublet to better than 1 % from Z = 40 to 100; Moseley's
  law is 11 % low at lead.
- Gamow's formula with one fitted radius follows alpha half-lives over 32 decades to a factor 2.3.

Not honest to claim:

- That the two spectrum evals are blind tests. The builder knew the answers, wrote the reduction, and
  changed two rules after a first look (both recorded with the numbers they affect: a rejected edge
  at 346.4 ± 1.4 keV that is 5.7 keV from the relativistic value; an error term added to the
  double-escape peak of thallium). The edge's error bar is a choice.
- That the status quo "fails" X-ray lines. It has no answer in this repository; the published
  calculation agrees with the measurements (χ² 105 for 95 lines).
- That the strict χ² on the alpha eval ranks anything: it is set by a few very precise half-lives.
  Closeness and the median per nuclide rank the rows.
- That any eval here is cross-sector in the ledger's sense. All five stay inside field theory.
- That the XCOM eval tests nature. It compares two calculations.
- That `newtonian-light-quanta` or `geiger-nuttall-law` were ever anyone's theory. Both are
  calibration rows built here and say so.

## What the parts of the status quo need at integration

- **standard-model** (generated by `derivations/sync_from_status_quo.py`): add to its `take` list
  `modules/gamma_rays.py` (fragment `gamma_rays`: `photon.compton_edge`, `photon.pair_peaks`; constants
  m_e, c, e) and `modules/photon_cross_sections.py` (fragment `photon_cross_sections`:
  `photon.incoherent_cross_section`; constants m_e, c, e, alpha, hbar). QED is part of that row.
  `xray.k_alpha` should be declined there with the status quo's own reason (fragment `xray_lines`).
- **strong-phenomenology**: `modules/alpha_decay.py` (fragment `alpha_decay`: `nucleus.alpha_half_life`,
  two fitted parameters `alpha_decay_r0_fm`, `alpha_decay_log10_scatter`; constants alpha, hbar, c, e,
  m_u) belongs with the fitted nuclear models, if anywhere; the barrier itself is electromagnetic.
- **Every other part** needs a reason for the pack `radiation` in its `reasons` table (quantum-theory
  already has one).
- `relativistic-light-quanta` is hand-written, not generated. It borrows `gamma_rays.py` and two
  observables of `tabletop.py`. It passes `electromagnetism/photoelectric-millikan-1916` and
  `compton-shift-1923` with the status quo's numbers and was written knowing it would; those two
  evals (pk-tabletop's, now released) do not yet name it under `selected_for`.
- `classical-wave-light` now declares constants (alpha, hbar, m_e, c) through my fragment, for the
  Thomson cross section; its earlier cells are unchanged (checked on the electromagnetism pack).
- `newtonian-light-quanta` answers `scattering.scattered_wavelength` too: FAIL, χ²/dof 4.3 on
  `compton-shift-1923`, because of that eval's gamma-ray points.
