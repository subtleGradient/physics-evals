# Data wish list

What the board cannot say today because the data are not on this machine, in the order I would
want them. The suite is lopsided: it is strong on the classical tests of gravity, supernovae, BAO and
rotation curves, thin on the home ground of quantum field theory, and has almost nothing that one
theory can only answer by being unified. Machine-readable tables (csv, tsv, FITS, HEPData YAML) with
covariance matrices where they exist are worth ten PDFs; the paper as a PDF is still wanted, for page
references and for the error model. Identifiers below are from memory and need checking.

## 0. Promised by the owner, not yet arrived

- **White dwarfs with dynamical masses and measured radii** (Sirius B, 40 Eri B, Procyon B: Bond 2015, 2017; eclipsing
  binaries: Parsons 2017). The eval it becomes: `cross/white-dwarf-mass-radius`. The slot exists and is skipped on
  every run until `data/white-dwarfs/measured.yaml` is filled from `TEMPLATE.yaml`; the status quo's calculation is
  written and checked without data, and no mass or radius was typed from memory. Who is exposed: every row but
  the status quo, which alone has a calculation for it. Chandrasekhar's relation needs the Pauli principle, special
  relativity and gravity in one formula; the Gaia catalogue on this machine has model-dependent masses only. It would
  be the first counted eval that needs two sectors of physics in one calculation.

### What has arrived since this list was first written

Wishes of sections 1 to 3 that the uploads of the third session met, with the evals built from them (counted or shown
as of the board of 2026-12-15 20:30 PST). The rows stay in the tables below for the record.

- Bell tests: `quantum/bell-chsh`, `quantum/bell-human-choices`, `quantum/ghz-mermin` (counted);
  `quantum/bell-nist-raw`, `quantum/bell-nist-published`, `quantum/bell-munich-raw`, `quantum/leggett-inequality`
  (shown). Giustina 2015 was read and not typed.
- Short-range tests of the inverse-square law: `gravity/inverse-square-short-range` (shown). The Casimir force is
  still wanted.
- Muon g-2 with the theory white paper: `particle/muon-anomaly` (counted).
- Muonic hydrogen and the proton radius: `atomic/muonic-lamb-shift`, `atomic/proton-radius`,
  `atomic/deuteron-radius` (shown).
- Wide binaries: `galaxies/wide-binaries` (shown), from the two published analyses of Gaia DR3 that disagree
  (arXiv:2305.04613 and arXiv:2311.03436), not from the catalogue; the velocity tables are still wanted.
- Proton-decay limits: `particle/proton-lifetime` (shown), two modes. The other limits of that row (superpartners,
  the electron EDM, direct dark-matter searches, axions) are still wanted.

## 1. Measurements that need two sectors at once (where unification is tested, not asserted)

| data | the eval it becomes | who is exposed |
|---|---|---|
| Bell tests: the CHSH values of the loophole-free experiments (Hensen 2015, Giustina 2015, Shalm 2015, Rosenfeld 2017) | `quantum/bell-chsh`: given the settings, the correlation S | every local classical medium fails at S > 2; this is the sharpest invalidation of a continuum reading of the quantum sector and it is missing |
| Neutron and atom interferometry in gravity: Colella-Overhauser-Werner 1975, qBounce energy levels, Kasevich-Chu g, the 2022 atom-interferometer Aharonov-Bohm phase | `quantum/gravity-phase`: the phase shift from m, g, area, wavelength | needs quantum mechanics and gravity in one formula; general relativity alone and the Standard Model alone are both out of scope |
| Neutron-star masses and radii (NICER J0030+0451, J0740+6620; the 2 solar-mass pulsars) | `stars/neutron-star-mass-radius`, maximum mass | general relativity plus nuclear matter; liquid-drop-like models get a second life or die |
| Primordial abundances: D/H (Cooke 2018), helium (Aver 2015, 2021), lithium | `cosmology/bbn-abundances` | nuclear rates, particle content and expansion in one number; the lithium problem is an honest failure of the status quo |
| COBE FIRAS monopole spectrum (the public table of residuals) and T(z) from SZ clusters and molecular lines | `cosmology/cmb-blackbody`, `cosmology/cmb-temperature-redshift` | quantum statistics in an expanding universe; tired light and some continuum cosmologies fail here directly |
| Casimir force (Lamoreaux 1997, Decca 2007) and the short-range tests of the inverse-square law (Eot-Wash, Lee 2020) | `vacuum/casimir`, `gravity/inverse-square-short-range` | the vacuum as a medium, measured; extra dimensions from string theory are bounded here |

