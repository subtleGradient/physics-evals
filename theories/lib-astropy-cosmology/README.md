# lib-astropy-cosmology: astropy.cosmology as it ships

**What the code is.** [Astropy](https://www.astropy.org) is the common Python library of professional
astronomy; its subpackage astropy.cosmology computes distances, ages and expansion rates of
Friedmann-Lemaitre-Robertson-Walker models and ships named realizations with published parameters. This
row uses version 8.0.3 and the built-in realization Planck18: flat Lambda-CDM with H0 = 67.66 km/s/Mpc,
Omega_m = 0.30966, Omega_b = 0.04897, T_cmb = 2.7255 K, N_eff = 3.046 and one neutrino of 0.06 eV, which
the library attributes to Planck 2018 Paper VI, Table 2 (TT,TE,EE+lowE+lensing+BAO). The numbers were read
from repr(Planck18) of the installed library, not typed from memory.

**Who uses it.** Observers and survey pipelines: when a paper says "we assume a Planck 2018 cosmology",
this object is very often what was called.

**What it is asked.** The cosmology pack's questions, through modules/cosmology.py, which contains no
physics: distmod, comoving_transverse_distance, H and Tcmb of the library, unit conversions, and two
combinations formed exactly as the evals define them (the (1 + z_hel) factor of the luminosity distance;
the volume-averaged BAO distance).

**What it cannot do.** It integrates the homogeneous background only. It has no sound horizon, so it
abstains on cosmology/planck2018-acoustic-scale and cosmology/desi-dr2-bao-absolute; it computes no
primordial spectrum; its dark-energy density is a fitted parameter, so it abstains on
cosmology/cosmological-constant-magnitude; it has no method for time dilation. Everything outside the
cosmology pack is out of scope.

**What the row shows.** The status quo as shipped to astronomers, with parameters fitted by the Planck
Collaboration to the CMB and to BAO surveys earlier than DESI, and to none of the supernova, chronometer or
DESI data it is scored on here. Last run (no probes, 2026-12-15): PASS on the microwave-background
temperature, the cosmic chronometers, every supernova eval (Pantheon+, DES 5-year, DES Dovekie, Union3;
chi2/dof 0.88 to 1.54) and the three BAO evals (DESI DR2 chi2/dof 1.06); FAIL on the Cepheid distance
ladder (chi2/dof 9.0, 5.1 sigma), which is the Hubble tension as the library ships it. The answers agree
with theories/status-quo to the extent that the two use nearly the same two numbers; the difference is
that nothing was fitted here. The row's passes on the supernovae, the chronometers and DESI are therefore
out of sample, which the status quo's own cosmology cells (its Omega_m and H0 refitted in this repository
to the counted cosmology evals) are not. One exception: Planck's fit included the BOSS DR12 BAO points,
which are part of cosmology/sdss-eboss-bao (shown, not counted); that cell is flagged in-sample.

**What it costs.** The row declares libraries: [astropy] and is charged the whole installed package:
86 million bits of description length (1453 files, 49 MB of source reduced to skeletons and compressed),
against a few thousand for a theory written out here. That is the honest length of "call the library".

**Who is favoured.** Nobody new: this is the same physics as the status quo. It is of kind 'engineering',
drawn apart from the theories, not on the frontier and not eligible for badges.
