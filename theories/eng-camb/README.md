# eng-camb: CAMB behind an adapter

**What it is.** [CAMB](https://camb.info) 2.0.5 (Lewis, Challinor and Lasenby; LGPL-3 with a citation
clause) is one of the two Boltzmann codes of modern cosmology (the other is CLASS, which has no wheel and
was not installed). It computes the recombination history, the sound horizon, the CMB and matter power
spectra of a given cosmological model. The Planck collaboration's parameter tables were made with it, and
most CMB and large-scale-structure analyses call it or CLASS.

**What this row is.** Not a theory. CAMB has no parameter set of its own, so the adapter gives it the two
numbers the status quo fitted (Omega_m = 0.295, H0 = 68.85 km/s/Mpc, copied into `theory.yaml`, not
refitted) and the baryon density that the early-universe evals supply (0.02237). Everything else is the
library's default: recombination, helium from nucleosynthesis, N_eff = 3.044 and one massive neutrino of
0.06 eV. So this is **the status quo's model with the status quo's fitted numbers, computed by the field's
own code**, with one exception: the status quo's neutrinos are massless, and CAMB's default neutrino of
0.06 eV was left on. A difference from the `status-quo` row is a statement about the status quo's
implementation only after that neutrino is taken out; for the acoustic angle it is most of the difference
(finding 2). The two fitted numbers are copied, so the cells on the six evals they were fitted to are in
sample and are flagged so (`fitted_on` in the manifest lists them, as for `lambda-cdm`).

**Results** (run of 2026-12-16 UTC, no probes). `derivations/compare.py` prints the differences.

| eval | eng-camb | status-quo | largest relative difference of the answers |
|---|---|---|---|
| supernova moduli (7 evals) | same verdicts, chi2/dof equal to 3 figures | | 5e-5 mag |
| cosmology/cosmic-chronometers | PASS 0.42 | PASS 0.42 | 5e-5 |
| BAO shape (3 evals) | PASS, chi2/dof equal to 3 figures | | (ruler profiled) |
| cosmology/shoes-distance-ladder | TENSION 5.94 | TENSION 5.94 | 1e-7 mag |
| cosmology/desi-dr2-bao-absolute | PASS 0.82 | PASS 0.80 | 1.3e-3 |
| cosmology/planck2018-acoustic-scale | **TENSION 14.3 (3.8 sigma)** | PASS 0.05 | 1.06e-3 |
| cosmology/cmb-temperature | PASS 0.56 | PASS 0.56 | 0 |
| cosmology/planck2018-primordial | out of scope (inputs of CAMB) | PASS (restated) | |

**Findings.**

1. **Late-time integrals of the status quo are right.** Distances and expansion rates agree with CAMB to
   5 parts in 100 000 or better; what is left is the neutrino mass.
2. **The acoustic angle of the status quo is 0.11 % below CAMB's at the same parameters; 0.02 % like for like, the rest is CAMB's default neutrino.** CAMB gives
   100 theta* = 1.04227 with its default neutrino (1.04139 with massless neutrinos); Planck measured
   1.04110 +- 0.00031 (the eval's target and error). The status quo's H0 was fitted to that angle *through its own approximate
   early-universe calculation* (massless neutrinos, the redshift of last scattering taken from the
   request), so its cell reads PASS by construction and is flagged `restated`; it also states a 0.1 %
   uncertainty of its own. Put through CAMB, the same two numbers miss Planck's angle by 3.8 sigma.
   **The split of the 3.8 sigma** (pointed out by the reviewer audit-rows-b; it belongs in every one-line
   version of this finding): 2.8 sigma is the 0.06 eV neutrino that CAMB adds by default and the status
   quo's model lacks (1.04227 against 1.04139); like for like (massless neutrinos, the status quo's model)
   CAMB and the status quo differ by 0.02 % = 0.7 sigma (1.04139 against the status quo's 1.04117), which
   is inside the 0.1 % the status quo states; the last 0.2 sigma is the status quo's own residual against
   Planck. The manifest's "same model as the status quo" is therefore not exact for this cell. With
   CAMB the H0 that reproduces the angle at Omega_m = 0.295 is 68.69 (neutrino of 0.06 eV) or 68.81
   (massless) instead of 68.85, a shift inside the +-0.44 of the status quo's fit. Nothing is wrong in
   the status quo's module that its own docstring does not already say; this row measures the size.
3. **The sound horizon at the drag epoch differs by 0.13 %** (CAMB computes its own drag redshift, 1059.70,
   and ignores the 1059.94 in the request); both rows pass DESI DR2 in absolute units.

**What it cannot do here.** The primordial tilt and tensor ratio are inputs of CAMB. CAMB could answer
questions the board does not yet ask (the CMB power spectra, the matter power spectrum, lensing); an eval
on the heights of the acoustic peaks would be the place where this row does work no closed formula can.

**Reproduce.** `uv pip install --python .venv-eng/bin/python --only-binary :all: camb`, then
`./pe run -t eng-camb -e 'cosmology/*' --no-probes --no-board` and
`python3 theories/eng-camb/derivations/compare.py eng-camb status-quo 'cosmology/*'`.