## 2. The home ground of the parts of the status quo (so that they are not embarrassed unfairly)

| data | the eval it becomes | note |
|---|---|---|
| Z-pole and W observables with their correlation matrix (LEP/SLD electroweak working group, hep-ex/0509008; PDG electroweak review tables) | `particle/z-pole`: widths, asymmetries, number of light neutrinos | the Standard Model's best result; today it is tested on six particle evals, none at this precision |
| The PDG listings as a database (pdgLive sqlite or the mass-width table): masses, lifetimes, branching ratios | hadron spectrum, lepton universality, CKM unitarity, the Koide relation | also the right ground for quark models and Regge theory |
| Lattice QCD light-hadron masses (BMW 2008) and the FLAG averages | `particle/hadron-masses-ab-initio` | what the Standard Model computes from two inputs |
| Muon g-2 (Fermilab 2023 and 2025 with the theory white papers) | `particle/muon-anomaly` | a live tension; the electron anomaly alone hides it |
| Neutrino oscillation parameters (NuFIT 5.x or 6.0 tables with chi-square maps) | `particle/neutrino-oscillations` | the minimal Standard Model fails: massless neutrinos |
| Higgs signal strengths and couplings (ATLAS and CMS Run 2 combinations) | `particle/higgs-couplings` | coupling proportional to mass over three decades |
| CODATA 2022 input data with covariance (the adjustment's own tables), muonic hydrogen, positronium, muonium, helium fine structure | one QED across many systems | the atomic pack today leans on hydrogen and helium-like ions |
| Planck 2018 binned TT, TE, EE and lensing spectra; an f sigma_8 compilation; KiDS and DES S_8 | `cosmology/cmb-peaks`, `cosmology/growth` | LambdaCDM's strongest evidence and its second tension; the third acoustic peak is where no-dark-matter models fail |
| GWTC-3 tests of general relativity (posterior samples of the parametrised deviations), the S2 star (GRAVITY 2018, 2020), LAGEOS and LARES frame dragging | strong-field and dynamical gravity | general relativity beyond the solar system |

## 3. Where the alternatives and the continuum models shine, or die

| data | the eval it becomes | who is exposed |
|---|---|---|
| Galaxy-cluster acceleration profiles (X-COP: Eckert 2022; CLASH lensing) and the Bullet cluster offsets | `galaxies/cluster-rar`, `galaxies/bullet-offset` | MOND-like laws, my own galaxy postulate included, are expected to fail by a factor of two; nothing here can show it |
| Wide binaries from Gaia DR3 (Chae 2023; Banik 2024; Pittordis and Sutherland 2023: the velocity tables) | `galaxies/wide-binaries` | the only local test at accelerations below a0; the published analyses disagree, so the eval must be built from the catalogue |
| Dwarf spheroidals and ultra-diffuse galaxies (velocity dispersions: McConnachie 2012 compilation; DF2, DF4), the external-field effect (Chae 2020) | `galaxies/dispersion-supported` | every galaxy eval today is a rotating disc |
| Planetary ephemeris residuals (Pitjeva and Pitjev 2013; INPOP; Hees 2014 Cassini bound on the external-field quadrupole) | perihelia of all planets, Saturn's extra precession | modified-inertia laws in the solar system |
| Lelli 2017, Li 2018 (SPARC error treatment), AME2003 and AME2012 (a true extrapolation holdout for mass models) | better error models for evals that exist | fairness to every row |
| Classical ether tests: Fizeau drag coefficients, Sagnac and Michelson-Gale, stellar aberration, Trouton-Noble, Kennedy-Thorndike; modern cavity bounds (Herrmann 2009, Nagel 2015); the SME data tables (Kostelecky and Russell) | an `ether` group inside the Lorentz pack | the ether theories are judged on five null tests; the partial-drag results are where they were right |
| Superfluid helium: the roton spectrum, second sound, the Landau critical velocity; analogue Hawking radiation in a condensate (Steinhauer 2016, 2019) | `matter/superfluid` | the laboratory version of space as a superfluid: what such a medium does when it can be measured |
| Fluids and solids: pipe friction against Reynolds number (Princeton Superpipe), sphere drag, shock Hugoniots, elastic constants against sound speeds, NIST tables for more fluids | the `matter` pack | classical continuum mechanics is the status quo here and every fundamental theory is out of scope |
| Supernova time dilation (DES, arXiv 2406.05050), the Tolman surface-brightness test, ages of the oldest stars | direct tests of expansion | tired light, the static and the coasting universes |
| H0 without the ladder or the CMB: TRGB and JAGB (CCHP 2024), lens time delays (TDCOSMO), the GW170817 siren | `cosmology/h0-independent` | whether the Hubble tension is the status quo's failure or one team's |
| What string theory, supersymmetry and grand unification are tested on: LHC superpartner mass limits (the summary plots as tables), proton-decay limits (Super-Kamiokande), electron EDM (ACME, JILA), direct dark-matter limits (LZ, XENONnT), axion haloscopes | a `beyond` pack of exclusion tests | they have no cell of their own today; most of their testable content is limits |

## 4. Asked for by the contexts that built the rows of the second session

Each was asked what data would let its own row shine or fail. Only what is not already above:

- **For the fork of the Asymmetric Metric-Tensor model.** Rotation curves with baryonic masses at redshift 0.6 to 2.5 (Genzel 2020 RC100; the KMOS3D and SINS tables with velocity errors and radii): the fork's one distinctive prediction is a0(z) = a0/(1+z), where MOND's is constant. The weak-lensing acceleration relation split by lens redshift (KiDS, DES) for the same test. A joint compressed BAO and supernova likelihood, so that an expansion law is scored once.
- **For `fluid4d`.** The KiDS lensing points from 0.3 to 3 Mpc with an isolation model, and a baryon census (stellar mass function), to score how much dark mass its galaxy law implies against its own cosmology. Directly measured transition frequencies (1S-2S, 2S-2P, the He I level table as measurements and not as a compilation), and Lamb shifts of high-Z hydrogen-like ions, to test the Z scaling of a truncated calculation.
- **For the parts of the status quo.** The neutron lifetime (beam and bottle); the observed vacuum energy against the field-theory estimate, which is where the parts of the status quo contradict each other at their interface, if a statement of the estimate can be agreed that is not a straw man.
- **For the popular alternatives**: [WISHLIST_alternatives.md](WISHLIST_alternatives.md), theory by theory. Its cheapest three need no new data and are being built: the tau mass from the electron and muon masses (Koide), the top mass (asymptotic safety), and the strong coupling from unification (where supersymmetry is said to shine and minimal SU(5) to fail).
- **For the matter pack** (a preview today; no eval of it is counted). The primary measurements behind the water formulation: saturation pressures and separately measured latent heats (Osborne, Stimson and Ginnings), measured sound speeds and p-rho-T with uncertainties (Wagner and Pruss 2002 list them; NIST ThermoML holds such data). The two Roskilde papers with the authors' error bars, independently measured viscosities and G_inf(T) for the same samples. Anything measured with a prediction that can fail: elastic constants against sound speeds in crystals, pipe friction against Reynolds number, critical exponents of fluids.
- **For the analogue-gravity eval that could not be built.** The one cross-sector measurement on this machine, Hawking radiation in a flowing condensate, has no eval because the preprints print the predicted temperature and show the measured one in a figure. Wanted: Muñoz de Nova et al., Nature 569, 688 (2019), published version with Methods and source data (the temperature fitted to the measured correlation spectrum with its error, and from the same runs the horizon gradients of flow and sound speed with errors); the same for Kolobov et al., Nature Physics 17, 362 (2021). For the vortex-dipole eval: Freilich et al., Science 329, 1182 (2010) with supplement (measured precession frequencies in Hz), and the origin of the interaction constant b = 1.35 (Navarro et al. 2013; Torres et al. 2011).
- **For lensing beyond 0.3 Mpc.** The machine-readable Table 1 of Mistele et al. (2024) (circular velocity in 15 radial bins to 3 Mpc, by type and mass bin) with its covariance and the mean redshift and stellar mass of each bin: a flatness test point by point in place of two averaged numbers per bin. A ΛCDM mock of the same stacked signal around isolated lenses (MICE, as used by Brouwer et al. 2021), so that the status quo can answer instead of an extrapolated one-halo recipe. For redshift 4 to 5: rotation-curve tables with masses that do not come from the same dynamics (Rizzo 2021, Roman-Oliveira 2023, Lelli 2021 Data S8).
- **For neutrinos and neutron skins.** The NuFIT χ² tables (the two-humped θ23 likelihood and correlations); single-experiment results (Daya Bay, KamLAND, T2K, NOvA) as independent cases and a holdout; KATRIN and neutrinoless double-beta limits. The antiprotonic-atom skins (Trzcinska et al. 2001, 26 nuclei), dipole-polarizability skins, and the PREX and CREX weak form factors with charge densities, so that the eval can ask for the measured form factor and not the model-dependent radius.

## 5. Asked for by the builders of the third session, pack by pack

One line per item: what is wanted, named as the passage that asks for it names it; the eval it would make possible;
whom on the board it would separate. The file in brackets is where the wish is written. What is already in the
sections above is not repeated. Where a passage cites from memory, the line says so.

### quantum

- **The NIST 2015 Bell test, run by run**: "the heralding efficiencies and the settings actually realised in each run,
  or the raw time tags with the calibration runs (the NIST repository has them; the upload does not)". It would make
  `quantum/bell-nist-raw` a counted eval. It separates the status quo's nominal prediction from what each run
  measured; `local-hidden-variables` fails either way. [evals/quantum/bell-nist-raw/README.md]
- **The delayed-choice experiment's background as a number with an error, and the fringe data of its Fig. 3** (the
  paper gives "a signal over background ratio of about 10" only). It would allow an eval on the anticorrelation
  parameter, one click at a time, which is the one thing `classical-wave-light` cannot give; on the two visibilities
  it answers as quantum mechanics does. [evals/quantum/delayed-choice/README.md]
