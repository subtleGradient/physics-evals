# Eras and sectors of the evals

Every `eval.yaml` carries two keys that the page uses to group the board:

- `year`: the year the scored measurement was made (for a compilation or an adjustment, the year of the
  compilation that supplies the scored numbers; for a modern re-measurement of a classic effect, the year of the
  data scored, not of the discovery).
- `sectors`: the sectors of physics that one calculation of the answer needs, from this fixed list:
  gravity, electromagnetism, quantum, thermal, nuclear, particle, cosmology.

Eras used on the page: before 1800 (mechanics and gravitation); 1800-1899 (electricity, light, heat);
1900-1929 (quanta and relativity); 1930-1974 (nuclei and particles); 1975 to today (precision and cosmology).

Conventions used when assigning sectors (ours; they decide what counts as a two-sector eval, so they are stated):

- A sector is listed when its own laws have to be brought into the calculation. What belongs to the ordinary toolkit
  of the home sector is not listed again: the Coulomb attraction inside an atom is part of `quantum`; the Coulomb
  energy inside the semi-empirical nuclear mass is part of `nuclear`; the expansion history and the thermal history
  of the early universe (sound horizon, T(z)) are part of `cosmology`; special-relativistic kinematics of light is
  filed under `electromagnetism`; galaxies are filed under `gravity` (a dark halo, where a theory uses one, is its input).
- `particle` means the quantum field theory of the Standard Model (loops, running couplings, decay rates).
- Two sectors are listed where neither toolkit alone gives the number: the Lamb shift (a bound electron and the
  quantized electromagnetic field), the fine-structure constant, mirror-nucleus differences (the nuclear wave function
  and the Coulomb energy as the whole effect), a white dwarf (degenerate electrons and gravity).
- These tags are declarations by the eval authors, not measurements; a reviewer may change them.

The table below was written on 2026-12-16 (UTC) for the evals that existed then; evals added later carry their own keys
and have a row in the generated section at the end of this file. Years come from the citations inside each `eval.yaml`, not from memory.

