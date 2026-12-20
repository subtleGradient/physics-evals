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

<!-- age-of-discovery: begin (generated from the eval.yaml files; see docs/session3/pk-eras.md; eval ids are in backticks so that docs/session3/eras_rows.py does not take these rows for its own) -->
## Age of discovery

Every `eval.yaml` also carries `discovered` and `discovered_note`, directly after `year`. `year` is the year of the
measurement that is scored; `discovered` is the year the effect or quantity the eval asks about was first established by
measurement. The board's era columns are meant to be read by `discovered`: a 2010 compilation of the hydrogen spectrum is
a question about a fact known since 1885.

The rules, fixed before the field was filled in and applied to every eval alike (counted or not), so that the date
cannot be chosen to suit a row of the board:

1. It is the year the phenomenon was first established by measurement: not the year of the theory that explains it,
   and not the year of today's best number.
2. A modern precision eval of an old effect gets the old date; `year` keeps the date of the data.
3. A null test (no violation ever seen) gets the year of the first measurement that established the null at a level
   that bears on the question asked.
4. An eval that asks several quantities first measured at different times gets the earliest of them; the note names
   the later ones and says when they fall in another era.
5. Where honest doubt spans two eras, the earlier documented quantitative measurement is taken and the note gives
   the alternative. A measurement later found to be wrong (Adams's 1925 redshift of Sirius B) is not taken.
6. A Bell-type eval whose question is specifically the test with the loopholes closed is dated 2015; one that asks
   about the correlations themselves is dated 1972.

How far to trust the dates: they were written in one pass by one author, and almost all are from memory; each note says
so. Ten notes cite a file on this machine that states the fact, with the line of the OCR text. A date that is wrong by a
few years inside one era changes nothing on the board; the dates that decide an era are listed after the table, and
those are the ones a reviewer should check first. Nothing here is a measured number that enters a score.

Counted evals per era under both datings (107 counted of 154 evals, at the time this section was generated):

| era | counted evals by `discovered` | counted evals by `year` | all evals by `discovered` |
|---|---|---|---|
| before 1800 | 8 | 5 | 10 |
| 1800-1899 | 14 | 4 | 22 |
| 1900-1929 | 16 | 6 | 21 |
| 1930-1974 | 25 | 1 | 32 |
| 1975 to today | 44 | 91 | 69 |
| total | 107 | 107 | 154 |

| eval | discovered | era by discovery | year of the measurement used | counted | note |
|---|---|---|---|---|---|
| `atomic/fine-structure-constant` | 1916 | 1900-1929 | 2022 | yes | Sommerfeld read the constant off the measured fine-structure splittings (Paschen's He+ lines); e, h and c separately give it from 1900-1913 (from memory) |
| `atomic/franck-hertz-1914` | 1914 | 1900-1929 | 1914 | yes | Franck and Hertz, the 4.9 V steps in mercury vapour; the scored measurement is the discovery (from memory) |
| `atomic/helium-ionization` | 1919 | 1900-1929 | 2024 | yes | Franck and Knipping, and Horton and Davies, electron impact, about 25 V; Franck and Hertz's 20.5 V of 1913 was an excitation; Lyman's series limit 1924 (from memory) |
| `atomic/heliumlike-ionization` | 1925 | 1900-1929 | 2024 | no | earliest of the ions asked: the Li+ spectrum (Schueler, Werner, 1924-25); Be2+ to C4+ by Edlen and Ericson from 1930, which is the next era (from memory) |
| `atomic/heliumlike-term-values` | 1925 | 1900-1929 | 2001 | yes | earliest of the ions asked: terms of Li+ (Schueler, Werner, 1924-25); Be2+ and B3+ by Edlen and Ericson from 1930, which is the next era (from memory) |
| `atomic/hydrogen-fine-structure` | 1887 | 1800-1899 | 2010 | no | Michelson and Morley saw that the red hydrogen line is double (from memory) |
| `atomic/hydrogen-lamb-shift` | 1947 | 1930-1974 | 2010 | no | Lamb and Retherford, microwave resonance between 2S1/2 and 2P1/2 (from memory) |
| `atomic/hydrogen-levels` | 1885 | 1800-1899 | 2010 | yes | Balmer's series law for the four visible lines, whose wavelengths Angstrom had measured by 1868 (from memory) |
| `atomic/hydrogenlike-ionization` | 1914 | 1900-1929 | 2024 | no | earliest of the ions asked: hydrogen's ground level fixed by Lyman's ultraviolet series (first line 1906, series 1914) (from memory) |
| `atomic/mercury-lande-g` | 1897 | 1800-1899 | 2006 | no | Preston's anomalous Zeeman patterns (zinc, cadmium), a year after Zeeman; mercury's patterns by Runge and Paschen 1900-02, which is the next era (from memory) |
| `atomic/proton-electron-mass-ratio` | 1897 | 1800-1899 | 2022 | yes | J. J. Thomson: the cathode-ray carrier is about a thousand times lighter per charge than the hydrogen ion; near 1/1800 within a few years (from memory) |
| `atomic/rydberg-from-e-m-h-1924` | 1890 | 1800-1899 | 1924 | yes | the quantity asked, Rydberg's constant, from Rydberg's series formulae; Balmer's constant of 1885 is equivalent for hydrogen (from memory) |
| `atomic/sodium-doublets` | 1814 | 1800-1899 | 2008 | no | Fraunhofer saw the yellow D line double; constant doublet intervals along the series by Hartley 1883 and Kayser and Runge 1890 (from memory) |
| `atomic/sodium-term-values` | 1890 | 1800-1899 | 2008 | yes | series limits and term values of sodium from Kayser and Runge's and Rydberg's series (Liveing and Dewar had the series from 1879) (from memory) |
| `atomic/valence-electron-ionization` | 1890 | 1800-1899 | 2024 | yes | earliest of the species asked: the series limit of Li I (Kayser and Runge, Rydberg); the stripped ions Be II to C IV by Millikan and Bowen 1924, which is the next era (from memory) |
| `cosmology/cmb-spectrum-firas` | 1990 | 1975 to today | 1996 | yes | COBE/FIRAS first spectrum (Mather et al.) and the COBRA rocket (Gush, Halpern and Wishnow), both 1990 (from memory) |
| `cosmology/cmb-temperature` | 1994 | 1975 to today | 2022 | yes | Songaila et al., carbon fine-structure excitation at z = 1.78, the first measured temperature above today's; upper limits earlier; firm by Srianand et al. 2000 (from memory) |
| `cosmology/cosmic-chronometers` | 2005 | 1975 to today | 2020 | yes | Simon, Verde and Jimenez, the first H(z) from differential galaxy ages; the expansion itself is Hubble 1929, a different quantity (today's rate) (from memory) |
| `cosmology/dark-energy-density` | 1998 | 1975 to today | 2018 | no | Riess et al. and Perlmutter et al. (1998-99), accelerating expansion from distant supernovae (from memory) |
| `cosmology/des-dovekie-nodes` | 1998 | 1975 to today | 2025 | yes | the curvature of the supernova Hubble diagram to z near 1 (Riess et al., Perlmutter et al.); the linear law is Hubble 1929 (from memory) |
| `cosmology/des-dovekie` | 1998 | 1975 to today | 2025 | no | the curvature of the supernova Hubble diagram to z near 1 (Riess et al., Perlmutter et al.); the linear law is Hubble 1929 (from memory) |
| `cosmology/des-sn5yr-nodes` | 1998 | 1975 to today | 2024 | no | the curvature of the supernova Hubble diagram to z near 1 (Riess et al., Perlmutter et al.); the linear law is Hubble 1929 (from memory) |
| `cosmology/des-sn5yr` | 1998 | 1975 to today | 2024 | no | the curvature of the supernova Hubble diagram to z near 1 (Riess et al., Perlmutter et al.); the linear law is Hubble 1929 (from memory) |
| `cosmology/desi-dr1-bao` | 2005 | 1975 to today | 2024 | no | the acoustic peak in galaxy clustering, Eisenstein et al. (SDSS) and Cole et al. (2dFGRS) (from memory) |
| `cosmology/desi-dr2-bao-absolute` | 2005 | 1975 to today | 2025 | no | the acoustic peak in galaxy clustering, Eisenstein et al. (SDSS) and Cole et al. (2dFGRS) (from memory) |
| `cosmology/desi-dr2-bao` | 2005 | 1975 to today | 2025 | yes | the acoustic peak in galaxy clustering, Eisenstein et al. (SDSS) and Cole et al. (2dFGRS) (from memory) |
| `cosmology/pantheonplus-nodes` | 1998 | 1975 to today | 2022 | yes | the curvature of the supernova Hubble diagram to z near 1 (Riess et al., Perlmutter et al.); the linear law is Hubble 1929 (from memory) |
| `cosmology/pantheonplus` | 1998 | 1975 to today | 2022 | no | the curvature of the supernova Hubble diagram to z near 1 (Riess et al., Perlmutter et al.); the linear law is Hubble 1929 (from memory) |
| `cosmology/planck2018-acoustic-scale` | 2000 | 1975 to today | 2018 | yes | the first acoustic peak located by BOOMERanG and MAXIMA (TOCO saw it in 1999) (from memory) |
| `cosmology/planck2018-primordial` | 1992 | 1975 to today | 2018 | yes | COBE/DMR, the anisotropy and a first spectral index (n = 1.1 +- 0.5); a tilt below 1 was only established by WMAP and Planck, 2006-2013 (from memory) |
| `cosmology/planck2018-radiation-density` | 2008 | 1975 to today | 2018 | no | WMAP five-year data, first detection of relativistic species besides photons in the microwave background; a bound from primordial helium dates from 1977 (Steigman, Schramm and Gunn) (from memory) |
| `cosmology/sdss-eboss-bao` | 2005 | 1975 to today | 2020 | no | the acoustic peak in galaxy clustering, Eisenstein et al. (SDSS) and Cole et al. (2dFGRS) (from memory) |
| `cosmology/shoes-distance-ladder` | 1929 | 1900-1929 | 2022 | yes | Hubble's distance-redshift law from Cepheid-based distances (his scale was about seven times too short); Cepheid-calibrated supernovae from 1992 (Sandage, Saha et al.) (from memory) |
| `cosmology/supernova-spectral-aging` | 1997 | 1975 to today | 2008 | yes | Riess et al., the spectral age of SN 1996bj; the light-curve stretch was seen a year earlier (from memory) |
| `cosmology/supernova-time-dilation` | 1996 | 1975 to today | 2024 | yes | Leibundgut et al. (SN 1995K) and Goldhaber et al., stretched light curves of distant supernovae (from memory) |
| `cosmology/tolman-surface-brightness` | 1991 | 1975 to today | 2001 | no | Sandage and Perelmuter, the first Tolman surface-brightness test on cluster galaxies; Pahre, Djorgovski and de Carvalho 1996 (from memory) |
| `cosmology/tolman-uv-surface-brightness` | 2006 | 1975 to today | 2014 | no | Lerner, ultraviolet surface brightness in the Hubble Ultra Deep Field against nearby galaxies; the optical Tolman test dates from 1991 (from memory) |
| `cosmology/union3-nodes` | 1998 | 1975 to today | 2023 | no | the curvature of the supernova Hubble diagram to z near 1 (Riess et al., Perlmutter et al.); the linear law is Hubble 1929 (from memory) |
| `cross/big-g-matter-wave` | 2007 | 1975 to today | 2013 | yes | Fixler et al. (Stanford), the first G from an atom interferometer; G itself is Cavendish 1798, the question here is whether atoms read the same (from memory) |
| `cross/primordial-helium` | 1974 | 1930-1974 | 2015 | yes | Peimbert and Torres-Peimbert extrapolated H II regions to zero metals; Hoyle and Tayler had argued in 1964 that helium is about a quarter everywhere (from memory) |
| `cross/white-dwarf-mass-radius` | 1915 | 1900-1929 | 2026 | no | Adams's spectrum of Sirius B: a star of about a solar mass (from the orbit) with a planet's radius; the relation across several stars only with Hipparcos parallaxes, 1998 (from memory) |
| `dynamics/binary-pulsar-orbital-decay` | 1979 | 1975 to today | 2021 | yes | Taylor, Fowler and McCulloch, the orbital period of PSR B1913+16 shortening (from memory) |
| `dynamics/double-pulsar-post-keplerian` | 1975 | 1975 to today | 2021 | yes | the relativistic periastron advance of PSR B1913+16 (Hulse and Taylor; Taylor et al.), the first post-Keplerian parameter; the double pulsar itself was found in 2003-04 (from memory) |
| `dynamics/g-dot` | 1971 | 1930-1974 | 2021 | yes | Shapiro et al., planetary radar ranging, /Gdot/G/ below 4e-10 per year; lunar ranging and Viking followed from 1976 (from memory) |
| `dynamics/gw-graviton-mass` | 2016 | 1975 to today | 2021 | yes | the first bound from the dispersion of a gravitational wave, GW150914 (from memory) |
| `dynamics/gw170817-shapiro-delay` | 2017 | 1975 to today | 2017 | no | GW170817 with GRB 170817A; the scored event is the first (from memory) |
| `dynamics/gw170817-speed` | 2017 | 1975 to today | 2017 | yes | GW170817 with GRB 170817A; the scored event is the first (from memory) |
| `dynamics/llr-nordtvedt` | 1976 | 1975 to today | 2004 | yes | Williams et al. and Shapiro et al., the first lunar-laser-ranging nulls of the Nordtvedt effect (from memory) |
| `dynamics/preferred-frame-gravity` | 1972 | 1930-1974 | 2014 | yes | Nordtvedt and Will, limits from Earth tides and planetary orbits; superconducting gravimeters in 1976 (Warburton and Goodkind), which is the next era (from memory) |
| `dynamics/pulsar-white-dwarf-orbital-decay` | 1979 | 1975 to today | 2013 | yes | the phenomenon, orbital decay of a binary pulsar, is Taylor, Fowler and McCulloch 1979; first for a pulsar with a white dwarf about 2008 (PSR J1141-6545) (from memory) |
| `dynamics/saturn-external-field-quadrupole` | 2011 | 1975 to today | 2014 | yes | Blanchet and Novak, the first null from planetary perihelia; Cassini ranging by Hees et al. 2014 (from memory) |
| `dynamics/solar-system-extra-acceleration` | 1895 | 1800-1899 | 2024 | yes | Newcomb's perihelion residuals of Venus, the Earth and Mars, null at about 1e-8 of the solar pull, Mercury excepted (the year 1895 for Newcomb's perihelion work is in Einstein, Relativity, Appendix III: ~/Uploads/19_gutenberg-history-of-physics-books/Einstein_Relativity-the-Special-and-General-Theory_pg5001.htm, line 4594; the rest is from memory); modern bounds start with Talmadge et al. 1988, which is the last era |
| `electromagnetism/blackbody-radiation-constants` | 1898 | 1800-1899 | 1912 | no | Kurlbaum's absolute measurement of the total emission; the T^4 law is Stefan 1879, the displacement of the peak Paschen and Lummer and Pringsheim 1896-99 (from memory) |
| `electromagnetism/cathode-rays-thomson-1897` | 1897 | 1800-1899 | 1897 | yes | J. J. Thomson; the scored measurement is the discovery (from memory) |
| `electromagnetism/compton-shift-1923` | 1923 | 1900-1929 | 1923 | yes | A. H. Compton; the scored measurement is the discovery (from memory) |
| `electromagnetism/fizeau-drag-1886` | 1851 | 1800-1899 | 1886 | yes | Fizeau, fringe shift of light in flowing water; the eval scores the 1886 repetition (from memory) |
| `electromagnetism/gyromagnetic-barnett-1915` | 1915 | 1900-1929 | 1915 | yes | Barnett, magnetization by rotation, and Einstein and de Haas, rotation by magnetization, the same year (from memory) |
| `electromagnetism/hertz-wave-speed-air` | 1888 | 1800-1899 | 1888 | no | Hertz; the scored measurement is the discovery (from memory) |
| `electromagnetism/inverse-square-cavendish-1773` | 1773 | before 1800 | 1773 | no | Cavendish's globe within two hemispheres: the force 'cannot differ from that ratio by more than a fiftieth part' (Maxwell's introduction: ~/Uploads/21_archive-org-history-of-physics-computing/1879_Cavendish_electrical-researches_ed-Maxwell_ocr.txt, lines 2960-2964 of the OCR text; the experiment is listed under 1773 at line 2501); unpublished until 1879; Coulomb's torsion balance 1785 is from memory |
| `electromagnetism/inverse-square-maxwell-1879` | 1773 | before 1800 | 1879 | yes | the first null at a meaningful level is Cavendish's, 'cannot differ from that ratio by more than a fiftieth part' (~/Uploads/21_archive-org-history-of-physics-computing/1879_Cavendish_electrical-researches_ed-Maxwell_ocr.txt, lines 2960-2964 of the OCR text; listed under 1773 at line 2501), unpublished until 1879; the eval scores the 1879 repetition |
| `electromagnetism/photoelectric-millikan-1916` | 1916 | 1900-1929 | 1916 | yes | Millikan's straight line of stopping potential against frequency; Lenard 1902 was qualitative, Hughes and Richardson and Compton 1912 rougher (from memory) |
| `electromagnetism/quantum-hall-graphene-gaas-2011` | 1980 | 1975 to today | 2011 | yes | von Klitzing, Dorda and Pepper, the quantised Hall resistance; equality between materials was first checked around 1990, in graphene 2011 (from memory) |
| `electromagnetism/stellar-aberration-1729` | 1729 | before 1800 | 1729 | yes | Bradley, observed 1725-28 and published 1729; the scored measurement is the discovery (from memory) |
| `electromagnetism/stern-gerlach-1922` | 1922 | 1900-1929 | 1922 | yes | Gerlach and Stern; the scored measurement is the discovery (from memory) |
| `electromagnetism/triboelectric-series-polymers` | 1757 | before 1800 | 2019 | yes | Wilcke: the sign a body takes depends on its partner (sealing wax negative against glass, positive against sulphur: Mottelay, entry A.D. 1757, ~/Uploads/19_gutenberg-history-of-physics-books/Mottelay_Bibliographical-history-of-electricity-magnet_pg74764.txt, lines 11239-11250); that he ordered materials into the first series, and that charge per area on polymers was first measured in the 1960s (Davies 1969) and against mercury in 2019, are from memory: the eras differ, see ERAS.md |
| `electromagnetism/triboelectric-sign-inorganic` | 1757 | before 1800 | 2020 | no | Wilcke: the sign a body takes depends on its partner (sealing wax negative against glass, positive against sulphur: Mottelay, entry A.D. 1757, ~/Uploads/19_gutenberg-history-of-physics-books/Mottelay_Bibliographical-history-of-electricity-magnet_pg74764.txt, lines 11239-11250); that he ordered materials into the first series is from memory |
| `electromagnetism/units-ratio-light-speed` | 1856 | 1800-1899 | 1869 | yes | Weber and Kohlrausch, 'the first numerical determination of this velocity', Pogg. Ann. xcix, Aug. 10, 1856 (Maxwell, Treatise, Art. 771: ~/Uploads/21_archive-org-history-of-physics-computing/1881_Maxwell_treatise-vol2_ocr.txt, lines 23786-23798 of the OCR text) |
| `galaxies/kids-lensing-rar` | 1996 | 1975 to today | 2021 | yes | Brainerd, Blandford and Smail, the first detection of galaxy-galaxy weak lensing; as an acceleration relation 2021 (from memory) |
| `galaxies/kmos3d-peak-speed` | 1996 | 1975 to today | 2017 | yes | Vogt et al., the first rotation curves of discs near z = 1 (Keck); at z near 2 from 2006 (SINFONI) (from memory) |
| `galaxies/lensing-btfr` | 1996 | 1975 to today | 2024 | no | Brainerd, Blandford and Smail, the first detection of galaxy-galaxy weak lensing (from memory) |
| `galaxies/lensing-circular-velocity` | 1996 | 1975 to today | 2024 | no | Brainerd, Blandford and Smail, the first detection of galaxy-galaxy weak lensing (from memory) |
| `galaxies/lensing-rar-deprojected` | 1996 | 1975 to today | 2024 | no | Brainerd, Blandford and Smail, the first detection of galaxy-galaxy weak lensing (from memory) |
| `galaxies/slacs-light-vs-matter` | 2006 | 1975 to today | 2009 | yes | Bolton, Rappaport and Burles, the first comparison of lensing and dynamical mass over a sample of lens galaxies; single lenses earlier (from memory) |
| `galaxies/sparc-btfr` | 1977 | 1975 to today | 2019 | no | Tully and Fisher, luminosity against line width; with gas added (the baryonic relation) McGaugh et al. 2000 (from memory) |
| `galaxies/sparc-outer-from-inner` | 1970 | 1930-1974 | 2016 | no | Rubin and Ford, the flat optical rotation curve of M31; Rogstad and Shostak 1972 in hydrogen; generally accepted after Bosma 1978 and Rubin et al. 1980, which is the next era (from memory) |
| `galaxies/sparc-rar-binned` | 1970 | 1930-1974 | 2017 | no | the discrepancy itself, Rubin and Ford's flat rotation curve of M31 (accepted after Bosma 1978: next era); as a relation between accelerations 2004-2016 (McGaugh) (from memory) |
| `galaxies/sparc-rotation-curves` | 1970 | 1930-1974 | 2016 | yes | Rubin and Ford, the flat optical rotation curve of M31; Rogstad and Shostak 1972 in hydrogen; generally accepted after Bosma 1978 and Rubin et al. 1980, which is the next era (from memory) |
| `galaxies/wide-binaries-banik2024` | 2023 | 1975 to today | 2023 | no | the first Gaia DR3 analyses at a decisive level, which disagree with each other (Chae, Hernandez; Pittordis and Sutherland, Banik); a first attempt by Hernandez et al. 2012 (from memory) |
| `galaxies/wide-binaries-chae2023` | 2023 | 1975 to today | 2023 | no | the first Gaia DR3 analyses at a decisive level, which disagree with each other (Chae, Hernandez; Pittordis and Sutherland, Banik); a first attempt by Hernandez et al. 2012 (from memory) |
| `gravity/black-hole-shadows` | 2019 | 1975 to today | 2022 | yes | Event Horizon Telescope, M87* (from memory) |
| `gravity/cassini-shapiro-delay` | 1968 | 1930-1974 | 2002 | yes | Shapiro et al., radar echoes from Mercury and Venus past the Sun (from memory) |
| `gravity/gravitational-redshift` | 1960 | 1930-1974 | 2018 | yes | Pound and Rebka, the accepted first clean measurement; Adams's 1925 value for Sirius B agreed with a prediction later found wrong and is not counted (from memory) |
| `gravity/gyroscope-precession` | 1988 | 1975 to today | 2011 | yes | Shapiro et al., the geodetic precession of the Moon's orbit to 2 percent by laser ranging (Bertotti, Ciufolini and Bender 1987 to 10 percent); frame dragging 2004-2011 (from memory) |
| `gravity/mercury-perihelion` | 1859 | 1800-1899 | 2014 | yes | Le Verrier; 'Leverrier: 1859; and Newcomb: 1895' (Einstein, Relativity, the Special and General Theory, Appendix III: ~/Uploads/19_gutenberg-history-of-physics-books/Einstein_Relativity-the-Special-and-General-Theory_pg5001.htm, line 4594); that Le Verrier's own figure was 38 arcseconds per century is from memory |
| `gravity/short-range-inverse-square` | 1980 | 1975 to today | 2020 | yes | Spero et al., the first laboratory null of the distance law at centimetres; below a millimetre from 2001 (Hoyle et al.) (from memory) |
| `gravity/solar-light-deflection` | 1919 | 1900-1929 | 2009 | yes | Dyson, Eddington and Davidson, the eclipse of 29 May 1919 (from memory) |
| `lorentz/electron-isotropy` | 1960 | 1930-1974 | 2018 | yes | Hughes, Robinson and Beltran-Lopez, and Drever 1961: no anisotropy of inertia, for a bound nucleon; for the electron specifically 2013-2015, which is the last era (from memory) |
| `lorentz/fine-structure-drift` | 1956 | 1930-1974 | 2013 | yes | Savedoff, fine-structure splitting in the radio galaxy Cygnus A; quasar doublets 1967 (Bahcall, Sargent and Schmidt); Oklo 1976 (from memory) |
| `lorentz/free-fall-universality` | 1687 | before 1800 | 2022 | yes | Newton's pendulums of gold, silver, lead, glass, sand, common salt, wood, water and wheat, equal to a thousandth part (Principia, Book III, Prop. 6: ~/Uploads/21_archive-org-history-of-physics-computing/1848_Newton_Principia_ocr.txt, lines 21944-21960 of the OCR text); the date of the first edition, Bessel 1832 (2e-5) and Eotvos 1889 (5e-8, a later era) are from memory |
| `lorentz/gw-polarization` | 2017 | 1975 to today | 2026 | yes | GW170814, the first three-detector event, tensor against pure vector or scalar (from memory) |
| `lorentz/light-speed-isotropy` | 1887 | 1800-1899 | 2014 | yes | Michelson and Morley (from memory) |
| `lorentz/time-dilation-ives-stilwell` | 1938 | 1930-1974 | 2014 | yes | Ives and Stilwell, the transverse Doppler shift of hydrogen canal rays (from memory) |
| `lorentz/vacuum-dispersion-grb` | 1999 | 1975 to today | 2013 | yes | Biller et al., a TeV flare of Markarian 421, the first bound near the Planck scale; at optical wavelengths the Crab pulsar gave a null in 1969 (Warner and Nather), an earlier era but not at a level that bears on the energies asked (from memory) |
| `lorentz/vacuum-dispersion-lhaaso` | 1999 | 1975 to today | 2022 | yes | Biller et al., a TeV flare of Markarian 421, the first bound near the Planck scale; at optical wavelengths the Crab pulsar gave a null in 1969 (Warner and Nather), an earlier era but not at a level that bears on the energies asked (from memory) |
| `matter/bec-vortex-dipole` | 2010 | 1975 to today | 2011 | no | Neely et al., vortex dipoles in a condensate; single quantised vortices in condensates 1999 (from memory) |
| `matter/brownian-ne-fletcher-1911` | 1908 | 1900-1929 | 1911 | no | Perrin, 'the first careful test' of Einstein's equation on suspensions, giving N (Millikan, The Electron, p. 148 and the page before: ~/Uploads/13_archive-org-original-classic-papers/1917_Millikan_The-Electron_book_ocr.txt, lines 8712-8733 of the OCR text, which cite Comptes Rendus 1908; Fletcher's work of May 1911 at line 8865) |
| `matter/gas-dispersion-vacuum-uv-1976` | 1865 | 1800-1899 | 1976 | yes | Ketteler, the dispersion of gases (hydrogen among them) with an interference refractometer; Mascart 1877; krypton by C. and M. Cuthbertson 1910, the next era (from memory) |
| `matter/glass-maxwell-loss-peak` | 1949 | 1930-1974 | 2012 | no | Mason, Baker, McSkimin and Heiss, shear elasticity and viscosity of liquids at ultrasonic frequencies; supercooled liquids by Barlow, Lamb and others in the 1960s (from memory) |
| `matter/helium-refractivity-1976` | 1896 | 1800-1899 | 1976 | yes | Rayleigh, the refractivity of helium in visible light, a year after Ramsay isolated the gas; its dispersion by C. and M. Cuthbertson 1910, the next era (from memory) |
| `matter/noble-condensed-dispersion-1969` | 1880 | 1800-1899 | 1969 | no | L. Lorenz compared the refraction of liquids with that of their vapours; liquefied gases by Liveing and Dewar 1892; for condensed argon, krypton and xenon I know no measurement before the 1960s, which would be the era 1930-1974 (from memory) |
| `matter/noble-liquids-clausius-mossotti-1969` | 1880 | 1800-1899 | 1969 | yes | L. Lorenz compared the refraction of liquids with that of their vapours through the density; liquefied gases by Liveing and Dewar 1892; for liquid argon, krypton and xenon I know no measurement before the 1960s, which would be the era 1930-1974 (from memory) |
| `matter/water-clausius-clapeyron` | 1850 | 1800-1899 | 2002 | no | Clausius (and W. Thomson 1849) checked the relation on Regnault's steam measurements of 1847 (from memory) |
| `matter/water-sound-speed` | 1826 | 1800-1899 | 2002 | no | Colladon and Sturm, the speed of sound in the water of Lake Geneva (from memory) |
| `mechanics/cavendish-earth-density-1798` | 1798 | before 1800 | 1798 | yes | Cavendish; the scored measurement is the first in the laboratory (Maskelyne's mountain, 1774, gave 4.5) (from memory) |
| `mechanics/moon-test` | 1687 | before 1800 | 1726 | yes | Newton, Principia, first edition; his own first trial of 1666 was not published (from memory) |
| `mechanics/principia-third-law` | 1619 | before 1800 | 1726 | yes | Kepler, Harmonices Mundi, for the planets; Jupiter's and Saturn's moons later in the century (from memory) |
| `mechanics/sound-speed-air` | 1636 | before 1800 | 1726 | yes | Mersenne's first timings; the Paris Academy's careful measurement is 1738 (from memory) |
| `nuclear/ame2020-binding-energies` | 1927 | 1900-1929 | 2020 | yes | Aston's packing-fraction curve; the first mass defect (helium against four hydrogens) is Aston 1920 (from memory) |
| `nuclear/charge-radii` | 1953 | 1930-1974 | 2013 | yes | Hofstadter, Fechter and McIntyre, electron scattering, and Fitch and Rainwater, muonic X-rays; Lyman, Hanson and Scott 1951 (from memory) |
| `nuclear/excitation-energies` | 1930 | 1930-1974 | 2026 | yes | earliest of the nuclei asked: gamma rays from beryllium struck by alpha particles (Bothe and Becker), later placed as the 4.4 MeV level of carbon-12; levels of heavy nuclei from gamma rays in the 1920s (Ellis), an earlier era but other nuclei (from memory) |
| `nuclear/light-nuclei-binding` | 1920 | 1900-1929 | 2020 | yes | Aston: helium weighs less than four hydrogens; the deuteron's binding by photodisintegration 1934 (Chadwick and Goldhaber) (from memory) |
| `nuclear/mirror-energy-differences` | 1936 | 1930-1974 | 2020 | no | Fowler, Delsasso and Lauritsen, positron end-points of the mirror nuclei (from memory) |
| `nuclear/neutron-skin` | 2012 | 1975 to today | 2022 | no | PREX, the first electroweak measurement, which is what the eval scores; hadronic probes gave skins from the 1970s (from memory) |
| `nuclear/np-total-cross-section` | 1935 | 1930-1974 | 1993 | yes | Dunning, Pegram, Fink and Mitchell, neutron transmission through hydrogenous matter; Chadwick's recoil protons 1932 (from memory) |
| `nuclear/separation-energies` | 1934 | 1930-1974 | 2020 | no | Chadwick and Goldhaber, photodisintegration of the deuteron, the first directly measured separation energy; Aston's masses (1927, the era before) were not accurate enough for neighbours' differences (from memory) |
| `nuclear/shell-gaps` | 1948 | 1930-1974 | 2020 | no | Mayer, the evidence for closed shells at 50, 82 and 126; Elsasser had noted special numbers in 1934 (from memory) |
| `particle/alpha-s-jets` | 1979 | 1975 to today | 2015 | yes | the first values of the strong coupling, from three-jet events at PETRA (1979-80); its running between PETRA and LEP energies was shown 1988-91 (from memory) |
| `particle/alpha-s-running` | 1979 | 1975 to today | 2023 | yes | the first values of the strong coupling, from three-jet events at PETRA (1979-80); its running between PETRA and LEP energies was shown 1988-91 (from memory) |
| `particle/colour-factors` | 1990 | 1975 to today | 2001 | yes | four-jet angular correlations at LEP (L3 1990; DELPHI and OPAL 1991); AMY at TRISTAN reported evidence in 1989 (from memory) |
| `particle/electron-anomaly` | 1947 | 1930-1974 | 2025 | yes | Kusch and Foley (from memory) |
| `particle/gauge-coupling-unification` | 1979 | 1975 to today | 2025 | yes | the quantity asked, the strong coupling, first measured at PETRA in 1979; at the Z mass itself 1989-90 (from memory) |
| `particle/glueball-candidates` | 1980 | 1975 to today | 2024 | no | the iota(1440) in radiative J/psi decay (Mark II), the first glueball candidate; the f0(1500) in 1995 (Crystal Barrel) (from memory) |
| `particle/hadron-mass-relations` | 1950 | 1930-1974 | 2025 | yes | earliest of the three asked: the Lambda (Hopper and Biswas; Anderson's group); the eta 1961, the Omega 1964, all in the same era (from memory) |
| `particle/higgs-mass` | 2012 | 1975 to today | 2025 | yes | ATLAS and CMS (from memory) |
| `particle/lepton-universality` | 1958 | 1930-1974 | 2024 | yes | earliest of the ratios asked: pion to electron against pion to muon (Fazzini et al., CERN); the Z and W ratios from 1989 on, which is the next era (from memory) |
| `particle/leptonic-decay-rates` | 1941 | 1930-1974 | 2025 | yes | earliest of the two asked: the mean life of the cosmic-ray mesotron (Rasetti; Rossi and Hall); the tau's lifetime 1982, which is the next era (from memory) |
| `particle/muon-anomaly` | 1960 | 1930-1974 | 2025 | yes | Garwin, Hutchinson, Penman and Shapiro, the first non-zero anomaly; CERN 1961 to 2 percent; the 1957 experiment only gave g = 2.0 (from memory) |
| `particle/muon-decay-parameters` | 1949 | 1930-1974 | 2011 | yes | Leighton, Anderson and Seriff, the electron spectrum of muon decay; the decay asymmetry 1957 (from memory) |
| `particle/muon-pair-asymmetry` | 1982 | 1975 to today | 2004 | yes | the PETRA experiments (JADE, Mark J, TASSO, CELLO) at 34 GeV (from memory) |
| `particle/neutrality-of-matter-sf6` | 1925 | 1900-1929 | 2011 | yes | Piccard and Kessler, gas escaping from an insulated vessel, the first null at 1e-20 of the elementary charge per molecule; the acoustic method from 1973 (Dylla and King), same era as 1960 onwards (from memory) |
| `particle/neutrino-oscillations` | 1998 | 1975 to today | 2024 | yes | Super-Kamiokande, atmospheric neutrinos, the first measured splitting and angle; Davis's solar deficit of 1968 (an earlier era) was not accepted as oscillation until 2001-02 (from memory) |
| `particle/parton-sums` | 1973 | 1930-1974 | 2021 | yes | earliest of the two asked: quarks carry about half the momentum (Gargamelle with SLAC-MIT); the anti-down excess 1991 (NMC), which is the next era (from memory) |
| `particle/proton-decay-superkamiokande` | 1954 | 1930-1974 | 2015 | yes | Reines, Cowan and Goldhaber, the first experimental limit (above 1e21 years); this decay mode specifically from 1983 (IMB), which is the next era (from memory) |
| `particle/r-ratio-continuum` | 1972 | 1930-1974 | 2022 | yes | ADONE at Frascati, unexpectedly many hadrons; CEA 1973 and SPEAR 1974 (from memory) |
| `particle/regge-trajectories` | 1965 | 1930-1974 | 2025 | yes | earliest of the mesons asked: the spin-3 g meson, rho3(1690), at CERN; the spin-4 states from 1975, which is the next era (from memory) |
| `particle/tau-mass` | 1975 | 1975 to today | 2025 | yes | Perl et al. at SPEAR, mass between 1.6 and 2.0 GeV; to a few MeV by 1978 (DASP, DELCO) (from memory) |
| `particle/three-jet-energy-sharing` | 1980 | 1975 to today | 1991 | no | TASSO, the Ellis-Karliner angle: a vector gluon preferred over a scalar (from memory) |
| `particle/three-jet-rate-energy` | 1979 | 1975 to today | 1991 | yes | TASSO, Mark J, PLUTO and JADE at PETRA, the first three-jet events (from memory) |
| `particle/top-mass` | 1995 | 1975 to today | 2025 | yes | CDF and D0 (from memory) |
| `particle/total-cross-section-pp` | 1960 | 1930-1974 | 2022 | yes | earliest at the energies asked: the CERN proton synchrotron (Ashmore et al.); the rise with energy 1973 (ISR), same era (from memory) |
| `particle/w-mass` | 1983 | 1975 to today | 2025 | yes | UA1 and UA2 (from memory) |
| `particle/z-pole-tau-polarization` | 1991 | 1975 to today | 2001 | yes | ALEPH and OPAL, the first tau polarization at the Z; the electron's parity-violating neutral coupling was seen in 1978 (SLAC E122), same era (from memory) |
| `quantum/bell-atoms-munich-2016` | 2015 | 1975 to today | 2016 | yes | the question is the heralded, space-like separated test: first done in 2015 (Delft; NIST; Vienna); the violation itself is Freedman and Clauser 1972, an earlier era (from memory) |
| `quantum/bell-photons-innsbruck-1998` | 1972 | 1930-1974 | 1998 | yes | Freedman and Clauser, the first violation in polarization correlations; Aspect's switched analysers 1982 and random switching 1998 are the next era (from memory) |
| `quantum/bell-photons-nist-2015` | 2015 | 1975 to today | 2015 | yes | the question is the test with every loophole closed: Hensen et al., Shalm et al., Giustina et al.; the violation itself is Freedman and Clauser 1972, an earlier era (from memory) |
| `quantum/bell-spins-delft-2015` | 2015 | 1975 to today | 2015 | no | the question is the test with every loophole closed: Hensen et al., Shalm et al., Giustina et al.; the violation itself is Freedman and Clauser 1972, an earlier era (from memory) |
| `quantum/collapse-radiation-gran-sasso` | 1995 | 1975 to today | 2015 | yes | Collett, Pearle, Avignone and Nussinov, the first limit on spontaneous radiation from a germanium detector's background; Fu 1997 (from memory) |
| `quantum/delayed-choice-single-photon-2006` | 1987 | 1975 to today | 2006 | no | Hellmuth, Walther, Zajonc and Schleich, and Alley et al., the first delayed-choice interferometers; with single photons and space-like choice 2007 (the scored experiment) (from memory) |
| `quantum/ghz-four-photons-2003` | 2000 | 1975 to today | 2003 | yes | Pan et al., the first test with three-photon GHZ states (the state itself was observed in 1999) (from memory) |
| `radiation/alpha-decay-half-lives` | 1911 | 1900-1929 | 2020 | yes | Geiger and Nuttall, half-life against the range of the alpha particle (from memory) |
| `radiation/compton-cross-section-xcom` | 1917 | 1900-1929 | 1987 | no | Ishino: hard gamma rays of RaC are scattered by aluminium and iron at 0.045 and 0.042 per unit mass against the classical 0.193 and 0.187, as quoted by Compton (~/Uploads/13_archive-org-original-classic-papers/1923_Compton_x-ray-scattering_PhysRev-21-483_full-issue_ocr.txt, lines 1167-1170 and 1199 of the OCR text); that the full energy dependence was checked in 1930 (Chao; Meitner and Hupfeld; Tarrant), the next era, is from memory |
| `radiation/compton-edge-hpge` | 1923 | 1900-1929 | 2013 | yes | Compton, and the recoil electrons of C. T. R. Wilson and Bothe the same year (from memory) |
| `radiation/k-alpha-x-ray-lines` | 1913 | 1900-1929 | 2003 | yes | Moseley, K-alpha frequency against atomic number (from memory) |
| `radiation/pair-escape-peaks-hpge` | 1933 | 1930-1974 | 2013 | yes | pair creation by gamma rays (Blackett and Occhialini; Anderson) and the half-MeV annihilation radiation (Thibaud; Joliot) (from memory) |

69 evals are filed under a different era by `discovered` than by `year` (50 of them counted).

### Dates that decide an era

These are the evals where a defensible alternative date would put the eval in a different era. The choice made follows
the rules above; the alternative is in the eval's note. They are listed so that the choices can be contested in one place.

| eval | chosen | alternative | which rule decided |
|---|---|---|---|
| `lorentz/free-fall-universality` | 1687 (Newton's pendulums, 1 in 1000) | 1832 (Bessel) or 1889 (Eotvos) | 3 and 5: Newton's is a documented quantitative null; whether 1 in 1000 "bears on the question" is a judgement, and the lead's brief suggested Eotvos |
| `dynamics/solar-system-extra-acceleration` | 1895 (Newcomb's perihelion residuals) | 1988 (Talmadge et al., ranging) | 3 and 5: the 1895 residuals are already null at a level far below the eval's prior |
| `electromagnetism/triboelectric-series-polymers` | 1757 (Wilcke: sign depends on the partner) | 1969 (charge per area on polymers) or 2019 (against mercury) | 1: the phenomenon, not today's number; the scored quantity is a charge density, which Wilcke did not measure, so rule 5 could be read the other way |
| `electromagnetism/inverse-square-maxwell-1879` | 1773 (Cavendish) | 1879 (the scored repetition) | 2 and 3 |
| `galaxies/sparc-rotation-curves`, `sparc-outer-from-inner`, `sparc-rar-binned` | 1970 (Rubin and Ford, M31) | 1978-1980 (Bosma; Rubin, Ford and Thonnard), when the result was generally accepted | 5 |
| `quantum/bell-photons-innsbruck-1998` | 1972 (Freedman and Clauser) | 1982 (Aspect) or 1998 (random switching) | 6 |
| `quantum/bell-atoms-munich-2016`, `bell-photons-nist-2015`, `bell-spins-delft-2015` | 2015 | 1972 | 6 |
| `lorentz/electron-isotropy` | 1960 (Hughes; Drever: a bound nucleon) | 2013-2015 (the electron specifically) | 3 and 5 |
| `lorentz/vacuum-dispersion-grb`, `vacuum-dispersion-lhaaso` | 1999 (Biller et al., TeV) | 1969 (Crab pulsar, optical) | 3: the optical null does not bear on a delay per GeV |
| `dynamics/preferred-frame-gravity` | 1972 (Nordtvedt and Will) | 1976 (gravimeters) | 5 |
| `dynamics/g-dot` | 1971 (planetary radar) | 1976-1983 (lunar ranging, Viking) | 5 |
| `particle/neutrino-oscillations` | 1998 (Super-Kamiokande) | 1968 (Davis's solar deficit) | 1: the deficit was not established as oscillation until 2001-02; rule 5 could be read the other way |
| `particle/proton-decay-superkamiokande` | 1954 (Reines, Cowan and Goldhaber) | 1983 (IMB, this decay mode) | 3 and 5 |
| `particle/parton-sums`, `lepton-universality`, `leptonic-decay-rates`, `regge-trajectories` | 1973, 1958, 1941, 1965 | 1991, 1989, 1982, 1975 | 4: the earliest of several quantities asked |
| `particle/tau-mass` | 1975 (Perl et al.) | none; 1975 is the first year of the last era | - |
| `cosmology/shoes-distance-ladder` | 1929 (Hubble's law with Cepheid-based distances) | 1992 (Cepheid-calibrated supernovae) | 1 |
| `cosmology/cosmic-chronometers` | 2005 (first H(z) from galaxy ages) | 1929 (the expansion) | 1: the quantity asked is the rate in the past, which Hubble did not measure |
| the supernova Hubble diagrams (Pantheon+, DES, Union3) | 1998 (curvature to z near 1) | 1929 (the linear law) | 1: the question asked is the shape out to z above 1 |
| `cross/big-g-matter-wave` | 2007 (atoms) | 1798 (Cavendish) | 1: the question is whether matter waves read the same constant |
| `cross/white-dwarf-mass-radius` | 1915 (Sirius B) | 1998 (several stars with parallaxes) | 5 |
| `gravity/gravitational-redshift` | 1960 (Pound and Rebka) | 1925 (Adams) | 5, second sentence |
| `atomic/heliumlike-term-values`, `heliumlike-ionization`, `valence-electron-ionization` | 1925, 1925, 1890 | 1930 (Edlen), 1930, 1924 (Millikan and Bowen) | 4 |
| `atomic/mercury-lande-g` | 1897 (Preston, zinc and cadmium) | 1900-02 (Runge and Paschen, mercury) | 5 |
| `atomic/rydberg-from-e-m-h-1924` | 1890 (Rydberg's constant) | 1913-1916 (when e, e/m and h were known well enough for the comparison) | 1: the quantity asked is the constant |
| `nuclear/excitation-energies` | 1930 | 1922 (levels of heavy nuclei, Ellis) | 4: the nuclei asked |
| `nuclear/separation-energies` | 1934 | 1927 (Aston's masses) | 5: the 1927 masses were not accurate enough for differences of neighbours |
| `radiation/compton-cross-section-xcom` | 1917 (Ishino, quoted by Compton) | 1930 (Klein-Nishina checked) | 5 |
| `matter/noble-liquids-clausius-mossotti-1969`, `noble-condensed-dispersion-1969` | 1880 (Lorenz, liquids against vapours) | 1960s (the noble liquids themselves) | 1; I do not know the first measurement on liquid argon |
| `matter/helium-refractivity-1976`, `gas-dispersion-vacuum-uv-1976` | 1896, 1865 | 1910 (dispersion of helium; krypton) | 4 |
| `particle/neutrality-of-matter-sf6` | 1925 (Piccard and Kessler) | 1960-1973 (molecular beams, acoustic method) | 3 and 5 |
| `matter/glass-maxwell-loss-peak` | 1949 | 1960s | 5 |

<!-- age-of-discovery: end -->

<!-- generated by docs/session3/eras_rows.py: do not edit below this line -->

## Every eval not listed above

Written by `docs/session3/eras_rows.py` from the `year` and `sectors` keys of each `eval.yaml`; 78 evals.
The last column is the first citation in the eval's data list (or its title where it cites none), so that the
year can be checked against it. The reasons for the year and the sectors are in each eval's own README.

| eval | year | era | sectors | counted | scored data, as cited in the eval |
|---|---|---|---|---|---|
| atomic/franck-hertz-1914 | 1914 | 1900-1929 | quantum, electromagnetism | yes | J. Franck and G. Hertz, Verh. Dtsch. Phys. Ges. 16, 457 (1914) |
| atomic/mercury-lande-g | 2006 | 1975 to today | quantum, electromagnetism | no | Kramida, Ralchenko, Reader and NIST ASD Team (2024), DOI 10.18434/T4W30F; primary source E. B. Saloman 2006, levels re-optimized by A. Kramida 2010 (… |
| atomic/muonic-helium3-lamb-shift | 2023 | 1975 to today | quantum, nuclear | no | K. Schuhmann et al. (CREMA collaboration), The helion charge radius from laser spectroscopy of muonic helium-3 ions, arXiv:2305.11679; the input radi… |
| atomic/muonic-hydrogen-lamb-shift | 2013 | 1975 to today | quantum, nuclear | yes | P. J. Mohr, D. B. Newell, B. N. Taylor and E. Tiesinga, CODATA recommended values of the fundamental physical constants: 2022, arXiv:2409.03787; the… |
| atomic/muonic-lamb-shift-by-radius-source | 2016 | 1975 to today | quantum, nuclear | no | CODATA 2022 (arXiv:2409.03787); Bernauer et al. (A1), arXiv:1007.5076; Pohl et al., arXiv:1607.03165; PRad-II proposal, arXiv:2009.10510 |
| atomic/rydberg-from-e-m-h-1924 | 1924 | 1900-1929 | quantum | yes | R. A. Millikan, The Electron, 2nd ed. (University of Chicago Press, 1924), chapter IX, p. 214, quoting his own e (1917), Duane's h from X-rays and Bu… |
| atomic/sodium-doublets | 2008 | 1975 to today | quantum | no | Kramida, Ralchenko, Reader and NIST ASD Team (2024), DOI 10.18434/T4W30F; primary source J. E. Sansonetti 2008 (as stated in the ASD output) |
| atomic/sodium-term-values | 2008 | 1975 to today | quantum | yes | Kramida, Ralchenko, Reader and NIST ASD Team (2024), DOI 10.18434/T4W30F; primary source J. E. Sansonetti 2008 (as stated in the ASD output) |
| atomic/valence-electron-ionization | 2024 | 1975 to today | quantum | yes | Kramida, Ralchenko, Reader and NIST ASD Team (2024), doi:10.18434/T4W30F |
| cosmology/cmb-acoustic-peak-heights | 2018 | 1975 to today | cosmology | yes | Planck Collaboration, Planck 2018 results. V. CMB power spectra and likelihoods, A&A 641, A5 (2020) |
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
| dynamics/gw250114-ringdown | 2025 | 1975 to today | gravity | yes | LIGO-Virgo-KAGRA, arXiv:2509.08099 (2025); A. G. Abac et al., Phys. Rev. Lett. 135, 111403 (2025) |
| dynamics/pulsar-white-dwarf-orbital-decay | 2013 | 1975 to today | gravity | yes | Gupta, Herrero-Valea, Blas, Barausse, Cornish, Yagi & Yunes, arXiv:2104.04596 (Table 1, compiled from Freire et al. 2012, Antoniadis et al. 2013, Laz… |
| dynamics/saturn-external-field-quadrupole | 2014 | 1975 to today | gravity | yes | Hees, Folkner, Jacobson & Park, Phys. Rev. D 89, 102002 (2014), as quoted by Hees, Famaey, Angus & Gentile, arXiv:1510.01369 (2016), Eq. 13 |
| electromagnetism/casimir-parallel-plates-2002 | 2002 | 1975 to today | electromagnetism, quantum | yes | G. Bressi, G. Carugno, R. Onofrio and G. Ruoso, Phys. Rev. Lett. 88, 041804 (2002) |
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
| galaxies/bullet-cluster-2006 | 2006 | 1975 to today | galaxies, cosmology | yes | M. Bradac et al., Strong and weak lensing united III: measuring the mass distribution of the merging galaxy cluster 1E0657-56, ApJ 652, 937 (2006) |
| galaxies/kmos3d-peak-speed | 2017 | 1975 to today | gravity, cosmology | yes | Uebler et al. 2017, ApJ 842, 121 (arXiv:1703.04321) |
| galaxies/wide-binaries-banik2024 | 2023 | 1975 to today | gravity | no | Banik, Pittordis, Sutherland, Famaey, Ibata, Mieske & Zhao, arXiv:2311.03436 (2024) |
| galaxies/wide-binaries-chae2023 | 2023 | 1975 to today | gravity | no | K.-H. Chae, arXiv:2305.04613 (2023) |
| gravity/short-range-inverse-square | 2020 | 1975 to today | gravity | yes | Kapner, Cook, Adelberger, Gundlach, Heckel, Hoyle & Swanson, Phys. Rev. Lett. 98, 021101 (2007); Lee, Adelberger, Cook, Fleischer & Heckel, arXiv:200… |
| lorentz/fine-structure-drift | 2013 | 1975 to today | electromagnetism | yes | C. M. Will, Living Rev. Relativity 17, 4 (2014), Table 1 (a compilation; the measurements are his refs. [55, 164, 227], [91, 151, 293], [287], [376,… |
| lorentz/vacuum-dispersion-lhaaso | 2022 | 1975 to today | electromagnetism | yes | Z. Cao et al. (LHAASO Collaboration), Stringent Tests of Lorentz Invariance Violation from LHAASO Observations of GRB 221009A, arXiv:2402.06009 |
| matter/brownian-ne-fletcher-1911 | 1911 | 1900-1929 | thermal, electromagnetism | no | H. Fletcher, Phys. Rev. 33, 81 (1911) and Le Radium 8, 279 (1911), as tabulated in R. A. Millikan, The Electron (University of Chicago Press, 1917 an… |
| matter/gas-dispersion-vacuum-uv-1976 | 1976 | 1975 to today | electromagnetism | no | P. L. Smith, M. C. E. Huber and W. H. Parkinson, Phys. Rev. A 13, 1422 (1976), as transcribed by the database |
| matter/helium-refractivity-1976 | 1976 | 1975 to today | quantum, electromagnetism | no | P. L. Smith, M. C. E. Huber and W. H. Parkinson, Phys. Rev. A 13, 1422 (1976), as transcribed by the database |
| matter/noble-condensed-dispersion-1969 | 1969 | 1930-1974 | electromagnetism | no | T. Larsen, Z. Physik 88, 389 (1934), as transcribed by the database |
| matter/noble-liquids-clausius-mossotti-1969 | 1969 | 1930-1974 | electromagnetism | no | T. Larsen, Z. Physik 88, 389 (1934), as transcribed by the database |
| mechanics/cavendish-earth-density-1798 | 1798 | before 1800 | gravity | yes | H. Cavendish, Phil. Trans. R. Soc. 88, 469 (1798) |
| particle/alpha-s-jets | 2015 | 1975 to today | particle | yes | Crystal Ball Collaboration, Measurement of the direct photon spectrum from Upsilon(1S) decays, Phys. Lett. B 267 (1991) 286 (as given in the HEPData… |
| particle/colour-factors | 2001 | 1975 to today | particle | yes | DELPHI Collaboration, Experimental study of the triple-gluon vertex, Phys. Lett. B 255 (1991) 466 (journal reference as given in the HEPData record) |
| particle/glueball-candidates | 2024 | 1975 to today | particle | no | F. Takahashi et al. (Particle Data Group), Int. J. Mod. Phys. A 41, 2630011 (2026) |
| particle/lepton-universality | 2024 | 1975 to today | particle | yes | S. Navas et al. (Particle Data Group), Phys. Rev. D 110, 030001 (2024) and 2025 update |
| particle/muon-anomaly | 2025 | 1975 to today | particle | yes | F. Takahashi et al. (Particle Data Group), Int. J. Mod. Phys. A 41, 2630011 (2026); the value is D. P. Aguillard et al. (Muon g-2), 2025, combined wi… |
| particle/muon-decay-parameters | 2011 | 1975 to today | particle | yes | F. Takahashi et al. (Particle Data Group), Int. J. Mod. Phys. A 41, 2630011 (2026); dominant inputs: R. Bayes et al. (TWIST) 2011, J. F. Bueno et al.… |
| particle/muon-pair-asymmetry | 2004 | 1975 to today | electromagnetism, particle | yes | G. Abbiendi et al. (OPAL), Eur. Phys. J. C 33 (2004) 173, arXiv:hep-ex/0309053 |
| particle/neutrality-of-matter-sf6 | 2011 | 1975 to today | particle | yes | G. Bressi, G. Carugno, F. Della Valle, G. Galeazzi, G. Ruoso and G. Sartori, arXiv:1102.2766 (Phys. Rev. A 83, 052101 (2011), journal reference from… |
| particle/parton-sums | 2021 | 1975 to today | particle | yes | CT18: arXiv:1908.11394; MSHT20: arXiv:2012.04684; NNPDF4.0: arXiv:2109.02653 (references as printed in the .info files of the sets) |
| particle/proton-decay-superkamiokande | 2015 | 1975 to today | particle | yes | K. Abe et al. (Super-Kamiokande Collaboration), arXiv:1610.03597 (Phys. Rev. D 95, 012004 (2017), journal reference from memory) |
| particle/regge-trajectories | 2025 | 1975 to today | particle | yes | S. Navas et al. (Particle Data Group), Phys. Rev. D 110, 030001 (2024) and 2025 update |
| particle/three-jet-energy-sharing | 1991 | 1975 to today | particle | no | L3 Collaboration, A test of QCD based on 3-jet events from Z0 decays, Phys. Lett. B 263 (1991) 551 (as given in the HEPData record) |
| particle/three-jet-rate-energy | 1991 | 1975 to today | particle | yes | JADE Collaboration, Experimental investigation of the energy dependence of the strong coupling strength, Phys. Lett. B 213 (1988) 235 (as given in th… |
| particle/z-pole-tau-polarization | 2001 | 1975 to today | particle | yes | A. Heister et al. (ALEPH), Eur. Phys. J. C 20 (2001) 401, arXiv:hep-ex/0104038 |
| quantum/bell-atoms-munich-2016 | 2016 | 1975 to today | quantum | yes | W. Rosenfeld, D. Burchardt, R. Garthoff, K. Redeker, N. Ortegel, M. Rau and H. Weinfurter, Phys. Rev. Lett. 119, 010402 (2017); arXiv:1611.04604 |
| quantum/bell-photons-innsbruck-1998 | 1998 | 1975 to today | quantum, electromagnetism | yes | G. Weihs, T. Jennewein, C. Simon, H. Weinfurter and A. Zeilinger, Phys. Rev. Lett. 81, 5039 (1998); arXiv:quant-ph/9810080 |
| quantum/bell-photons-nist-2015 | 2015 | 1975 to today | quantum, electromagnetism | yes | L. K. Shalm et al., Phys. Rev. Lett. 115, 250402 (2015); arXiv:1511.03189; data: NIST 'belltestdata' repository, folder Peters_Data_Calculations |
| quantum/bell-spins-delft-2015 | 2015 | 1975 to today | quantum | no | B. Hensen et al., arXiv:1508.05949 (Nature 526, 682 (2015), journal reference from memory) |
| quantum/collapse-radiation-gran-sasso | 2015 | 1975 to today | quantum | yes | S. Donadi, K. Piscicchia, C. Curceanu, L. Diosi, M. Laubenstein and A. Bassi, arXiv:2111.13490 (Nature Physics 17, 74 (2021), journal reference from… |
| quantum/contextuality-ions-2009 | 2009 | 1975 to today | quantum | yes | G. Kirchmair et al., State-independent experimental test of quantum contextuality, Nature 460, 494 (2009) |
| quantum/delayed-choice-single-photon-2006 | 2006 | 1975 to today | quantum, electromagnetism | no | V. Jacques, E Wu, F. Grosshans, F. Treussart, P. Grangier, A. Aspect and J.-F. Roch, arXiv:quant-ph/0610241 (Science 315, 966 (2007), from memory) |
| quantum/ghz-four-photons-2003 | 2003 | 1975 to today | quantum, electromagnetism | yes | Z. Zhao, T. Yang, Y.-A. Chen, A.-N. Zhang, M. Zukowski and J.-W. Pan, arXiv:quant-ph/0302137 (Phys. Rev. Lett. 91, 180401 (2003), from memory) |
| quantum/hong-ou-mandel-quantum-dot | 2026 | 1975 to today | quantum, electromagnetism | no | Zenodo record 18234291 (the number is in the folder name; authors, title and paper are not on this machine) |
| quantum/multipath-interference-2017 | 2017 | 1975 to today | quantum | yes | T. Kauten, R. Keil, T. Kaufmann, B. Pressl, C. Brukner and G. Weihs, New J. Phys. 19, 033017 (2017) |
| quantum/photon-antibunching-quantum-dot | 2026 | 1975 to today | quantum, electromagnetism | no | Zenodo record 18234291 (the number is in the folder name; authors, title and paper are not on this machine) |
| quantum/positron-talbot-lau-2019 | 2019 | 1975 to today | quantum | no | S. Sala, A. Ariga, A. Ereditato, R. Ferragut, M. Giammarchi, M. Leone, C. Pistillo and P. Scampoli, Sci. Adv. 5, eaav7610 (2019) |
| radiation/alpha-decay-half-lives | 2020 | 1975 to today | nuclear, quantum, electromagnetism | yes | ENSDF (half-lives and branching fractions; evaluators and cut-off dates per nuclide in the file) and M. Wang et al., The AME 2020 atomic mass evaluat… |
| radiation/compton-cross-section-xcom | 1987 | 1975 to today | quantum, electromagnetism | no | M. J. Berger, J. H. Hubbell et al., XCOM: Photon Cross Sections Database, NIST Standard Reference Database 8 (first issued 1987 as NBSIR 87-3597; cit… |
| radiation/compton-edge-hpge | 2013 | 1975 to today | quantum, electromagnetism | yes | kelp sample in a Marinelli beaker, ORTEC PopTop HPGe in a lead cave, acquired 2013-10-11 (file header) |
| radiation/k-alpha-x-ray-lines | 2003 | 1975 to today | quantum, electromagnetism | yes | R. D. Deslattes, E. G. Kessler Jr., P. Indelicato, L. de Billy, E. Lindroth and J. Anton, X-ray transition energies: new approach to a comprehensive… |
| radiation/pair-escape-peaks-hpge | 2013 | 1975 to today | quantum, electromagnetism, particle | yes | kelp sample in a Marinelli beaker, ORTEC PopTop HPGe in a lead cave, acquired 2013-10-11 (file header) |

Of these, 34 declare more than one sector: atomic/franck-hertz-1914, atomic/mercury-lande-g, atomic/muonic-helium3-lamb-shift, atomic/muonic-hydrogen-lamb-shift, atomic/muonic-lamb-shift-by-radius-source, cosmology/cmb-spectrum-firas, cosmology/dark-energy-density, cosmology/planck2018-radiation-density, cross/big-g-matter-wave, cross/primordial-helium, electromagnetism/casimir-parallel-plates-2002, electromagnetism/compton-shift-1923, electromagnetism/gyromagnetic-barnett-1915, electromagnetism/photoelectric-millikan-1916, electromagnetism/quantum-hall-graphene-gaas-2011, electromagnetism/stern-gerlach-1922, electromagnetism/triboelectric-series-polymers, electromagnetism/triboelectric-sign-inorganic, galaxies/bullet-cluster-2006, galaxies/kmos3d-peak-speed, matter/brownian-ne-fletcher-1911, matter/helium-refractivity-1976, particle/muon-pair-asymmetry, quantum/bell-photons-innsbruck-1998, quantum/bell-photons-nist-2015, quantum/delayed-choice-single-photon-2006, quantum/ghz-four-photons-2003, quantum/hong-ou-mandel-quantum-dot, quantum/photon-antibunching-quantum-dot, radiation/alpha-decay-half-lives, radiation/compton-cross-section-xcom, radiation/compton-edge-hpge, radiation/k-alpha-x-ray-lines, radiation/pair-escape-peaks-hpge.
A declared second sector is the eval author's reading under the conventions at the top of this file; whether the two
sectors meet in one calculation, which is what the board lacks, is argued in each eval's README.