- **The later tests of Leggett's inequality that removed the rotational-averaging assumption** ("not in the
  uploads"). A counted `quantum/leggett-inequality`; `leggett-nonlocal-realism` against `quantum-theory`.
  [evals/quantum/leggett-inequality/README.md]
- **Compton's later spectrometer measurements at several angles on one line.** They "would make this a counted eval":
  `quantum/compton-shift` now has four numbers from one paper and no error bars from the source.
  `classical-wave-light` and `thomson-scattering` against `compton-1923`. [evals/quantum/compton-shift/README.md]
- **A table of fringe positions in angle for the electron double slit, from the authors.** A counted
  `quantum/double-slit-electrons` in place of one number read off a figure; `classical-particle` against the wave
  answer. [evals/quantum/double-slit-electrons/README.md]
- **A Franck-Hertz measurement that prints the spacing with an error, order by order.** The two modern papers in the
  upload print none. More cases for `quantum/franck-hertz`. [evals/quantum/franck-hertz/README.md,
  data/quantum-lab/PROVENANCE.md]
- **Cosmic Bell tests** (settings taken from distant sources; "not in the uploads"). A further case for
  `quantum/bell-chsh` that pushes the common past of source and settings back; it bears on `superdeterminism`,
  which no experiment can exclude by its own premise. [theories/superdeterminism/README.md]

