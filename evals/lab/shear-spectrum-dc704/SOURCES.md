# shear-spectrum-dc704: sources

Every number in data/ is copied from, or computed by extract.py from, two archives of the
Roskilde University "Glass and Time" data repository (glass.ruc.dk/data). Nothing was typed in.
Rerun with `python3 extract.py` inside this directory; it rewrites data/ byte for byte.

## Files

| what | archive (under ~/Uploads/15_datasets-extra-hepdata-glass-cavitation/data3/glass-roskilde/) | members |
|---|---|---|
| spectra and viscosities (the data) | roskilde_J_Chem_Phys_138_12A543.zip, sha256 599c42c0...bb171e | J_Chem_Phys_138_12A543_data/DC704/shearTemp.dat, shearFr.dat, shearRe.dat, shearIm.dat, shearViscosity.dat |
| an earlier, independent campaign on the same liquids (error model only) | roskilde_J_Chem_Phys_123_234511.zip, sha256 7d3ba852...c651d7 | J_Chem_Phys_123_234511_data/{DC704,PPE}/shearTemp.dat, shearFr.dat, shearRe.dat, shearIm.dat |

Publications, as named in the archives' ReadMe files: T. Hecksher, N. B. Olsen, K. A. Nelson,
J. C. Dyre and T. Christensen, "Mechanical spectra of glass-forming liquids. I. Low-frequency
bulk and shear moduli of DC704 and 5-PPE measured by piezoceramic transducers", J. Chem. Phys.
138, 12A543 (2013); B. Jakobsen, K. Niss and N. B. Olsen, J. Chem. Phys. 123, 234511 (2005).
The papers themselves are not in ~/Uploads; only the archives and their ReadMe files were read.

Liquid: tetramethyl-tetraphenyl-trisiloxane (Dow Corning 704 diffusion-pump oil), abbreviated DC704.

## data/spectra.tsv

Columns T_K, f_Hz, G_storage_GPa, G_loss_GPa are the entries of shearTemp.dat, shearFr.dat,
shearRe.dat, shearIm.dat (ReadMe: "shearRe(n,m)+i*shearIm(n,m) is the total complex shear
modulus at temperature shearTemp(m) and frequency shearFr(n)", in GPa; NaN = no data or below
the resolution limit). Reductions, all in extract.py:

* temperatures: those where the maximum of G'' lies at least 10 grid points inside the measured
  band on both sides and shearViscosity.dat has a value from one of the two shear-transducer
  methods (210-226 K, nine temperatures);
* every second frequency is kept (neighbouring points share their systematic errors; this
  halves the count without losing band);
* use_storage / use_loss = 0 where that component is below 0.01 GPa. The files contain values
  of about that size and of either sign at the low-frequency end, so this is the working
  resolution; such points are not scored.

## data/landmarks.tsv (the inputs given to theories)

* f_peak_Hz: position of the maximum of a parabola fitted to ln G'' against ln f through the
  7 grid points centred on the largest G''. sigma_ln_f_peak: half the range of that position
  over windows of 5, 7, 9 and 11 points.
* log10_eta_Pa_s: shearViscosity.dat has three columns per temperature (ReadMe: "eta from TTS
  extrapolation, eta from dc limit of complex viscosity (defined as eta=G/i\omega), eta
  determined from the Helmholtz relaxator in the PBG (bulk transducer)"; the values are
  log10 of eta in Pa s, which is not stated in the ReadMe but follows from their size and
  from eta = G''/omega at the lowest frequencies of the spectra). The input is the mean of the
  first two (both from the shear spectra). sigma_log10_eta: half the range over all methods
  available at that temperature, floored at the rms of those half-ranges over the
  temperatures used.

## data/error_model.json

The archives give no uncertainties. They are estimated from reproducibility: both liquids
were measured twice, in 2005 and in 2013, with different transducers and samples.

* sigma_shape_ln = 0.052: for each 2013 temperature the 2005 spectrum with the nearest
  loss-peak frequency (within half a decade) is taken; both are divided by their own loss-peak
  frequency and height; the rms difference of ln G' and of ln G'' on the common range is
  recorded (26 numbers, listed in the file). The rms of those, divided by sqrt(2) because a
  difference of two campaigns has twice the variance of one, is used as an uncorrelated
  per-point uncertainty of ln G.
* sigma_level_ln = 0.21: the two campaigns disagree on the height of the loss peak by 11-15 %
  (5PPE) and 45-48 % (DC704). The rms of ln(ratio), divided by sqrt(2), is used as one
  calibration factor common to all points of the liquid.

Both numbers pool the two liquids. Per liquid, the shape number would be 0.032 (DC704) and
0.067 (5PPE); the pass/fail outcomes reported below do not change with that choice.

## Model dependence and judgment calls

* G' and G'' are obtained from the electrical capacitance of the piezoelectric gauge through a
  model of the device, not of the liquid. No theory of the liquid enters.
* The "TTS extrapolation" viscosity assumes time-temperature superposition of the shear
  spectra; the "dc limit" viscosity does not, but at the lowest temperatures the terminal
  regime is barely inside the band. The mean of the two is used and their disagreement is in
  the error budget. Both come from the same spectra that are scored, so the viscosity input
  is a landmark of the spectrum (its low-frequency limit), not an independent measurement;
  the independent Helmholtz-resonator values exist only at the highest temperatures and
  agree within 0.03 decade for DC704 and 0.2-0.27 decade for 5PPE.
* The loss-peak frequency is likewise a landmark of the scored spectrum. The question is
  therefore about the shape and level of the spectrum given two of its landmarks.
* The loss-peak-frequency uncertainty is propagated with the measured slope of the data
  (eval.py), which is exact for any theory of the form G = eta * omega_peak * g(omega/omega_peak).
* The temperature scales of the two campaigns differ by about 1.5 K for DC704 (same loss-peak
  frequency at 224.0 K in 2013 and 225.5 K in 2005). Only the 2013 data are scored, and
  temperature is not an input, so this does not enter.
* Scoring on logarithms gives every decade of modulus equal weight.

## What the eval found when written (2026-12-15)

single Maxwell element (newton): distance 18 on both liquids. Empirical extended-Maxwell
response with two shape parameters fitted on DC704 (standard): DC704 chi2 244 for 586 points;
5PPE, parameters frozen, chi2 1393 for 453 points (distance 1.75, fails). shear-spectrum-dc704
therefore names standard as reference and shear-spectrum-5ppe has reference: null: no accepted
theory predicts the spectrum of a liquid from its viscosity and loss-peak frequency, and the
shape fitted on one liquid does not transfer to the other within the reproducibility of the
measurement.

## binyamin-at

Makes no prediction here. "Cavitation Mechanics" (Lecture 7, L949-L962 at commit 1e07bee) and
the Cheat Sheet (L1840-L1844) write down Maxwell's single-relaxation-time moduli, but for the
vacuum; the manuscripts say nothing about the shear spectrum of a laboratory liquid. The
single Maxwell element is scored as the classical baseline in theories/newton/cap_lab.py.
