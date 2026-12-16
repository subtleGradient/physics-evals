# Data wish list

Written at the end of the third session (2026-12-15), replacing the list of sessions 1 and 2 (kept in git
history). It merges the wishes of every helper of the third session (docs/session3/*.md), the lead's notes,
theories/fluid4d/docs/WHAT_IT_WOULD_TAKE.md, the two documents of the fork of the Asymmetric Metric-Tensor
model (GAPS.md and QUESTIONS_FOR_THE_AUTHOR.md), the notes of docs/CLAIMS.md, and the evals that are shown
but not counted because something is missing.

How to read it:

- A wish names a dataset or a paper, the eval it would unlock or turn from "shown" into "counted", the rows
  of the board it would separate, and why what is already here was not enough.
- **Names, journal references and arXiv numbers of things that are NOT on this machine are from memory**
  (a helper's or mine) and need checking before anyone downloads by them. Numbers quoted in this file come
  from files of this repository, named where they are quoted.
- "Not on this machine" was checked by searching the file names of ~/Uploads and data/ (the method and its
  limit are at the end). "Figure only" means the number exists here only as a point in a plot, which the
  rules forbid reading by eye.
- Machine-readable tables (csv, tsv, FITS, HEPData YAML) with covariance matrices are worth ten PDFs. The
  paper as a PDF is still wanted, for page references and for the error model.

## 1. Top ten, by what each would decide

Ordered by how many rows the measurement would separate and by whether the board has nothing else that can.
Items 2, 5, 7 and 8 need two or more sectors of physics in one calculation, which is what the board lacks
most.

| | what to supply | eval it unlocks or turns counted | rows it would separate | why what is here was not enough |
|---|---|---|---|---|
| 1 | **Gaia DR3 wide binaries, per binary**: the catalogues behind Chae 2023 (arXiv:2305.04613) and Banik et al. 2024 (arXiv:2311.03436), with the cuts each applied | `galaxies/wide-binaries-chae2023` and `galaxies/wide-binaries-banik2024` are both shown and not counted. With the catalogues, one counted eval with one selection and one stated model of hidden companions | Newton and general relativity against every law with an acceleration scale: `mond`, `fluid4d` (its boost has no free number: FAIL at 10.9σ against Banik, TENSION at 4.7σ against Chae, per WHAT_IT_WOULD_TAKE.md item 0), the fork (question 16 for its author), `quantized-inertia` | Both papers are here as PDFs (Uploads/02b and 02a, mond-aqual), and only their summary numbers are typed (data/wide-binaries). Neither catalogue is here. The two reductions of one catalogue disagree by more than ten standard errors, so counting either would choose the verdict. |
| 2 | **White dwarfs with masses and radii measured without a mass-radius relation**: Sirius B and Procyon B (Bond et al. 2015, 2017), 40 Eridani B, eclipsing binaries (Parsons et al. 2017) | `cross/white-dwarf-mass-radius`: a slot that is skipped on every run. Fill data/white-dwarfs/measured.yaml from TEMPLATE.yaml; it is counted once a second reader has re-read every typed value | Any row that lacks one of gravity, special relativity or the exclusion principle. The fork prints a limiting mass (1.31 solar masses, its Cheat Sheet L2002) that is registered as an untested prediction; `fluid4d` has one of the two sectors | The only white-dwarf file here is the Gaia catalogue of Gentile Fusillo et al. 2021 (Uploads/31_vizier-catalogs-wd-kross-slacs), whose masses are computed from a mass-radius relation, which is the thing under test. |
| 3 | **Mass and gas profiles of galaxy clusters** to 1 to 2 Mpc (X-COP: Eckert et al. 2022; or lensing masses with gas and stellar masses of the same clusters), and the convergence and surface-density maps of the Bullet cluster as files (Clowe et al. 2006) | new `galaxies/cluster-rar` and `galaxies/bullet-offset` | `lambda-cdm` against `mond`, `verlinde-emergent`, `superfluid-dark-matter`, `mog-stvg` (its authors name the Bullet map as the deciding test) and `fluid4d` (its law gives 2.1 to 4.6 times the visible mass where the cosmic ratio is 5.25; the row's own document expects it to fail) | No cluster profile is on this machine. The Bullet maps exist only as figures in the MOG paper on that cluster (Uploads/02c, mog-stvg/test__astro-ph_0702146.pdf). |
| 4 | **Planck 2018 binned TT, TE, EE and lensing band powers with their covariance** (the Planck Legacy Archive power-spectrum files) | new `cosmology/cmb-peaks`. It would also put data under the two Planck evals that are shown and not counted because they are one more number from the same likelihood (`cosmology/dark-energy-density`, `cosmology/planck2018-radiation-density`) | `lambda-cdm` against every row without cold dark matter at the third acoustic peak; `aest` (its own spectra are figures only); `timescape`, `dirac-milne`. The `eng-camb` row would do work no closed formula can | Only summary parameters of the Planck papers are typed (data/planck-2018, planck-2018-neff, planck-2018-dark-energy). No band-power file is here. |
| 5 | **Nuclear reaction rates for the first minutes**: the rate tables of a public nucleosynthesis code (PRIMAT or PArthENoPE, or NACRE II), and the abundance papers themselves (Cooke, Pettini and Steidel 2018; Aver, Olive and Skillman 2015; Peimbert et al. 2016; Izotov et al. 2014) | `cross/primordial-helium` (counted; sectors cosmology, nuclear, particle) loses its `approximate` flag; a new deuterium eval; lithium as the status quo's honest failure | `milne`, `rh-ct`, `dirac-milne` and `strained-spacetime` could be computed at the eval's baryon density instead of declining; any row with a different early expansion rate | No rate table is here. The helium and deuterium values are typed second-hand from Sec. 7.6.1 of Planck 2018 VI (data/primordial-abundances/PROVENANCE.md). |
| 6 | **Rotation curves at redshift 1 to 2.5 that reach the flat part, with measured gas masses and sizes**: the tables of Wuyts et al. 2016 (sizes, inclinations, bulge fractions, velocity errors), CO or dust gas masses, the outer curves of Genzel et al. 2017 and 2020 and Lang et al. 2017 | `galaxies/kmos3d-peak-speed` (counted) gets per-galaxy errors and measured gas; a new eval on the outer slope | Whether the acceleration scale changes with epoch: the fork's a0/(1+z) against its own a0(1+z) (question 6), `mond` (constant), `fluid4d` (constant, tied to Λ; contradicted by its own pre-committed rule at z < 1.2), `quantized-inertia` (v⁴ proportional to 1+z), the halo recipe of the status quo | The KMOS3D tables here give peak speeds with a median error and gas masses from scaling relations, not measurements (docs/session3/pk-kmos.md). Genzel et al. 2020 is here as a PDF (Uploads/19_reference-pdfs-2/.../2006.03046.pdf) and its tables were not opened: that is work, not a wish. |
| 7 | **Gravity acting on quantum probes, as numbers**: Colella, Overhauser and Werner 1975; the qBounce levels of neutrons; Peters, Chung and Chu 1999 (atoms against a falling corner cube); the dual-species atom interferometers (Schlippert 2014, Zhou 2015, Asenbaum 2020) | a second and third eval beside `cross/big-g-matter-wave` (counted; sectors gravity and quantum), for example `cross/gravity-phase` | General relativity alone and the Standard Model alone are both out of scope; every continuum row must say how a matter wave falls | The comparison exists here only as one point in a figure (arXiv:1403.7377, Fig. 1, in Uploads/03a). |
| 8 | **Black-body spectra with errors**: the isotherms of Lummer and Pringsheim (1899 to 1901), the residual-ray measurements of Rubens and Kurlbaum (1900), Kurlbaum 1898 and Westphal 1912 for the total emission; or one modern radiometric value of the Stefan-Boltzmann constant with an error budget, from before 2019 | `electromagnetism/blackbody-radiation-constants` (sectors thermal, quantum, electromagnetism) from shown to counted, and a test of the shape of the spectrum | Planck's law against Wien's and Rayleigh's, which differ by tens of per cent in shape and by a few per cent in the two constants scored today | The uploads hold Planck's books, which summarise the measurements without errors. The error model was widened once after a first run, so the eval is shown and not counted. |
| 9 | **An interference pattern as a table with errors**: the electron counts per detector bin of Bach et al. 2013, molecule counts of the Vienna gratings (visibility against mass or collision rate), or neutron interferometry; and bounds that separate collapse models from quantum theory (spontaneous heating or X-ray emission, LISA Pathfinder noise) | a double-slit eval and a decoherence eval in the quantum pack. The owner asked for the first and it could not be built | Quantum theory against the collapse rows (`diosi-penrose`, `csl`, `csl-adler`) | Figures only: the electron data in Uploads/17 are TIFF images plus simulations, the eraser kit has PNG pictures, and Bach 2013, Juffmann 2012, Shayeghi 2019 and Kim 2000 print plots. Nothing was read by eye. |
| 10 | **Two papers of 1991**: L3, Phys. Lett. B 263, 551 (behind HEPData ins315954), and OPAL, "Measurement of three-jet distributions sensitive to the gluon spin" (behind ins317142) | `particle/three-jet-energy-sharing` from shown to counted, or rebuilt on the OPAL distributions | A spin-one gluon against a scalar gluon, on the data that settled it | The HEPData records are here (data/hepdata-qcd-jets) but do not say to what level the means are corrected nor how the jets are defined, so the eval does not know exactly what it asks. |

The cheapest wins, one document each: item 10; the source papers with measured uncertainties for the Landé
factors of mercury (`atomic/mercury-lande-g` from shown to counted); a radiometric
Stefan-Boltzmann value (item 8); the Supplemental Material of Lee et al. 2020 (section 2, gravity); the
published version with source data of Muñoz de Nova et al. 2019 (section 2, matter).

## 2. By pack

Each line: what is wanted, then what it would change. "Open from the earlier list" marks a wish carried over from the versions of this file in git history. A struck line was satisfied by the uploads of the third session; the eval that now uses the data is named.

### Satisfied since the list was first written

Only evals added after the first version of this list (git 0025975) are named.

- ~~Bell tests, loophole-free~~: `quantum/bell-photons-innsbruck-1998`, `quantum/bell-photons-nist-2015`, `quantum/bell-atoms-munich-2016`, `quantum/ghz-four-photons-2003` (counted); `quantum/bell-spins-delft-2015` (shown). What is still wanted is under "quantum".
- ~~COBE FIRAS monopole spectrum~~: `cosmology/cmb-spectrum-firas` (from the table of Fixsen et al. 1996, data/firas-monopole).
- ~~Supernova time dilation~~: `cosmology/supernova-time-dilation` and `cosmology/supernova-spectral-aging`. ~~The Tolman test~~: two evals, both shown and by the reviewer's condition never to be cited as a refutation of either side.
- ~~Short-range tests of the inverse-square law~~: `gravity/short-range-inverse-square` (two numbers; the curves are figures, see "gravity").
- ~~Muon g-2~~: `particle/muon-anomaly`. ~~Neutrino oscillation parameters~~: `particle/neutrino-oscillations` (Table 1 of NuFIT 6.0). ~~Z-pole observables~~, in part: `particle/z-pole-tau-polarization`, `particle/muon-pair-asymmetry`. ~~PDG listings~~, in part: `particle/lepton-universality`, `particle/regge-trajectories`, `particle/tau-mass`.
- ~~Proton-decay limits; a collapse-model bound~~: `particle/proton-decay-superkamiokande`, `quantum/collapse-radiation-gran-sasso`, and `particle/neutrality-of-matter-sf6`.
- ~~The Cassini bound on the external-field quadrupole~~: `dynamics/saturn-external-field-quadrupole`.
- ~~Tests of general relativity with gravitational waves~~, in part: `dynamics/gw-graviton-mass`.
- ~~Classical ether tests~~, in part: `electromagnetism/fizeau-drag-1886`, `electromagnetism/stellar-aberration-1729`.
- ~~Rotation speeds at redshift 0.6 to 2.5~~: `galaxies/kmos3d-peak-speed` (item 6 above says what it still lacks). ~~Gravity on atoms~~, in part: `cross/big-g-matter-wave`. ~~Primordial abundances~~, in part: `cross/primordial-helium`.

### atomic

- Measured uncertainties for the Landé factors of mercury (the source papers behind the NIST table). `atomic/mercury-lande-g` is shown only: the table prints no errors, the error used is invented, and with it no row can pass.
- Lifetime measurements of sodium 3p (the papers behind the NIST reference codes T6617, T6568, T6567) and the definition of NIST's accuracy grades. A two-sector eval (quantum and electromagnetism); Lorentz's classical oscillator is an instructive near miss. The table here does not say whether its transition rates are measured or calculated.
- A table of measured Zeeman splittings of lines with their fields (cadmium 643.8 nm, sodium D, mercury 546.1 and 253.7 nm). No measured splitting is on this machine, although the folder is named for Zeeman.
- Level tables of lithium and the heavier alkalis (K, Rb, Cs), and NIST tables with Landé factors for atoms with many measured values.
- A Franck-Hertz curve as numbers, for mercury and neon, with stated errors. `atomic/franck-hertz-1914` rests on the 1914 paper.
- Measured Lyman-series wavelengths of hydrogen-like ions. `atomic/hydrogenlike-ionization` and `atomic/heliumlike-ionization` are shown only because no target in them is a measurement.
- Directly measured transition frequencies (1S-2S, 2S-2P) and Lamb shifts of heavy hydrogen-like ions. Open from the earlier list.
- Tabulated Hartree-Fock orbital energies (Clementi and Roetti 1974), so that the check of the status quo's sodium module does not rest on memory.
- Not a wish: the proton-radius and muonic-atom papers are on this machine and unused (section 5).

### cosmology

- Planck band powers (item 4). A compilation of the growth rate fσ₈(z) and the weak-lensing amplitude S₈ (KiDS, DES): the status quo's second tension, and the test of gravity on cosmological scales. Open from the earlier list.
- The Hubble constant without the distance ladder or the microwave background (TRGB and JAGB, lens time delays, the GW170817 siren). Open from the earlier list.
- For `timescape`: Heinesen et al. 2019 (the BAO scale re-extracted in its geometry), Duley, Nazer and Wiltshire 2013 (its early-universe solution), supernova light-curve parameters without bias corrections made in a ΛCDM fiducial, and H0 by direction and depth (Cosmicflows-4, or Pantheon+ with positions).
- The dark-energy density at several epochs, or DESI's w0-wa posterior as a table, for `causal-sets`, `superfluid-vacuum` and `swampland-quintessence`. The expansion rate at z = 5 to 20 for `strained-spacetime`.
- A published covariance between the Sloan and DESI BAO measurements. Without it `cosmology/sdss-eboss-bao` stays shown.
- The history of the helium problem (Alpher, Bethe and Gamow 1948; Hayashi 1950; Alpher, Follin and Herman 1953; Hoyle and Tayler 1964), so that two famous misses can be rows that fail `cross/primordial-helium`.
- Ages of the oldest stars. Open from the earlier list.

### cross (evals that need two sectors in one calculation)

- Items 2, 5 and 7 of the top ten.
- Neutron-star masses and radii (NICER for J0030+0451 and J0740+6620; the two-solar-mass pulsars): general relativity with nuclear matter. Open from the earlier list.
- For an absolute version of `cross/big-g-matter-wave`: the source-mass paper (Lamporesi et al., Rev. Sci. Instrum. 78, 075109), the analysis paper (Prevedelli et al., Phil. Trans. A 372, 20140030) and the Raman wavelength of rubidium. Later measurements of G (the two HUST results of 2018; Fixler 2007, Lamporesi 2008).
- A ring-laser paper that prints the measured beat frequency with the ring's area, perimeter, wavelength and orientation, or Michelson and Gale 1925. The GINGERINO paper here (arXiv:2003.11819) prints its mean frequency only in figure legends and calibrates against the Earth's rotation rate.
- Pound and Rebka 1959, 1960; Pound and Snider 1964, 1965. They would join `gravity/gravitational-redshift`.
- Thermal noise of a resistor (Johnson 1928, Nyquist 1928) and a measurement of Landauer's limit (Bérut et al. 2012): thermal and electromagnetic physics in one formula, and the two "physics of computing" evals that would be real tests.
- The width of the 511 keV annihilation line in a known metal with the detector resolution: annihilation and the electron gas in one calculation.

### gravity, dynamics, lorentz

- The Supplemental Material of Lee et al. 2020 (arXiv:2002.11761): 95 torques and the limits for each sign. `gravity/short-range-inverse-square` goes from two numbers to a curve, which is where `large-extra-dimensions-add-1998` and any row with a new short-range force are tested. The exclusion curves of both Eöt-Wash papers are figures only.
- Adelberger et al. 2007 (power-law limits from the 2006 data) and the review of Adelberger, Heckel and Nelson 2003, which would also remove a "from memory" on the strength for compact dimensions.
- The triple system PSR J0337+1715 (Archibald et al. 2018; Voisin et al. 2020): the sharpest strong-field test of free fall, absent here except as a citation.
- The timing papers of the pulsar and white-dwarf binaries (Freire et al. 2012, Antoniadis et al. 2013, Lazaridis et al. 2009, Bhat et al. 2008), for `dynamics/pulsar-white-dwarf-orbital-decay`.
- The posterior samples behind Table VII of the LVK paper of data/lvk-gwtc3-dispersion, so that all eight dispersion powers can be scored with their correlations (seven are asked unscored today).
- Hees, Folkner, Jacobson and Park 2014 (Phys. Rev. D 89, 102002): the Cassini measurement behind `dynamics/saturn-external-field-quadrupole` is typed from a later paper that quotes it.
- The S2 star (GRAVITY 2018, 2020), LAGEOS and LARES frame dragging, the Casimir force (Lamoreaux 1997, Decca 2007). Open from the earlier list.
- Trouton-Noble and Kennedy-Thorndike, for the ether rows. Open from the earlier list.
- Ephemeris kernels (JPL DE440 or DE421), so that `gravity/mercury-perihelion` could ask for the whole observed advance and the N-body rows would have work to do.

### electromagnetism and the history evals

- Item 8. Bradley's and Roemer's own papers (Phil. Trans. 1729; Journal des Sçavans 1676): `electromagnetism/stellar-aberration-1729` rests on Newton's "seven or eight minutes" and a lecture of 1893.
- Joule 1850 and Rowland 1879 with their error estimates, and Regnault's specific heats, for a mechanical-equivalent eval. Only Planck's summary is here.
- Einstein and de Haas 1915, Barnett 1917 to 1925, and a review table of the gyromagnetic factor of iron, cobalt and nickel with errors (Scott, Rev. Mod. Phys. 34, 102), for `electromagnetism/gyromagnetic-barnett-1915`. Barnett-effect data for gadolinium, terbium and dysprosium as numbers (arXiv:2211.02241 shows figures only).
- Compton's second paper (Phys. Rev. 22, 409) and Zeeman's Fizeau measurements of 1914 to 1916, which separate Lorentz's dispersion term from Fresnel's formula. The scan of Michelson and Morley 1886.
- Sarasin and de la Rive 1893, to replace the exhibit `electromagnetism/hertz-wave-speed-air`. Austin's 1911 radio measurements over sea water, for a Marconi-era eval.
- Richardson's and Langmuir's tables of thermionic current; a measured diode characteristic at a known temperature.
- Davisson and Germer, the counts of Geiger and Marsden, Coulomb: named by the owner, in none of the folders.
- Triboelectricity: work functions measured on the same samples that were charged. Without them `electromagnetism/triboelectric-sign-inorganic` tests the literature as much as the rule.
- An independent error budget for Faraday's volta-electrometer, for an eval of the atomicity of charge from his electrolysis numbers, which are here.

### galaxies

- Items 1, 3 and 6.
- The machine-readable Table 1 of Mistele et al. 2024 with its covariance and the mean redshift and stellar mass of each bin; lensing profiles beyond 3 Mpc; the galaxy velocity function or stellar mass function. `fluid4d` alone predicts a break at a radius set by a budget (WHAT_IT_WOULD_TAKE.md item 1). A ΛCDM mock of the same stacked signal, so that the status quo answers instead of an extrapolated halo recipe.
- The lensing acceleration relation split by lens redshift, for the same question as item 6.
- Dwarf spheroidals and ultra-diffuse galaxies (velocity dispersions; DF2, DF4): every galaxy eval today is a rotating disc, a lens or a pair of stars. Open from the earlier list. For `verlinde-emergent` the papers on isolated dwarfs and on the perihelion are here (Uploads/02a, verlinde-emergent/crit__1706.00785.pdf and crit__1702.04358.pdf) and no eval was built from their tables: work, not a wish.
- A later paper of the MOG authors with the rule for its two scales, so that `mog-stvg` can be updated; a printed solution of `aest` beyond its transition radius, and its post-Newtonian parameters.
- Rotation curves at redshift 4 to 5 with masses that do not come from the same dynamics (Rizzo 2021, Roman-Oliveira 2023, Lelli 2021). Open from the earlier list.

### matter

- Raw measurements of water and steam: saturation pressures and separately measured latent heats, measured sound speeds and densities with uncertainties (NIST ThermoML holds such data). `matter/water-sound-speed` and `matter/water-clausius-clapeyron` are shown only, because their table is computed from one fitted free energy and cannot disagree with thermodynamics.
- The error bars of the two Roskilde papers, for `matter/glass-maxwell-loss-peak`: its error model was set after the ratios were seen.
- Muñoz de Nova et al., Nature 569, 688 (2019), published version with Methods and source data; Kolobov et al., Nature Physics 17, 362 (2021). The preprint here (arXiv:1809.00913) prints the predicted temperature in the text and the measured one in figures. It would be the laboratory test of "space as a flowing medium".
- Freilich et al., Science 329, 1182 (2010) with supplement: the measured precession frequencies, so that `matter/bec-vortex-dipole` no longer divides a measurement by a calculation; and the origin of its interaction constant.
- Raw displacements for the Brownian-motion eval (`matter/brownian-ne-fletcher-1911` is shown: its nine values were reduced with the law under test). Densities of the solid noble gases.
- Superfluid helium (roton spectrum, second sound, critical velocity); pipe friction against Reynolds number; elastic constants against sound speeds; critical exponents. Open from the earlier list.
- For the four optical evals (`matter/helium-refractivity-1976`, `matter/noble-liquids-clausius-mossotti-1969`, `matter/noble-condensed-dispersion-1969`, `matter/gas-dispersion-vacuum-uv-1976`), which are shown and not counted because no file prints an uncertainty: the original papers with their tables and stated errors. Smith, Huber and Parkinson, Phys. Rev. A 13, 1422 (1976) (refractivities of H2, He, O2, CO, Kr at 168 to 288 nm); Sinnock and Smith, Phys. Rev. 181, 1297 (1969) (refractive indices of the condensed inert gases, with the densities they used, solids included); the gas-phase sources Larsén, Z. Physik 88, 389 (1934), Koch (1949) as tabulated by Leonard, At. Data Nucl. Data Tables 14, 21 (1974), Mansfield and Peck, J. Opt. Soc. Am. 59, 199 (1969) and Bideau-Mehu et al., JQSRT 25, 395 (1981) with their measured points rather than fitted formulas. The refractiveindex.info database gives transcribed values and no errors.
- For the optical questions that could not be built from that database: the DC resistivity of a metal measured on the sample whose infrared n and k are tabulated (Drude, Hagen-Rubens); a measured normal-incidence reflectance next to independently measured n and k (Fresnel); n and k of one sample measured independently of each other over a wide band (Kramers-Kronig). Details in docs/session3/pk-optics2.md.
- A note for the lead, not a wish (corrected after the reviewer's ruling of the third session): the four optical evals are shown, not counted, so the pack still has no counted eval on measured data, and the notes of `matter/bec-vortex-dipole` and `matter/glass-maxwell-loss-peak` (which wait for three measured evals in the pack) remain true as written.

### mechanics

- Measurements in the domain of the game-engine rows: a measured pendulum, a collision with its coefficient of restitution, a rolling or sliding body. The engines were asked about planets only because the board has nothing in their own domain.

### nuclear

- `nuclear/neutron-skin` is shown only: two numbers with errors of 25 to 30 per cent, which a blind draw passes about one time in 24. The PREX-II and CREX papers are here (Uploads/35_reference-pdfs-3). Wanted: the charge densities, so that the eval can ask for the measured weak form factor and not the model-dependent radius, and more nuclei (the antiprotonic-atom skins of Trzcinska et al. 2001; dipole-polarizability skins).
- AME2003 and AME2012, for a true extrapolation holdout of mass formulas. Open from the earlier list. The neutron lifetime, beam and bottle. Open from the earlier list.
- Matrix elements or hindrance factors would be needed before odd-mass alpha emitters or beta decay can be asked; no row computes them.

### particle

- Item 10. Structure-function tables F2(x, Q²) of the proton and deuteron (BCDMS, NMC, SLAC, HERA): the owner asked for scaling violations, and the uploads hold jets and fitted parton distributions, not F2. The NMC and E866/SeaQuest tables behind the sea asymmetry of `particle/parton-sums`.
- The ARGUS 1987 paper (behind ins248655), whose record does not state the scale of its strong coupling. Lattice values of the quark momentum fraction with errors.
- The LEP electroweak working group's final report with its correlation matrix; Higgs signal strengths and couplings (ATLAS and CMS combinations); lattice light-hadron masses and the FLAG averages. Open from the earlier list.
- The TWIST papers (correlations of the muon-decay parameters); LHCb's 2022 result on lepton universality in B decays; PDG listings of the tensor candidates, for `particle/glueball-candidates` (shown: no meson has been identified as a glueball).
- NuFIT's χ² tables and single-experiment results (Daya Bay, KamLAND, T2K, NOvA); KATRIN and double-beta limits. Open from the earlier list.
- Limits with counts: electron electric dipole moment, direct dark-matter searches, superpartner mass limits as tables. Open from the earlier list. A nucleon-decay review tabulates limits without counts, which cannot be scored.
- LEP event-shape and jet-rate tables with their correction level stated, so that the `eng-pythia8` row can be compared at hadron level.

### quantum

- Item 9. The NIST 2015 time tags of the published run and the paper's Supplemental Material: the hdf5 folder here holds one file (a training run in a folder dated 2015_09_18), so the coincidences of the published run cannot be recounted here and the other five runs cannot be scored with inputs that describe them.
- The Delft event tables of both runs (Hensen et al. 2015, 2016; public). `quantum/bell-spins-delft-2015` is shown only because the first run alone decides nothing at three standard deviations.
- The counts of Giustina et al. 2015: the paper here gives a p-value only.
- **The description or paper of the quantum-dot deposit (Zenodo record 18234291; a minute to fetch)**: its four histograms are now `quantum/photon-antibunching-quantum-dot` and `quantum/hong-ou-mandel-quantum-dot`, both shown and not counted because no file here says what was measured (repetition rate, interferometer layout, polarisation of each run, what "with laser" means, the date). With it the antibunching eval can be counted; a run with crossed polarisations would give the Hong–Ou–Mandel visibility from data alone. Also the Innsbruck time tags in a documented format; independent state characterisation for Munich.
- Bell tests with settings from distant quasars, for `superdeterminism` (the BIG Bell Test, with human choices, is here and was not built: section 5); triple-slit bounds on the Born rule.

### radiation

- Spectra of single-line sources with a stated geometry (caesium-137, manganese-54, zinc-65, sodium-22, yttrium-88, thorium for 2615 keV). `radiation/compton-edge-hpge` has one number because one line dominates one sample spectrum; five lines would test the energy dependence where the Newtonian and the relativistic calculation part.
- A Compton coincidence run: energy of the scattered photon against angle, as a table with errors.
- Measured photon attenuation coefficients (a compilation of narrow-beam measurements; Saloman and Hubbell 1986). `radiation/compton-cross-section-xcom` is shown only: its targets are a calculation.
- Output of a relativistic atomic-structure code with its method stated, for inner-shell holes: the status quo is out of scope on `radiation/k-alpha-x-ray-lines` only because that calculation is not in the repository. Whether it may carry such a table as a declared borrowed number is the lead's decision.
- Primary measurements of crossover and cascade gamma energies with covariance: the evaluated table cannot test nuclear recoil because its crossover energies are derived from the decay scheme.

### For single rows (the measurement each theory's own sources name)

- The fork and its author: nothing new is needed for questions 1 to 4 and 11; the measurements are on the board. Questions 6, 8 and 16 are items 6 and 1 above and a direct test of distance duality (supernova and BAO distances at the same redshift). Seventeen questions for the author are in theories/asymmetric-tensor-fork/docs/QUESTIONS_FOR_THE_AUTHOR.md; answers to them are worth more to that row than any dataset.
- `fluid4d`: items 1, 3 and 6 and the lensing profiles under "galaxies" (its four deciding measurements, in its own order).
- `quantized-inertia`: a statement by its author on light bending; the papers it cites for high-redshift discs. `dirac-milne`: the free fall of antihydrogen. `hydrino-gutcp`: Mills's own text (only a critique is here). `geometric-unity`: the author's manuscript. `e8-lisi`: a lifetime formula, which the theory does not have. `wolfram-model`: a rule.
- `causal-sets`: limits on spontaneous heating of cold gases. `logarithmic-nonlinear-vacuum`: the cosmic-ray spectrum at the highest energies. `lerner-static-euclidean`: nothing further; the time-dilation evals decide it.
- Rows that were asked for and not written for want of a source that states a formula: f(R), chameleon and fuzzy or self-interacting dark matter, early dark energy, steady state, conformal cyclic cosmology, Heim theory, a zero-point row with a supersymmetric or electroweak cutoff, stochastic electrodynamics (per th-modgrav, th-outsiders, th-qg and pk-quantum).

## 3. Papers that would turn a claim cited from memory into a page reference

In docs/CLAIMS.md 75 lines carry the words "from memory" and 170 the words "our reading". The sources below would let a
reader replace them by quotations. The first group needs no upload, only a reader.

**Already on this machine, by file name, and not yet read for the claims** (that each file is the paper
named is inferred from its arXiv number and folder, and must be confirmed by opening it):

| row | file | what to look for |
|---|---|---|
| `verlinde-emergent` | Uploads/02a.../verlinde-emergent/src__1611.02269.pdf | entanglement as the starting point; whether the scale follows H(z). CLAIMS.md says Verlinde is known "through Brouwer et al. and otherwise from memory" |
| `superfluid-dark-matter` | Uploads/02c.../superfluid-dark-matter/src__1507.01019.pdf and src__1506.07877.pdf | clusters, vortices |
| `asymptotic-safety` | Uploads/04a.../asymptotic-safety/src__0912.0208.pdf, src__hep-th_9605030.pdf, rev__1810.07615.pdf | the desert assumption; the fall of the effective dimension near the Planck length |
| `conformal-gravity` | Uploads/02a.../conformal-gravity-mannheim/rev__astro-ph_0505266.pdf | lensing and cosmology claims; the consistency of the quantum theory |
| `teves` and `aest` | Uploads/02c.../teves-aest/src__astro-ph_0403694.pdf | the theory's own statement on causality |
| `mond` | Uploads/02a.../mond-aqual/rev__1112.3960.pdf | the external field effect and the cluster shortfall, both "from memory" today |
| `loop-quantum-gravity` | Uploads/04a.../lqg-lqc/rev__1012.4707.pdf, rev__1108.0893.pdf | the bounce |
| `string-theory` | Uploads/04b.../string-m-theory/src__hep-th_9503124.pdf, src__1806.08362.pdf | the count of dimensions |
| `ether-lorentz` | Uploads/20_wikisource-original-papers/Electromagnetic_phenomena.html | Lorentz 1904 |

**Not on this machine** (searched by author name and arXiv number):

- M. Milgrom, Astrophys. J. 270, 365 (1983): the reference of the `mond` manifest, content recalled from memory.
- F. Melia and A. Shevchuk, arXiv:1109.5189 (`rh-ct`: what its fluid is made of).
- J. Polchinski, String Theory (1998), and Damour and Polyakov (1994), for `string-theory`. C. Rovelli and L. Smolin, Nucl. Phys. B 442, 593 (1995), and Rovelli (2004), for `loop-quantum-gravity`.
- P. D. Mannheim and D. Kazanas (1989). J. Larmor, Aether and Matter (1900); MacCullagh (1839); FitzGerald (1880), for `maccullagh-ether` and the other ether rows. Dicke (1957) and Puthoff (2002), for `polarizable-vacuum`.
- D. Bohm, Phys. Rev. 85, 166 and 180 (1952); J. S. Bell, Rev. Mod. Phys. 38, 447 (1966); G. 't Hooft, The Cellular Automaton Interpretation of Quantum Mechanics (2016); Hossenfelder (2011), for `pilot-wave` and `superdeterminism`.
- Starobinsky (1980); Mukhanov and Chibisov (1981). Chevallier and Polarski (2001); Linder (2003). Kamenshchik, Moschella and Pasquier (2001); Bento, Bertolami and Sen (2002).
- Dimopoulos and Georgi (1981); Dimopoulos, Raby and Wilczek (1981); Okada, Yamaguchi and Yanagida (1991). Koide (1982, 1983); Froggatt and Nielsen (1996); Harrison, Perkins and Scott (2002). Weinberg (1979) and his Quantum Theory of Fields.
- Chandrasekhar (1931, 1935), for `stellar-structure` and the white-dwarf slot. Textbooks cited from memory for the parts of the status quo: Misner, Thorne and Wheeler; Landau and Lifshitz, Statistical Physics.
- Gamow 1967 and Dyson 1967 (Phys. Rev. Lett. 19), for the historical row `gamow-1967-varying-charge`.
- A history of nuclear and particle physics with dates: about thirty "discovered" dates between 1925 and 1975 in the eval manifests are from memory (docs/session3/pk-eras.md), and they decide which era an eval is counted in.

## 4. Harness wishes

None of these was done in the session; each names who asked.

1. **One profiled common offset per eval, or per declared group of cases, for scalar cases** (pk-kmos; on the lead's list). A systematic common to all cases could then be scored as common. Today it is reported beside the score.
2. **`scoring.kind: poisson`** (pk-limits): a case carries observed counts and expected background, the theory its expected signal, and the score is the likelihood ratio against the best non-negative signal. Exact for `particle/proton-decay-superkamiokande`. The lead ruled against changing that eval's rule after its numbers were seen; the wish is for future evals.
3. **A one-sided residual** (pk-limits): charged only when the prediction exceeds the target. Right for `quantum/collapse-radiation-gran-sasso`, where the background is a lower bound.
4. **A word on the page for PARTIAL cells** (one case of an eval answered, one not).
5. **A joint compressed likelihood of BAO and supernovae**, so that one expansion law is scored once and not once per survey (asked for the fork, earlier list).
6. **A test that runs docs/session3/claims_table.py** (claims-existing), so that a refit of a density or of H0 cannot leave stale energy shares in eleven manifests. The page shows only the first two untested predictions of a row and none of the notes.
7. **A check that every module of the status quo is assigned to a part** (parts-2): a module added later shows as "not yet assigned" until someone adds a line by hand.
8. **An interface for a row to state its own post-Newtonian phase coefficients** (pk-gravity2b), so that Table VI of the LVK paper, which is here, could become an eval.
9. **Unit tests for the counting code of the Bell evals**, and the typed Munich tables in the repository so that the check against the paper is a script and not a reading by eye (pk-quantum).
10. **Held-back data**: anything the owner can keep off this machine until a prediction is registered is the only complete protection against memorised answers. A second, independent source for every typed number. Both open from the earlier list.
11. **Software the owner would have to install** (th-engineering): libxsmm and libGLU (PyFR starts and then stops for want of them); a Fortran compiler with MPI, or conda (opens CLASS as an independent check of CAMB, Clawpack, Dedalus); builds of LHAPDF and Rivet, whose sources are in Uploads/13 and were not built.

## 5. Uploads we did not use, and why

A folder counts as used if its name appears in a provenance file under data/, in an eval or in a theory.
~/Uploads has 74 folders: 14 of Lean and mathematics and 60 others. Of the 60, the ones not used or used only in part are below.

**Out of scope of a physics board, in one line:** the Lean and mathematics folders (01_lean-toolchain,
03_lake-packages, 04_mathlib-cache, 06_alpoge-riemann-hypothesis, 07_openai-NavierStokesAndEuler,
08_openai-ten-proofs, 09_anthropics-formal-math, 10_lsernau-grh-lean, 11a, 11b and 11c_openai-math,
14_lean-learning-docs, 23_lean-comparator-sources, 34_openai-navier-stokes-papers) hold proofs and proof
tools, not measurements. The toolchain was used for the row `bohr-lean` and for the machine-checked derivations of `fluid4d`; nothing else in them was opened.

**Not used at all:**

- `04_hepdata-exotic-hadrons-glueballs` (99 files: X(3872), charged charmonium-like states, pentaquarks, WA102). No row predicts the mass of an exotic hadron with an error, and the reviews give none (pk-hadrons), so an eval would rank nothing.
- `11_arxiv-subatomic-data-papers` (16 PDFs: Fermilab muon g-2 of 2025 and the final report, the 2025 theory white paper, MuLan, the Mainz and PRad proton radii, muonic hydrogen, deuterium and helium, CODATA 2022, three lattice glueball spectra, BESIII X(2370)). Used late in the session: the three muonic Lamb-shift evals of the atomic pack (`atomic/muonic-hydrogen-lamb-shift`, counted; the proton-radius puzzle by radius source and muonic helium-3, shown) are typed from it, and the muon-anomaly eval's numbers were checked against the Fermilab letter and the white paper and found identical. Still unused: MuLan, the lattice glueball spectra (predictions, not measurements: they do not make `particle/glueball-candidates` countable) and BESIII X(2370).
- `22_google-patents-electricity-radio-computing` (64 files). Patents print figures and specifications, not measured physics. The exception may be the Fermi-Szilard reactor patent (US 2,708,656), a 6.6 MB scan that was not read: it is the one document here likely to hold measured nuclear numbers of the 1940s, an era the board leaves nearly empty.
- `31_vizier-catalogs-wd-kross-slacs-27762f08`: a second copy of folder 31; the files differ only in a contact line of the header.
- `24_landrun-sandbox-sources`, `25_python-wheels-cp312-linux-x86_64`, `13_pythia8318-rivet4.1.5-sources`: software, not data. The first is the source of the sandbox the harness names. The engineering rows installed their packages from PyPI (docs/ENGINEERING.md), where the wheel of Pythia 8.317 was enough; Rivet was not built. Rivet's reference data for the OPAL four-jet angles would give an eval on the distributions behind `particle/colour-factors` (a day's work on matrix elements, per pk-qcd).

**Used in part; what was left and why:**

- `31_vizier-catalogs-wd-kross-slacs`: SLACS and KMOS3D are used. The white-dwarf catalogue has model-dependent masses (item 2). KROSS (586 galaxies with stellar masses only) could be a second, uncounted eval and was not built.
- `19_reference-pdfs-2`: Genzel et al. 2020 (2006.03046) was not opened for its tables (item 6).
- `16_nist-loophole-free-bell-data`: one run is scored; the other five lack inputs that describe them, and the hdf5 folder holds a single file.
- `17_zenodo-quantum-foundations-data`: Innsbruck and Munich are used. The electron double slit is TIFF images, the eraser kit PNG pictures, the quantum-dot histograms are used by two shown evals (the deposit is undocumented; its BB84 rates and attenuation table are not used); the hyperentangled-photon scans (Hong–Ou–Mandel scans with settings files, in which the prepared state turns bunching into antibunching: the next eval to build; it needs the deposit's paper, Zenodo 18833943, for the two-photon state) and the multiphoton set were not used; the photon-subtraction tables were looked at and not built (the control parameter s0 is fitted from the same reconstructed states, and the table's own standard-form value of S is two to four times the measured one, with no efficiency quoted to connect them: docs/session3/pk-hom.md).
- `18_arxiv-quantum-foundations-papers`: the Leggett inequality (Gröblacher 2007) and the BIG Bell Test were not built; the second needs each of thirteen apparatuses characterised.
- `03_hepdata-gluons-jets-alphas` and `26_hepdata-extra-2`: event shapes and jet cross sections at HERA and the LHC need second-order matrix elements and a hadronisation model in the answering row. The BaBar table of e⁺e⁻ to two pions and the COMPASS and HERMES spin structure functions were not used.
- `08_nist-atomic-spectra-zeeman-franck-hertz`: cadmium, neon and mercury levels are measured and no row can compute a heavy atom with two valence electrons, so those evals would rank nothing.
- `12_arxiv-tabletop-classic-experiments`: the two Verdet-constant papers (a Faraday-rotation eval, not started), GINGERINO (figure legends only), the table of modern G values beyond its use in `cross/big-g-matter-wave`.
- `13_archive-org-original-classic-papers`, `19_gutenberg-history-of-physics-books`, `20_wikisource-original-papers`, `21_archive-org-history-of-physics-computing`: Michelson and Morley 1887 (the readings need a harmonic fit and the light path is in air), Kaufmann's electrons (a day to reduce the field integrals honestly), Millikan's oil drops (the charge is exact in the SI the harness uses), Michelson 1879 (every row takes the speed of light as given), Faraday's electrolysis (no independent error), Joule through Planck's summary (no errors), pendulum lengths in the Principia (observers disagree by as much as the effect).
- `05b_cavitation-glass-qcd-nuclear-datasets`, `15_datasets-extra-hepdata-glass-cavitation`, `12_reference-pdfs-papers-books`: the cavitation theses and data. No row predicts cavitation from anything.
- `30_buqeye-nn-scattering-observables-pwa93`: the neutron-proton total cross section is used; the spin observables were not.
- `33_lvk-tests-of-gr-polarization`: the polarization test is used; the other archives of the release were not opened. Parametrised deviations are statements in general relativity's own terms until a row can state its own coefficients (harness wish 8).
- `14_europepmc-triboelectric-series-data`: the 2025 paper on a series of identical materials was not read beyond its title; it may weaken the premise of the polymer eval.
- `01a` to `06_arxiv` (theory papers): used for rows. Tajmar's rotating-superconductor signals (Uploads/05, heim-theory) are an unreproduced anomaly with no row to face them; the Tevatron Higgs exclusion (Uploads/01c) gives correlated limits without counts.

## How "not on this machine" was checked

A list of every file under ~/Uploads (leaving out the Lean and mathematics folders and the collaborator's
repository) and under data/ was searched by file name, case-insensitive, for the author names, experiment
names and arXiv numbers of each wish. These patterns found no physics file: COM_PowerSpect, plik, x-cop,
clowe, bullet, lummer, rubens, kurlbaum, primat, parthenope, nacre, bcdms, nmc, hera, nicer, fsigma,
tdcosmo, trgb, de44, nyquist, landauer, berut, colella, qbounce, casimir, ame2003, ame2012, neutron
lifetime, edm, xenon, superpipe, trouton, kennedy, wuyts, genzel (the 2020 paper is stored under its
number), milgrom, melia, 1109.5189, polchinski, rovelli, larmor, heinesen, duley, cosmicflows, joule,
richardson, austin, davisson, scott, hubbell, clementi, E866, gottfried, archibald, freire,
antoniadis, katrin, kamland, sorkin. A "pound" or "bond" hit was a compound or a crystal in the
refractive-index database, not the paper. The limit of the method: a paper stored under a name that carries
neither its author nor its arXiv number, or printed inside a book, would be missed; the text of the PDFs was
not searched.