### electromagnetism

- **A table of measured Hall coefficients of metals**, zinc and beryllium among them. The eval Hall's own paper could
  not give: sign and size from the density of carriers. `drude-free-electron` fails on the positive sign.
  [evals/electromagnetism/README.md]
- **Bucherer's and later measurements of e/m against speed**, "which reversed Kaufmann: not in the files". A second
  dataset beside `electromagnetism/kaufmann-1906`; `abraham-rigid-electron` against the Lorentz-Einstein electron.
  [evals/electromagnetism/README.md]
- **Einstein and de Haas's own paper, Barnett's later precise values, and a precise gyromagnetic measurement of iron
  (about 1.9).** A counted eval of the gyromagnetic ratio of the iron group. `classical-orbital-magnetism` answers 1;
  the status quo's answer is a rule of thumb declared as postulated, and its README says it "would fail a precise
  measurement of iron". [evals/electromagnetism/barnett/README.md]
- **Page images of Am. J. Sci. 31, 377 (1886) and of the Philosophical Magazine of 1897** (Michelson and Morley's
  repetition of Fizeau; J. J. Thomson's cathode rays). The evals are typed from transcriptions; the scans would let
  the numbers be checked against the print. [data/classic-experiments/PROVENANCE.md,
  evals/electromagnetism/hist-cathode-ray-rigidity/README.md]

### thermal

- **The black-body curve as numbers**: Lummer and Pringsheim, Rubens and Kurlbaum, or the COBE spectrum. "With a
  measured spectrum, the Rayleigh-Jeans row and the Wien row would each fail on their own side of the peak"; today
  `rayleigh-jeans` is out of scope and `wien-radiation-law` is scored on a consequence. [evals/thermal/README.md,
  theories/wien-radiation-law/README.md]
- **Joule's mechanical equivalent of heat, Boyle's table, Regnault's gases, as the memoirs print them.** "None of the
  uploaded books prints the tables." They would give the three `thermal/hist-*` evals built from Planck's Treatise
  measured inputs with errors; those evals now rest on rounded inputs and are shown, not counted.
  [evals/thermal/README.md, evals/thermal/hist-latent-heat-steam/README.md]

### devices

- **Van der Bijl, The Thermionic Vacuum Tube (1920), with page images**, or any source that prints measured triode
  characteristics. The three-halves power law and thermionic emission; the book is here as OCR text only, which is not
  trusted for numbers. [evals/devices/README.md]
- **Measured characteristics of a diode and of a transistor, and Johnson's noise measurements, as numbers.** "No
  source here prints measured characteristics as numbers; the patents describe." The diode law and the noise formula.
  [evals/devices/README.md]

### particle and atomic

- From the builder of the strong-interaction evals, as sent: "the LEP papers (L3 PLB263, OPAL ZPC52, OPAL EPJC20) for
  cuts and errors; HEPData four-jet angles with errors; HERA F2; lattice results for T_cc; TASSO's orientation table
  (empty in the record)." The papers would let `particle/three-jet-angular` be counted (its record does not carry the
  selection); the four-jet angles with errors would replace fitted colour factors by measured distributions in
  `particle/colour-factors`; HERA F2 is what an eval of scaling violations needs. `abelian-qcd` and `scalar-gluon`
  against the status quo. [data/hepdata-qcd-jets/PROVENANCE.md, evals/particle/colour-factors/README.md]
