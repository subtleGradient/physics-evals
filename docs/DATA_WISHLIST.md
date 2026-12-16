# Data wish list

What the board cannot say today because the data are not on this machine, in the order I would
want them. The suite is lopsided: it is strong on the classical tests of gravity, supernovae, BAO and
rotation curves, thin on the home ground of quantum field theory, and has almost nothing that one
theory can only answer by being unified. Machine-readable tables (csv, tsv, FITS, HEPData YAML) with
covariance matrices where they exist are worth ten PDFs; the paper as a PDF is still wanted, for page
references and for the error model. Identifiers below are from memory and need checking.

## 1. Measurements that need two sectors at once (where unification is tested, not asserted)

| data | the eval it becomes | who is exposed |
|---|---|---|
| Bell tests: the CHSH values of the loophole-free experiments (Hensen 2015, Giustina 2015, Shalm 2015, Rosenfeld 2017) | `quantum/bell-chsh`: given the settings, the correlation S | every local classical medium fails at S > 2; this is the sharpest invalidation of a continuum reading of the quantum sector and it is missing |
| Neutron and atom interferometry in gravity: Colella-Overhauser-Werner 1975, qBounce energy levels, Kasevich-Chu g, the 2022 atom-interferometer Aharonov-Bohm phase | `quantum/gravity-phase`: the phase shift from m, g, area, wavelength | needs quantum mechanics and gravity in one formula; general relativity alone and the Standard Model alone are both out of scope |
| White dwarfs with dynamical masses and measured radii (Sirius B, 40 Eri B, Procyon B: Bond 2015, 2017; eclipsing binaries: Parsons 2017) | `cross/white-dwarf-mass-radius` (the slot exists: the status quo's calculation is written and checked without data; fill `data/white-dwarfs/measured.yaml` from `TEMPLATE.yaml`) | Chandrasekhar's relation needs the Pauli principle, special relativity and gravity; the Gaia catalogue here has model-dependent masses only |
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

## 5. For the harness

- A second, independent source for every typed number that now has one (the reviewer checked 270 against PDFs; about 20 came from memory).
- Any held-back data the owner can keep off this machine until a prediction is registered: the only complete protection against memorised answers.