| eval | year | era | sectors | why this year, why these sectors |
|---|---|---|---|---|
| atomic/fine-structure-constant | 2022 | 1975 to today | quantum, electromagnetism | CODATA 2022 adjustment; the coupling of light to charge, asked of a quantum theory |
| atomic/helium-ionization | 2024 | 1975 to today | quantum | NIST ASD 5.12 (2024) evaluated value; two electrons bound by the Coulomb force |
| atomic/heliumlike-ionization | 2024 | 1975 to today | quantum | NIST ASD 5.12 (2024) reference values (calculations, not counted) |
| atomic/heliumlike-term-values | 2001 | 1975 to today | quantum | latest measurement cited in the eval (Jupen et al. 2001; Li II from Herzberg and Moore 1959) |
| atomic/hydrogen-fine-structure | 2010 | 1975 to today | quantum | Kramida 2010 compilation of measured H I levels; Dirac fine structure |
| atomic/hydrogen-lamb-shift | 2010 | 1975 to today | quantum, electromagnetism | Kramida 2010 compilation; needs the quantized electromagnetic field acting on a bound electron |
| atomic/hydrogen-levels | 2010 | 1975 to today | quantum | Kramida 2010 compilation of measured H I levels |
| atomic/hydrogenlike-ionization | 2024 | 1975 to today | quantum | NIST ASD 5.12 (2024) reference values (calculations, not counted) |
| atomic/proton-electron-mass-ratio | 2022 | 1975 to today | particle | CODATA 2022; a prediction needs the strong interaction that makes the proton's mass |
| cosmology/cmb-temperature | 2022 | 1975 to today | cosmology | compilation of Gelo et al. 2022 with Hurier et al. 2014 |
| cosmology/cosmic-chronometers | 2020 | 1975 to today | cosmology | Moresco et al. compilation and covariance of 2020 |
| cosmology/des-dovekie-nodes | 2025 | 1975 to today | cosmology | DES-SN5YR Dovekie re-analysis, Popovic et al. 2025 |
| cosmology/des-dovekie | 2025 | 1975 to today | cosmology | DES-SN5YR Dovekie re-analysis, Popovic et al. 2025 |
| cosmology/des-sn5yr-nodes | 2024 | 1975 to today | cosmology | DES-SN5YR release 1.3, Vincenzi et al. 2024 |
| cosmology/des-sn5yr | 2024 | 1975 to today | cosmology | DES-SN5YR release 1.3, Vincenzi et al. 2024 |
| cosmology/desi-dr1-bao | 2024 | 1975 to today | cosmology | DESI DR1, 2024 |
| cosmology/desi-dr2-bao-absolute | 2025 | 1975 to today | cosmology | DESI DR2, 2025; the sound horizon is computed from the early thermal history, which this list files under cosmology |
| cosmology/desi-dr2-bao | 2025 | 1975 to today | cosmology | DESI DR2, 2025 |
| cosmology/pantheonplus-nodes | 2022 | 1975 to today | cosmology | Pantheon+, 2022 |
| cosmology/pantheonplus | 2022 | 1975 to today | cosmology | Pantheon+, 2022 |
| cosmology/planck2018-acoustic-scale | 2018 | 1975 to today | cosmology | Planck 2018 results (arXiv 2018) |
| cosmology/planck2018-primordial | 2018 | 1975 to today | cosmology | Planck 2018 results (arXiv 2018) |
| cosmology/sdss-eboss-bao | 2020 | 1975 to today | cosmology | eBOSS final compilation, arXiv:2007.08991 (2020) |
| cosmology/shoes-distance-ladder | 2022 | 1975 to today | cosmology | SH0ES + Pantheon+, 2022 |
| cosmology/union3-nodes | 2023 | 1975 to today | cosmology | Union3, Rubin et al. 2023 |
| cross/white-dwarf-mass-radius | 2026 | 1975 to today | gravity, quantum | a slot stated 2026-12-15 with no data yet (the year is the year of the statement, to be replaced by the year of the data); degenerate electrons held by gravity |
| dynamics/binary-pulsar-orbital-decay | 2021 | 1975 to today | gravity | Weisberg and Huang 2016; Kramer et al. 2021 |
| dynamics/double-pulsar-post-keplerian | 2021 | 1975 to today | gravity | Kramer et al. 2021 |
| dynamics/g-dot | 2021 | 1975 to today | gravity | Biskupek, Mueller and Torre 2021 |
| dynamics/gw170817-shapiro-delay | 2017 | 1975 to today | gravity | GW170817, 2017 |
| dynamics/gw170817-speed | 2017 | 1975 to today | gravity | GW170817 and GRB 170817A, 2017 |
| dynamics/llr-nordtvedt | 2004 | 1975 to today | gravity | Williams, Turyshev and Boggs 2004 is the scored analysis |
| dynamics/preferred-frame-gravity | 2014 | 1975 to today | gravity | limits as collected in Will 2014 |
| dynamics/solar-system-extra-acceleration | 2024 | 1975 to today | gravity | planetary ephemerides as reviewed by Fienga and Minazzoli 2024 |
| galaxies/kids-lensing-rar | 2021 | 1975 to today | gravity | KiDS-1000, Brouwer et al. 2021 |
| galaxies/lensing-btfr | 2024 | 1975 to today | gravity | Mistele et al. 2024 |
| galaxies/lensing-circular-velocity | 2024 | 1975 to today | gravity | Mistele et al. 2024 |
| galaxies/lensing-rar-deprojected | 2024 | 1975 to today | gravity | Mistele et al., JCAP 2024 |
| galaxies/slacs-light-vs-matter | 2009 | 1975 to today | gravity | SLACS, Treu et al. 2009 with Bolton et al. 2008 |
| galaxies/sparc-btfr | 2019 | 1975 to today | gravity | Lelli et al. 2019 |
| galaxies/sparc-outer-from-inner | 2016 | 1975 to today | gravity | SPARC, Lelli, McGaugh and Schombert 2016 |
| galaxies/sparc-rar-binned | 2017 | 1975 to today | gravity | Lelli et al. 2017 |
| galaxies/sparc-rotation-curves | 2016 | 1975 to today | gravity | SPARC, Lelli, McGaugh and Schombert 2016 |
| gravity/black-hole-shadows | 2022 | 1975 to today | gravity | EHT Sgr A* 2022 (M87* 2019) |
| gravity/cassini-shapiro-delay | 2002 | 1975 to today | gravity | the Cassini conjunction of 2002 (published 2003) |
| gravity/gravitational-redshift | 2018 | 1975 to today | gravity | Galileo satellites, Delva et al. and Herrmann et al. 2018 (Gravity Probe A: 1980) |
| gravity/gyroscope-precession | 2011 | 1975 to today | gravity | Gravity Probe B, Everitt et al. 2011 |
| gravity/mercury-perihelion | 2014 | 1975 to today | gravity | the modern value quoted in Will 2014 (the anomaly itself dates from Le Verrier, 1859) |
| gravity/solar-light-deflection | 2009 | 1975 to today | gravity | VLBI, Lambert and Le Poncin-Lafitte 2009; Fomalont et al. 2009 |
| lorentz/electron-isotropy | 2018 | 1975 to today | quantum | Sanner et al. 2018 (arXiv:1809.10742); Pruttivarasin et al. 2014 |
| lorentz/free-fall-universality | 2022 | 1975 to today | gravity | MICROSCOPE final result 2022; Eot-Wash 2007 |
| lorentz/gw-polarization | 2026 | 1975 to today | gravity | LVK GWTC-5.0 tests-of-GR data release as downloaded in 2026 (the files on this machine do not state the year of the release) |
| lorentz/light-speed-isotropy | 2014 | 1975 to today | electromagnetism | Nagel et al. (arXiv:1412.6954); Herrmann et al. 2009 |
| lorentz/time-dilation-ives-stilwell | 2014 | 1975 to today | electromagnetism | Botermann et al. 2014; the Doppler shift of light from a moving clock |
| lorentz/vacuum-dispersion-grb | 2013 | 1975 to today | electromagnetism | Vasileiou et al. 2013; propagation of light in vacuum (the distance measure is given as an input) |
| matter/bec-vortex-dipole | 2011 | 1975 to today | quantum | Middelkamp et al. 2011; Freilich et al. 2010 |
| matter/glass-maxwell-loss-peak | 2012 | 1975 to today | thermal | Jakobsen et al. 2012 |
| matter/water-clausius-clapeyron | 2002 | 1975 to today | thermal | NIST WebBook values from the Wagner and Pruss 2002 formulation of the measurements |
| matter/water-sound-speed | 2002 | 1975 to today | thermal | NIST WebBook values from the Wagner and Pruss 2002 formulation of the measurements |
| nuclear/ame2020-binding-energies | 2020 | 1975 to today | nuclear | AME2020 |
| nuclear/charge-radii | 2013 | 1975 to today | nuclear | Angeli and Marinova 2013 |
| nuclear/excitation-energies | 2026 | 1975 to today | nuclear | ENSDF adopted levels as served on 2026-12-15 (each nuclide's evaluation cut-off is in its file) |
| nuclear/light-nuclei-binding | 2020 | 1975 to today | nuclear | AME2020 |
| nuclear/mirror-energy-differences | 2020 | 1975 to today | nuclear, electromagnetism | AME2020; the difference is the Coulomb energy of a nucleus |
| nuclear/neutron-skin | 2022 | 1975 to today | nuclear | CREX 2022; PREX-2 2021 |
| nuclear/np-total-cross-section | 1993 | 1975 to today | nuclear | Nijmegen PWA93 |
| nuclear/separation-energies | 2020 | 1975 to today | nuclear | AME2020 |
| nuclear/shell-gaps | 2020 | 1975 to today | nuclear | AME2020 |
| particle/alpha-s-running | 2023 | 1975 to today | particle | ATLAS 13 TeV energy correlators (INSPIRE 2625697, 2023) with earlier points |
| particle/electron-anomaly | 2025 | 1975 to today | particle | PDG 2025 update |
| particle/gauge-coupling-unification | 2025 | 1975 to today | particle | PDG 2024 and 2025 update |
| particle/hadron-mass-relations | 2025 | 1975 to today | particle | PDG 2025 update |
| particle/higgs-mass | 2025 | 1975 to today | particle | PDG 2025 update |
| particle/leptonic-decay-rates | 2025 | 1975 to today | particle | PDG 2025 update |
| particle/neutrino-oscillations | 2024 | 1975 to today | particle | NuFIT 6.0, 2024 |
| particle/r-ratio-continuum | 2022 | 1975 to today | particle | PDG 2022 compilation |
| particle/tau-mass | 2025 | 1975 to today | particle | PDG 2025 update |
| particle/top-mass | 2025 | 1975 to today | particle | PDG 2025 update |
| particle/total-cross-section-pp | 2022 | 1975 to today | particle | PDG 2022 compilation |
| particle/w-mass | 2025 | 1975 to today | particle | PDG 2025 update |

## Added from the history-of-physics books (2026-12-16)

The first evals on the board from before 1975. Years are those printed in the sources (see each eval's data file).

| eval | year | era | sectors | why this year, why these sectors |
|---|---|---|---|---|
| mechanics/principia-third-law | 1726 | before 1800 | gravity | the tables of the third edition of the Principia (observations from Kepler's to Pound's of 1719) |
| mechanics/moon-test | 1726 | before 1800 | gravity | the numbers of Book III, Prop. IV as printed in the third edition |
| mechanics/sound-speed-air | 1726 | before 1800 | thermal | the measured speed as printed in the third edition; the missing factor in Newton's calculation is the ratio of heat capacities |
| electromagnetism/inverse-square-cavendish-1773 | 1773 | before 1800 | electromagnetism | Cavendish's experiment, dated 1773 in Maxwell's Treatise (Art. 74 a) |
| electromagnetism/units-ratio-light-speed | 1869 | 1800-1899 | electromagnetism | the latest of the three electrical determinations (Thomson, B.A. Report 1869); in 1869 it joined electricity and optics, which are one sector in this list |
| electromagnetism/inverse-square-maxwell-1879 | 1879 | 1800-1899 | electromagnetism | reported as recent in the Cavendish volume of 1879 |
| electromagnetism/hertz-wave-speed-air | 1888 | 1800-1899 | electromagnetism | Hertz's paper of 1888 |
| electromagnetism/blackbody-radiation-constants | 1912 | 1900-1929 | thermal, quantum, electromagnetism | the latest determination scored (Westphal, November 1912); heat, light and the quantum in one formula |

Evals added by other helpers in the same session carry their own keys; each has a row in the generated section at the end of this file.

Added later the same day: `electromagnetism/stellar-aberration-1729` (year 1729, before 1800, sectors: electromagnetism; Bradley's discovery as dated in Lodge's lecture).
`atomic/rydberg-from-e-m-h-1924` (year 1924, 1900-1929, sectors: quantum, as for the other hydrogen evals; the numbers of the second edition of Millikan's *The Electron*: his e of 1917 with Duane's h and Bucherer's e/m).
`matter/brownian-ne-fletcher-1911` (year 1911, 1900-1929, sectors: thermal, electromagnetism; Fletcher's nine drops as tabulated by Millikan: the heat motion of a visible body and the force on a counted charge in one relation).

<!-- generated by docs/session3/eras_rows.py: do not edit below this line -->

## Every eval not listed above

Written by `docs/session3/eras_rows.py` from the `year` and `sectors` keys of each `eval.yaml`; 61 evals.
The last column is the first citation in the eval's data list (or its title where it cites none), so that the
year can be checked against it. The reasons for the year and the sectors are in each eval's own README.

| eval | year | era | sectors | counted | scored data, as cited in the eval |
|---|---|---|---|---|---|
| atomic/franck-hertz-1914 | 1914 | 1900-1929 | quantum, electromagnetism | yes | J. Franck and G. Hertz, Verh. Dtsch. Phys. Ges. 16, 457 (1914) |
| atomic/mercury-lande-g | 2006 | 1975 to today | quantum, electromagnetism | no | Kramida, Ralchenko, Reader and NIST ASD Team (2024), DOI 10.18434/T4W30F; primary source E. B. Saloman 2006, levels re-optimized by A. Kramida 2010 (… |
| atomic/rydberg-from-e-m-h-1924 | 1924 | 1900-1929 | quantum | yes | R. A. Millikan, The Electron, 2nd ed. (University of Chicago Press, 1924), chapter IX, p. 214, quoting his own e (1917), Duane's h from X-rays and Bu… |
| atomic/sodium-doublets | 2008 | 1975 to today | quantum | no | Kramida, Ralchenko, Reader and NIST ASD Team (2024), DOI 10.18434/T4W30F; primary source J. E. Sansonetti 2008 (as stated in the ASD output) |
| atomic/sodium-term-values | 2008 | 1975 to today | quantum | yes | Kramida, Ralchenko, Reader and NIST ASD Team (2024), DOI 10.18434/T4W30F; primary source J. E. Sansonetti 2008 (as stated in the ASD output) |
| atomic/valence-electron-ionization | 2024 | 1975 to today | quantum | yes | Kramida, Ralchenko, Reader and NIST ASD Team (2024), doi:10.18434/T4W30F |
| cosmology/cmb-spectrum-firas | 1996 | 1975 to today | thermal, quantum, cosmology | yes | Fixsen, Cheng, Gales, Mather, Shafer & Wright, arXiv:astro-ph/9605054 (1996) |
| cosmology/dark-energy-density | 2018 | 1975 to today | cosmology, quantum | no | Planck Collaboration, Planck 2018 results. VI. Cosmological parameters, Astron. Astrophys. 641, A6 (2020) |
| cosmology/planck2018-radiation-density | 2018 | 1975 to today | cosmology, thermal | no | Planck Collaboration, Planck 2018 results. VI. Cosmological parameters, Astron. Astrophys. 641, A6 (2020) |
| cosmology/supernova-spectral-aging | 2008 | 1975 to today | cosmology | yes | Blondin, Davis, Krisciunas, Schmidt, Sollerman, Wood-Vasey et al., ApJ 682, 724 (2008), arXiv:0804.3595 |
| cosmology/supernova-time-dilation | 2024 | 1975 to today | cosmology | yes | White, Davis, Lewis, Brout, Galbany, Glazebrook et al. (DES Collaboration), arXiv:2406.05050 (2024) |
| cosmology/tolman-surface-brightness | 2001 | 1975 to today | cosmology | no | L. M. Lubin & A. Sandage, arXiv:astro-ph/0106566 (2001) |
| cosmology/tolman-uv-surface-brightness | 2014 | 1975 to today | cosmology | no | E. J. Lerner, R. Falomo & R. Scarpa, arXiv:1405.0275 (2014) |
| cross/big-g-matter-wave | 2013 | 1975 to today | gravity, quantum | yes | Schlamminger, Gundlach and Newman, Phys. Rev. D 91, 121101 (2015); Rosi, Sorrentino, Cacciapuoti, Prevedelli and Tino, Nature 510, 518 (2014) |
| cross/primordial-helium | 2015 | 1975 to today | cosmology, nuclear, particle | yes | Planck Collaboration, Astron. Astrophys. 641, A6 (2020), quoting Aver, Olive and Skillman (2015), Peimbert, Peimbert and Luridiana (2016), Izotov, Th… |
| dynamics/gw-graviton-mass | 2021 | 1975 to today | gravity | yes | LIGO Scientific, Virgo and KAGRA Collaborations, Tests of General Relativity with GWTC-3, arXiv:2112.06861 |
| dynamics/pulsar-white-dwarf-orbital-decay | 2013 | 1975 to today | gravity | yes | Gupta, Herrero-Valea, Blas, Barausse, Cornish, Yagi & Yunes, arXiv:2104.04596 (Table 1, compiled from Freire et al. 2012, Antoniadis et al. 2013, Laz… |
| dynamics/saturn-external-field-quadrupole | 2014 | 1975 to today | gravity | yes | Hees, Folkner, Jacobson & Park, Phys. Rev. D 89, 102002 (2014), as quoted by Hees, Famaey, Angus & Gentile, arXiv:1510.01369 (2016), Eq. 13 |
| electromagnetism/cathode-rays-thomson-1897 | 1897 | 1800-1899 | electromagnetism | yes | J. J. Thomson, "Cathode Rays", Phil. Mag. (5) 44, 293 (1897) |
| electromagnetism/compton-shift-1923 | 1923 | 1900-1929 | electromagnetism, quantum | yes | A. H. Compton, Phys. Rev. 21, 483 (1923) |
| electromagnetism/fizeau-drag-1886 | 1886 | 1800-1899 | electromagnetism | yes | A. A. Michelson and E. W. Morley, Am. J. Sci. (3) 31, 377 (1886) |
| electromagnetism/gyromagnetic-barnett-1915 | 1915 | 1900-1929 | electromagnetism, quantum | yes | S. J. Barnett, Phys. Rev. 6, 239 (1915) |
| electromagnetism/photoelectric-millikan-1916 | 1916 | 1900-1929 | electromagnetism, quantum | yes | R. A. Millikan, Phys. Rev. 7, 355 (1916) |
| electromagnetism/quantum-hall-graphene-gaas-2011 | 2011 | 1975 to today | quantum, electromagnetism | yes | T. J. B. M. Janssen et al., arXiv:1202.2985; the result first in New J. Phys. 13, 093026 (2011) |
| electromagnetism/stellar-aberration-1729 | 1729 | before 1800 | electromagnetism | yes | I. Newton, Opticks, 4th ed. (1730); O. Lodge, Pioneers of Science (Macmillan, 1893); the measurements are O. Roemer's (1676) and J. Bradley's (1729),… |
| electromagnetism/stern-gerlach-1922 | 1922 | 1900-1929 | quantum, electromagnetism | yes | W. Gerlach and O. Stern, Z. Phys. 9, 349 and 353 (1922) |
| electromagnetism/triboelectric-series-polymers | 2019 | 1975 to today | electromagnetism, quantum | yes | H. Zou et al., "Quantifying the triboelectric series", Nature Communications 10, 1427 (2019), PMC6441076 |
| electromagnetism/triboelectric-sign-inorganic | 2020 | 1975 to today | electromagnetism, quantum | no | H. Zou et al., "Quantifying and understanding the triboelectric series of inorganic non-metallic materials", Nature Communications 11, 2093 (2020), P… |
| galaxies/kmos3d-peak-speed | 2017 | 1975 to today | gravity, cosmology | yes | Uebler et al. 2017, ApJ 842, 121 (arXiv:1703.04321) |
| galaxies/wide-binaries-banik2024 | 2023 | 1975 to today | gravity | no | Banik, Pittordis, Sutherland, Famaey, Ibata, Mieske & Zhao, arXiv:2311.03436 (2024) |
| galaxies/wide-binaries-chae2023 | 2023 | 1975 to today | gravity | no | K.-H. Chae, arXiv:2305.04613 (2023) |
| gravity/short-range-inverse-square | 2020 | 1975 to today | gravity | yes | Kapner, Cook, Adelberger, Gundlach, Heckel, Hoyle & Swanson, Phys. Rev. Lett. 98, 021101 (2007); Lee, Adelberger, Cook, Fleischer & Heckel, arXiv:200… |
| lorentz/fine-structure-drift | 2013 | 1975 to today | electromagnetism, cosmology | yes | C. M. Will, Living Rev. Relativity 17, 4 (2014), Table 1 (a compilation; the measurements are his refs. [55, 164, 227], [91, 151, 293], [287], [376,… |
| lorentz/vacuum-dispersion-lhaaso | 2022 | 1975 to today | electromagnetism | yes | Z. Cao et al. (LHAASO Collaboration), Stringent Tests of Lorentz Invariance Violation from LHAASO Observations of GRB 221009A, arXiv:2402.06009 |
| matter/brownian-ne-fletcher-1911 | 1911 | 1900-1929 | thermal, electromagnetism | no | H. Fletcher, Phys. Rev. 33, 81 (1911) and Le Radium 8, 279 (1911), as tabulated in R. A. Millikan, The Electron (University of Chicago Press, 1917 an… |
| mechanics/cavendish-earth-density-1798 | 1798 | before 1800 | gravity | yes | H. Cavendish, Phil. Trans. R. Soc. 88, 469 (1798) |
| particle/alpha-s-jets | 2015 | 1975 to today | particle | yes | Crystal Ball Collaboration, Measurement of the direct photon spectrum from Upsilon(1S) decays, Phys. Lett. B 267 (1991) 286 (as given in the HEPData… |
| particle/colour-factors | 2001 | 1975 to today | particle | yes | DELPHI Collaboration, Experimental study of the triple-gluon vertex, Phys. Lett. B 255 (1991) 466 (journal reference as given in the HEPData record) |
| particle/glueball-candidates | 2024 | 1975 to today | particle | no | F. Takahashi et al. (Particle Data Group), Int. J. Mod. Phys. A 41, 2630011 (2026) |
| particle/lepton-universality | 2024 | 1975 to today | particle | yes | S. Navas et al. (Particle Data Group), Phys. Rev. D 110, 030001 (2024) and 2025 update |
| particle/muon-anomaly | 2025 | 1975 to today | particle | yes | F. Takahashi et al. (Particle Data Group), Int. J. Mod. Phys. A 41, 2630011 (2026); the value is D. P. Aguillard et al. (Muon g-2), 2025, combined wi… |
| particle/muon-decay-parameters | 2011 | 1975 to today | particle | yes | F. Takahashi et al. (Particle Data Group), Int. J. Mod. Phys. A 41, 2630011 (2026); dominant inputs: R. Bayes et al. (TWIST) 2011, J. F. Bueno et al.… |
| particle/muon-pair-asymmetry | 2004 | 1975 to today | electromagnetism, particle | yes | G. Abbiendi et al. (OPAL), Eur. Phys. J. C 33 (2004) 173, arXiv:hep-ex/0309053 |
| particle/parton-sums | 2021 | 1975 to today | particle | yes | CT18: arXiv:1908.11394; MSHT20: arXiv:2012.04684; NNPDF4.0: arXiv:2109.02653 (references as printed in the .info files of the sets) |
| particle/proton-decay-superkamiokande | 2015 | 1975 to today | particle | yes | K. Abe et al. (Super-Kamiokande Collaboration), arXiv:1610.03597 (Phys. Rev. D 95, 012004 (2017), journal reference from memory) |
| particle/regge-trajectories | 2025 | 1975 to today | particle | yes | S. Navas et al. (Particle Data Group), Phys. Rev. D 110, 030001 (2024) and 2025 update |
| particle/three-jet-energy-sharing | 1991 | 1975 to today | particle | no | L3 Collaboration, A test of QCD based on 3-jet events from Z0 decays, Phys. Lett. B 263 (1991) 551 (as given in the HEPData record) |
| particle/three-jet-rate-energy | 1991 | 1975 to today | particle | yes | JADE Collaboration, Experimental investigation of the energy dependence of the strong coupling strength, Phys. Lett. B 213 (1988) 235 (as given in th… |
| particle/z-pole-tau-polarization | 2001 | 1975 to today | particle | yes | A. Heister et al. (ALEPH), Eur. Phys. J. C 20 (2001) 401, arXiv:hep-ex/0104038 |
| quantum/bell-atoms-munich-2016 | 2016 | 1975 to today | quantum | yes | W. Rosenfeld, D. Burchardt, R. Garthoff, K. Redeker, N. Ortegel, M. Rau and H. Weinfurter, Phys. Rev. Lett. 119, 010402 (2017); arXiv:1611.04604 |
| quantum/bell-photons-innsbruck-1998 | 1998 | 1975 to today | quantum, electromagnetism | yes | G. Weihs, T. Jennewein, C. Simon, H. Weinfurter and A. Zeilinger, Phys. Rev. Lett. 81, 5039 (1998); arXiv:quant-ph/9810080 |
| quantum/bell-photons-nist-2015 | 2015 | 1975 to today | quantum, electromagnetism | yes | L. K. Shalm et al., Phys. Rev. Lett. 115, 250402 (2015); arXiv:1511.03189; data: NIST 'belltestdata' repository, folder Peters_Data_Calculations |
| quantum/bell-spins-delft-2015 | 2015 | 1975 to today | quantum | yes | B. Hensen et al., arXiv:1508.05949 (Nature 526, 682 (2015), journal reference from memory) |
| quantum/collapse-radiation-gran-sasso | 2015 | 1975 to today | quantum | yes | S. Donadi, K. Piscicchia, C. Curceanu, L. Diosi, M. Laubenstein and A. Bassi, arXiv:2111.13490 (Nature Physics 17, 74 (2021), journal reference from… |
| quantum/delayed-choice-single-photon-2006 | 2006 | 1975 to today | quantum, electromagnetism | no | V. Jacques, E Wu, F. Grosshans, F. Treussart, P. Grangier, A. Aspect and J.-F. Roch, arXiv:quant-ph/0610241 (Science 315, 966 (2007), from memory) |
| quantum/ghz-four-photons-2003 | 2003 | 1975 to today | quantum, electromagnetism | yes | Z. Zhao, T. Yang, Y.-A. Chen, A.-N. Zhang, M. Zukowski and J.-W. Pan, arXiv:quant-ph/0302137 (Phys. Rev. Lett. 91, 180401 (2003), from memory) |
| radiation/alpha-decay-half-lives | 2020 | 1975 to today | nuclear, quantum, electromagnetism | yes | ENSDF (half-lives and branching fractions; evaluators and cut-off dates per nuclide in the file) and M. Wang et al., The AME 2020 atomic mass evaluat… |
| radiation/compton-cross-section-xcom | 1987 | 1975 to today | quantum, electromagnetism | no | M. J. Berger, J. H. Hubbell et al., XCOM: Photon Cross Sections Database, NIST Standard Reference Database 8 (first issued 1987 as NBSIR 87-3597; cit… |
| radiation/compton-edge-hpge | 2013 | 1975 to today | quantum, electromagnetism | yes | kelp sample in a Marinelli beaker, ORTEC PopTop HPGe in a lead cave, acquired 2013-10-11 (file header) |
| radiation/k-alpha-x-ray-lines | 2003 | 1975 to today | quantum, electromagnetism | yes | R. D. Deslattes, E. G. Kessler Jr., P. Indelicato, L. de Billy, E. Lindroth and J. Anton, X-ray transition energies: new approach to a comprehensive… |
| radiation/pair-escape-peaks-hpge | 2013 | 1975 to today | quantum, electromagnetism, particle | yes | kelp sample in a Marinelli beaker, ORTEC PopTop HPGe in a lead cave, acquired 2013-10-11 (file header) |

Of these, 27 declare more than one sector: atomic/franck-hertz-1914, atomic/mercury-lande-g, cosmology/cmb-spectrum-firas, cosmology/dark-energy-density, cosmology/planck2018-radiation-density, cross/big-g-matter-wave, cross/primordial-helium, electromagnetism/compton-shift-1923, electromagnetism/gyromagnetic-barnett-1915, electromagnetism/photoelectric-millikan-1916, electromagnetism/quantum-hall-graphene-gaas-2011, electromagnetism/stern-gerlach-1922, electromagnetism/triboelectric-series-polymers, electromagnetism/triboelectric-sign-inorganic, galaxies/kmos3d-peak-speed, lorentz/fine-structure-drift, matter/brownian-ne-fletcher-1911, particle/muon-pair-asymmetry, quantum/bell-photons-innsbruck-1998, quantum/bell-photons-nist-2015, quantum/delayed-choice-single-photon-2006, quantum/ghz-four-photons-2003, radiation/alpha-decay-half-lives, radiation/compton-cross-section-xcom, radiation/compton-edge-hpge, radiation/k-alpha-x-ray-lines, radiation/pair-escape-peaks-hpge.
A declared second sector is the eval author's reading under the conventions at the top of this file; whether the two
sectors meet in one calculation, which is what the board lacks, is argued in each eval's README.