- **The Super-Kamiokande search for the proton decaying into a kaon and an antineutrino.** A second mode for
  `particle/proton-lifetime`; it is the dominant mode of supersymmetric unification and the existing two modes barely
  touch `susy-gut`. [evals/particle/proton-lifetime/README.md, theories/susy-gut/README.md]
- **The PRad paper itself, and Sick's analyses of electron scattering on the deuteron and the helion.** The radii are
  typed as quoted by other papers. [data/muonic-atoms/PROVENANCE.md]
- **Moseley's papers of 1913 and 1914.** The row `moseley` cites them from memory; they "are not in the uploads".
  [theories/moseley/README.md]

### cosmology, galaxies and gravity

- **Goldhaber et al. 2001 and Lewis and Brewer 2023** (supernova light curves; quasar variability to z about 4). Two
  further independent cases for `cosmology/supernova-time-dilation`, typed from the DES paper's introduction and not
  scored because "the originals are not on this machine". `tired-light` and `static-plasma-cosmology` against
  expansion. [evals/cosmology/supernova-time-dilation/README.md]
- **Hees et al. 2014, the Cassini measurement of the solar-system quadrupole.** `dynamics/solar-system-quadrupole`
  uses it as quoted by a later paper. [data/modified-gravity-tests/PROVENANCE.md]
