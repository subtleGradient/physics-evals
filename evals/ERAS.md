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
and are listed by `./pe list`. Years come from the citations inside each `eval.yaml`, not from memory.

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

Evals added by other helpers in the same session carry their own keys and are not listed here.

Added later the same day: `electromagnetism/stellar-aberration-1729` (year 1729, before 1800, sectors: electromagnetism; Bradley's discovery as dated in Lodge's lecture).
`atomic/rydberg-from-e-m-h-1924` (year 1924, 1900-1929, sectors: quantum, as for the other hydrogen evals; the numbers of the second edition of Millikan's *The Electron*: his e of 1917 with Duane's h and Bucherer's e/m).
`matter/brownian-ne-fletcher-1911` (year 1911, 1900-1929, sectors: thermal, electromagnetism; Fletcher's nine drops as tabulated by Millikan: the heat motion of a visible body and the force on a counted charge in one relation).
