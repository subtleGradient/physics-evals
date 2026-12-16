# lib-camb: CAMB with the Planck 2018 parameters

**What the code is.** [CAMB](https://camb.info) 2.0.5 (Lewis, Challinor and Lasenby): the
Einstein-Boltzmann solver that computes the spectra of the microwave background and of the matter
distribution from a handful of cosmological parameters. Compiled Fortran with a Python interface,
installed from PyPI.

**Who uses it.** Every CMB and large-scale-structure collaboration (Planck, ACT, SPT, DESI, Euclid) runs
CAMB or its sibling CLASS inside its likelihoods. The Planck parameter tables were produced with it.

**What it is asked.** The cosmology pack, through modules/cosmology.py (no physics in the adapter). The
three declared parameters are the Planck 2018 base Lambda-CDM values H0 = 67.36, Omega_m = 0.3153,
omega_b h^2 = 0.02237 (Table 2 of arXiv:1807.06209, as typed with the page in
data/planck-2018/cmb_summary.yaml); everything else is CAMB's default (one neutrino of 0.06 eV,
T_cmb = 2.7255 K, its own recombination history). Where an eval gives the baryon density as an input, the
input is used; the redshifts of decoupling and of the drag epoch are CAMB's own, not the evals'.

**Last run (no probes, 2026-12-15).**

| eval | result |
|---|---|
| cosmology/planck2018-acoustic-scale | PASS, 0.5 sigma, flagged 'restated': the parameters were fitted by Planck to the spectra this angle summarizes, and the fit was made with this code |
| cosmology/desi-dr2-bao-absolute (shown) | PASS at 2.8 sigma (chi2/dof 2.3): CAMB's own sound horizon, nothing profiled; the known mild tension of DESI with the Planck parameters |
| cosmology/desi-dr2-bao, desi-dr1-bao, sdss-eboss-bao | PASS (chi2/dof 1.2, 1.3, 0.9) |
| pantheonplus, des-sn5yr, des-dovekie, union3 (full and nodes) | PASS (chi2/dof 0.88 to 1.47) |
| cosmology/cosmic-chronometers | PASS |
| cosmology/shoes-distance-ladder | FAIL, 5.4 sigma: the Hubble tension as the code ships it |

It abstains on the primordial spectrum (n_s and r are inputs of the code), on the dark-energy density
(a fitted input), and on T(z) and time dilation (no method returns them).

**What the row shows.** The status quo of cosmology as the professionals run it, with parameters nobody
here fitted: out of sample on supernovae, chronometers and DESI, in sample on the acoustic angle. Against
lib-astropy-cosmology it adds the two cells that need a sound horizon. Against theories/status-quo, whose
sound horizon is a short integral written out in this repository, it is the full calculation; the two agree
on the acoustic angle to the eval's 0.03%.

**What it costs.** libraries: [camb]: the compiled solver and its Python wrappers, charged whole:
18.5 million bits of description length.

**Who is favoured.** Nobody new: the same physics as lambda-cdm.