- **The wide-binary velocities of Hernandez et al. (Gaia DR2), in bins with errors.** The paper that compares them
  with quantized inertia shows them in a figure and does not print them. `quantized-inertia`, `mond` and Newton.
  [theories/quantized-inertia/README.md]
- **The lensing maps of the Bullet Cluster.** Brownstein and Moffat fit them with the position of the centre free; "no
  eval here holds the maps". `mog-stvg` and the MOND-like rows. [theories/mog-stvg/README.md]
- **Sky maps and simulated skies for the rings of conformal cyclic cosmology.** The papers print significances, not a
  quantity with a value and an error; the README notes that such an eval would yield a p-value for the status quo's
  null hypothesis. [theories/conformal-cyclic-cosmology/README.md]

### matter

- **Resistivities and electron densities of the metals of `matter/drude-metals` from a handbook; one laboratory's
  infrared ellipsometry with stated errors** (the database has Olmon et al. 2012 for gold and Yang et al. 2015 for
  silver, without the errors). The free-electron model would then predict instead of being calibrated;
  `drude-free-electron`. [evals/matter/drude-metals/README.md]
- **Johnson and Christy, Phys. Rev. B 6, 4370 (1972) and 9, 5056 (1974), and Aspnes and Studna, Phys. Rev. B 27, 985
  (1983): the tables with their stated errors.** Also any measurement of n by refraction with k from transmission on
  the same sample. They would make `matter/kramers-kronig` count; `linear-response-causality`.
  [evals/matter/kramers-kronig/README.md]
- **For the triboelectric series**: the same plates measured in a second laboratory, or the authors' batch-to-batch
  spread; work functions (Kelvin probe) of the measured surfaces; the numbers behind the pairwise cross-checks of the
  2019 paper; the charge-exchange matrices of the 2025 study of identical samples as numbers. `work-function-rule`.
  The 2025 paper's full text and supplementary files are in the uploads
  (`14_europepmc-triboelectric-series-data/2025_identical-materials-triboelectric-series`) and were not opened
  ([UPLOADS_COVERAGE.md](UPLOADS_COVERAGE.md)). [evals/matter/triboelectric-series/README.md]

### for the rows from outside the mainstream

