# Cosmology evals: the expansion history

Capabilities: `spec/capabilities.d/cosmology.yaml`.  Adapters (FLRW metric, photon number
conserved): `pe/adapters/cosmology.py`.

| eval | split | points scored | asks | what it tests |
|---|---|---|---|---|
| sn-pantheon-plus | train | 25 nodes (1590 SNe) | distance_modulus | shape of m(z), 0.01 < z < 2.26 |
| bao-sdss | train | 13 | bao | D_M/r_d, D_H/r_d, D_V/r_d, 0.15 <= z <= 2.33 |
| bao-desi-dr2 | test | 13 | bao | the same, independent survey, 2-3 times more precise |
| sn-des-dovekie | test | 18 nodes (1820 SNe) | distance_modulus | shape of m(z), mostly independent SNe |
| sn-union3 | test | 22 nodes (2087 SNe) | distance_modulus | shape of m(z), independent analysis of mostly the same SNe |
| cosmic-chronometers | test | 15 | hubble_rate | H(z) in absolute units |
| cmb-acoustic-scale | test | 1 | cmb_acoustic_scale | theta_* at z = 1090 from parameters fitted at z < 2.4 |
| h0-distance-ladder | test, open problem | 2 (1 dof) | distance_modulus, hubble_constant | H0 in absolute units, locally |

How parameters flow.  Shape parameters (Omega_m and the like) and the BAO ruler in Hubble
units are fitted on the two train evals.  The standard theory predicts the ruler r_d from the
baryon density, so the train BAO data also fix its H0; the chronometers and the ladder then
test that H0, and the ladder fails it (the Hubble tension).  A theory that declares H0 as a
free number has it fitted on those two test evals, flagged "fitted on test".  Test evals are
scored with the uncertainty of the train-fitted parameters added by the harness.

Every SOURCES.md says where each number came from and how the measurement depends on models.
Each eval has an `extract.py` that rebuilds `data/` from ~/Uploads.

## Not included, and why

- **Planck compressed distance priors (R, l_A, omega_b)** (Chen, Huang and Wang 2019,
  arXiv:1808.05724).  Not theory-agnostic: l_A is defined through an approximate recipe for
  the sound horizon, and a theory that integrates exactly lands six sigma away.  Planck's own
  theta_* is used instead; details in cmb-acoustic-scale/SOURCES.md.
- **The CMB as a train eval.**  theta_* is known to 0.03%; the standard theory here computes
  it to about 0.1% (no recombination code, massless neutrinos).  As a test with propagated
  parameter uncertainty (0.4%) that is adequate; as a train constraint it would not be.
- **eBOSS ELG BAO point** (z = 0.85): strongly non-Gaussian likelihood; see bao-sdss/SOURCES.md.
- **BAO + redshift-space-distortion results** (f sigma_8): need a theory of structure growth;
  no capability for that yet.
- **DESI DR1 BAO**: superseded by DR2 (same survey, subset of the data); using both would
  count the data twice.
- **Pantheon (2018), JLA, original DES-SN5YR**: superseded by Pantheon+ and DES-Dovekie.
- **Cosmic chronometers beyond the 15 Moresco points**: the other published points have no
  covariance recipe in ~/Uploads.
- **Single-supernova scoring**: see sn-pantheon-plus/SOURCES.md, "Compression".
