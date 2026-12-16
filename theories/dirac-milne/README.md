# dirac-milne

The Dirac-Milne universe of A. Benoit-Levy and G. Chardin, *Introducing the Dirac-Milne universe*, Astron. Astrophys.
537, A78 (2012), arXiv:1110.3054 (`~/Uploads/01a_arxiv-outsider-toes/dirac-milne/`). Page numbers are of that PDF.

## What is claimed

- The universe contains equal amounts of matter and antimatter in separate domains, and antimatter has a **negative
  active gravitational mass** (pp. 1-2). On scales larger than the domains the stress-energy tensor averages to zero.
- Then general relativity gives a(t) proportional to t with open space (Eq. 3): Milne's universe. The age is exactly
  1/H0 (Eq. 6), there is no horizon problem and no need for inflation (p. 2), no dark energy, and no non-baryonic
  dark matter (the baryon density is about 15 times the standard one, p. 5).
- Luminosity distance d_L = (c/H0)(1 + z) sinh[ln(1 + z)] (Eq. 23, p. 8), with no cosmological parameter.
- Sound in the primordial plasma runs from the quark-gluon transition (T ~ 170 MeV) to the separation of matter and
  antimatter (z_end ~ 3e4); the comoving sound horizon is 42 Gpc (Eq. 29), last scattering is at z* ~ 1040, and the
  acoustic scale is at multipole l_a ~ 160, against about 300 measured. The paper presents this as a "remarkable
  coincidence", because the open geometry alone would put it a factor 169 away (p. 11).
- If baryon acoustic oscillations exist in this universe they are at the scale of that sound horizon; the detection
  at 150 Mpc, "if confirmed by ongoing experiments, would therefore provide a strong constraint" (p. 11).
- Nucleosynthesis (Sect. 4): helium-4 at the observed level for 8.8e-9 <= eta <= 9.6e-9, lithium-7 a factor three
  above the observations, deuterium from annihilation at the domain boundaries.

## What is computed here, and whose it is

| observable | answer | whose |
|---|---|---|
| supernova distances, BAO shape, H(z), absolute distances, T(z) | Milne's, with the H0 fitted in `theories/milne` | **borrowed** from `theories/milne` (same expansion history by Eq. 3) |
| CMB acoustic scale | theta* = chi_s / D_M(z*), with chi_s from the paper's sound integral | own (`modules/cosmology.py`) |
| BAO in units of the theory's own ruler | the same chi_s as the ruler | own |
| primordial spectrum | declined | no inflation, no computed perturbations |

The sound integral is elementary when a is proportional to t (the module's docstring has it). With the paper's
inputs it gives chi_s = 9.73 c/H0, which is 41.7 Gpc for H0 = 70 km/s/Mpc (paper: "~ 42 Gpc"), and l_a = 168
(paper: "~ 160"). H0 cancels in both answers computed here.

## Results (run of 2026-12-15, no probes)

| eval | verdict | note |
|---|---|---|
| cosmology/planck2018-acoustic-scale | FAIL: 100 theta* = 1.87 against 1.041 measured | a factor 1.8; within its own +- (a factor of two on each limit of the sound integral): FAIL, 10.8 of its own sigma |
| cosmology/desi-dr2-bao-absolute | FAIL, chi2/dof 1e4 | the ruler is 277 times the one the survey sees (with Milne's fitted H0) |
| cosmology/desi-dr2-bao, desi-dr1-bao, sdss-eboss-bao (shape) | FAIL, 22, 12 and 9 sigma | borrowed: Milne's geometry |
| cosmology/pantheonplus-nodes | FAIL, 5.7 sigma | borrowed |
| cosmology/des-sn5yr-nodes, des-dovekie-nodes | TENSION, 3.7 and 3.8 sigma | borrowed |
| cosmology/union3-nodes | PASS (2.6 sigma) | borrowed |
| cosmology/pantheonplus, des-sn5yr, des-dovekie (every supernova) | PASS | borrowed; these evals are dominated by intrinsic scatter |
| cosmology/cosmic-chronometers, shoes-distance-ladder | PASS | borrowed, H0 fitted to them |
| cosmology/cmb-temperature | PASS | borrowed, T proportional to 1 + z |

## What is honest to claim, and what is not

- Every pass of this row is Milne's pass and is drawn as borrowed. The row has no firm pass of its own.
- The paper's own supernova analysis (SNLS first year, 115 supernovae, Tables 3-4, p. 9) found flat Lambda-CDM
  preferred "at a confidence level of more than 3 sigma" (p. 10) and argued that a 0.06 mag offset of the nearby
  sample would remove the preference. The later compilations on this board are 3.7 to 5.7 sigma away in the binned
  form, after profiling one offset.
- **The acoustic coincidence does not survive a precise measurement.** "Degree scale" is right; the number is
  off by a factor 1.8 where the measurement is good to 0.03%. The authors speak of "numerous approximations"; the
  row's stated uncertainty covers the two limits of the sound integral, which the paper gives as round numbers, and
  that is not enough.
- **The BAO test the paper named has been made**, and by the paper's own reading it goes against the model: the
  surveys see the feature at the standard scale at high significance.
- The row does not score nucleosynthesis (no eval on this board), and that is where the paper has its most
  detailed calculation. It does not score the gravity of ordinary matter either: the model assumes general
  relativity there and changes nothing, so those cells would be general relativity's.
- A stated free parameter of the model, the size of the matter-antimatter domains, is not used by anything here.

## The measurement that would decide it

The free fall of antihydrogen: the model needs antimatter to respond to gravity with the opposite sign, and the
paper names the experiments (p. 1, AEGIS and GBAR proposals). No result of such an experiment is on this machine
(it is on the data wish list). Second: the primordial abundances of helium-4, deuterium, helium-3 and lithium-7
with their errors, for an eval of the paper's Section 4.