From their builder, as sent: "antihydrogen free-fall (ALPHA-g) for dirac-milne; the DES time-dilation width table
(github.com/ryanwhite1/DES-Time-Dilation); Hernandez et al. wide-binary bins; Weinstein's own GU paper, Mills's book or
a hydrino spectroscopy dataset, Heim/Dröscher–Häuser mass formula; a Pantheon+ light-curve-level table to reproduce the
timescape Bayes factor; Steinhauer/de Nova 2019 Hawking-temperature data with errors; Cornish–Moffat for the NGT
compact object (shadow)." What each would do: ALPHA-g decides `dirac-milne`, whose antimatter falls upward; the
width table is a machine-readable source for `cosmology/supernova-time-dilation`; a written account by the author
would replace the critics' reading in `geometric-unity`; a spectroscopy dataset or the mass formula would give
`hydrino-gutcp` and `heim-theory` a cell (they are out of scope everywhere); the light-curve table would let
`timescape` be scored against ΛCDM on its own ground; the Hawking-temperature data are the analogue-gravity eval of
section 4; Cornish and Moffat would give `moffat-nonsymmetric-gravity` a strong-field statement.

### what is in the uploads and unused

[UPLOADS_COVERAGE.md](UPLOADS_COVERAGE.md) lists the measured data that arrived and that no eval reads: Hong-Ou-Mandel
and quantum-eraser data, the jet cross sections at hadron colliders, the optical constants of about four thousand
materials, X-ray attenuation tables, Lande g factors and transition probabilities. Those need work, not new data.

### asked for in the builders' final messages, after the list above was merged

One line per builder, in the builder's words. What each would make possible is in the README of the row or pack named.

- **fluid5** (builder of fluid4d): cluster mass profiles; BTFR at z = 1-2 with gas masses; a B-mode r measurement; a BMV (gravity-mediated entanglement) experiment.
- **th-gravity** (modified-gravity rows and tests): Bullet cluster kappa and Sigma maps (Clowe et al.) for a no-dark-matter lensing test; Hernandez wide-binary bins.
- **th-qg** (quantum-gravity and unification rows): the Super-K p → K+ nubar paper and a lattice matrix-element table (to score SUSY GUTs on the mode that hurts them); LHC superpartner limits; Planck maps + simulations for the CCC statistics; the Froggatt-Nielsen, Koide, Starobinsky and Buttazzo et al. PDFs to retire the remaining 'from memory' notes.
- **pk-eras2** (second pass over the historical sources): Joule's 1850 paddle-wheel runs or Rowland 1879; Regnault's steam tables (with his calorie stated); Lummer-Pringsheim/Rubens-Kurlbaum spectra; Millikan 1913 Table XX typed from page images (58 drops); a scan of van der Bijl 1920 with tube characteristics; Richer's Cayenne pendulum log.
- **pk-libs** (off-the-shelf codes): the McKeon et al. 2004 paper and its table (to check the Oregon pipe-friction numbers and get errors), Princeton Superpipe, sphere drag and Strouhal data, a motion-capture pendulum or bouncing-ball record with measured restitution (to test integrators), single-experiment sound speeds and densities of liquids, ngspice and OpenFOAM sources in Uploads.
- **pk-zenodo** (Zenodo quantum records): the papers behind Zenodo 18234291 and 18833943 (so the layouts are documented and the hyperentangled HOM record can be built), and an independent measurement of photon indistinguishability for the quantum dot so that the no-laser HOM dip could be a prediction instead of the reference.
- **fork2** (builder of the fork): light-by-light scattering (ATLAS) and vacuum birefringence (PVLAS) for the fork's vacuum non-linearity (E5); the KMOS3D Tully-Fisher evolution as an eval; distance duality (SN + BAO at equal z); Phipps-Taylor hydrogen Stern-Gerlach; Einstein-de Haas g' for Fe and Ni with modern errors; a cluster mass eval.

## 6. For the harness

- A second, independent source for every typed number that now has one (the reviewer checked 270 against PDFs; about 20 came from memory).
- Any held-back data the owner can keep off this machine until a prediction is registered: the only complete protection against memorised answers.
