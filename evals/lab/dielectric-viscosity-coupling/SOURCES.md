# dielectric-viscosity-coupling: sources

Every number in data/coupling.tsv is copied from, or computed by extract.py from, two archives
of the Roskilde University "Glass and Time" data repository (glass.ruc.dk/data). Nothing was
typed in. Rerun with `python3 extract.py`.

## Files

| what | archive (under ~/Uploads/15_datasets-extra-hepdata-glass-cavitation/data3/glass-roskilde/) | members |
|---|---|---|
| dielectric loss-peak frequencies | roskilde_J_Chem_Phys_136_081102.zip, sha256 e7b3f17c...61dc7b | J_Chem_Phys_136_081102_data/DC704/dc704_epsilon.dat, .../5PPE/5PPE_epsilon.dat |
| dc shear viscosities | roskilde_J_Chem_Phys_138_12A543.zip, sha256 599c42c0...bb171e | J_Chem_Phys_138_12A543_data/DC704/shearViscosity.dat, .../PPE/shearViscosity.dat |

Publications, as named in the ReadMe files: B. Jakobsen, T. Hecksher, T. Christensen, N. B.
Olsen, J. C. Dyre and K. Niss, "Communication: Identical temperature dependence of the time
scales of several linear-response functions of two glass-forming liquids", J. Chem. Phys. 136,
081102 (2012); T. Hecksher, N. B. Olsen, K. A. Nelson, J. C. Dyre and T. Christensen, J. Chem.
Phys. 138, 12A543 (2013), Fig. 11. The papers are not in ~/Uploads; only the archives and
their ReadMe files were read.

Liquids: tetramethyl-tetraphenyl-trisiloxane (DC704) and 5-polyphenyl-4-ether (5PPE), two van
der Waals liquids.

## Columns

* log10_f_peak_Hz: second column of <liquid>_epsilon.dat (ReadMe: "temperature
  log_10(characteristic frequency)"; the characteristic frequency of the dielectric data is
  the loss-peak frequency).
* log10_eta_TTS, log10_eta_dc, log10_eta_helmholtz: columns 2-4 of shearViscosity.dat (ReadMe:
  "eta from TTS extrapolation, eta from dc limit of complex viscosity (defined as
  eta=G/i\omega), eta determined from the Helmholtz relaxator in the PBG (bulk transducer)";
  values are log10 of eta in Pa s).
* log10_eta_Pa_s: mean of the methods available at that temperature (the input given to
  theories). sigma_log10_eta: half their range, floored at the rms half-range over the
  temperatures of that liquid with at least two methods (0.019 decade for DC704, 0.075 for
  5PPE).
* sigma_log10_f: the files give no uncertainty. Each point of the full dielectric file is
  predicted by a parabola in T through its four nearest neighbours; the rms prediction error
  (0.015 decade for DC704, 0.005 for 5PPE) is used. It measures scatter, not a common
  systematic error.
* A temperature is used when both files list it (9 for DC704, 15 for 5PPE). is_reference
  marks the temperature nearest the middle of the range (222.0 K and 262.5 K); that state is
  handed to the theory and not scored, leaving 22 scored points.

## Scoring choices

* The viscosity is an input, so its uncertainty is added in quadrature to that of the peak
  frequency, with weight one. That is exact for a theory in which the peak frequency is
  inversely proportional to viscosity and an approximation for others.
* One free offset per liquid (two nuisance directions, the same for every theory) absorbs the
  error of the reference state. The eval therefore tests how the peak moves, not where it is
  in absolute terms: no molecular size is needed or tested.

## Model dependence and judgment calls

* The three viscosity methods are not equivalent: the TTS extrapolation assumes
  time-temperature superposition of the shear spectra; the Helmholtz-resonator value uses a
  model of the resonator. For 5PPE they disagree by 0.2-0.27 decade where they overlap
  (260-270 K), which is why its viscosity uncertainty is the largest term of the budget. Above
  262.5 K only the Helmholtz value exists, below 257.5 K only the shear-transducer ones; the
  switch between methods is inside the scored range.
* Dielectric and shear data come from different cells in the same type of cryostat; the
  archives state no temperature uncertainty between them. A 0.1 K mismatch would move the
  viscosity by about 0.03 decade, inside the budget for 5PPE and comparable to it for DC704.
* The loss-peak frequencies were determined by the authors from their spectra; the procedure
  is described in the paper, which was not available here.

## What the eval found when written (2026-12-15)

Debye-Stokes-Einstein (peak frequency proportional to T/eta; standard): chi2 23.1 for 22
points and 2 offsets, p = 0.28. Noise: distance above 100.

## binyamin-at

Makes no prediction: the manuscripts contain no statement about dielectric relaxation or about
rotational diffusion in liquids.
