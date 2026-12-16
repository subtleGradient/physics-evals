# Session 3 notes: th-qg (quantum-gravity programmes, continuum, analogue and torsion theories)

Written 2026-12-15 (PST).  Numbers are from runs made here that evening with
`./pe run -t <row> --no-probes --no-board`; the lead's full run is the record.

## What was committed

Ten rows, two evals (both shown, not counted), two additive abstaining/answering fragments for
`status-quo`, and the table `docs/THEORIES_FROM_UPLOADS_th-qg.md`.

| row | kind | own cells | verdicts of own cells | borrowed cells |
|---|---|---|---|---|
| einstein-cartan | alternative | none | | 19 PASS (general relativity: gravity, dynamics, lorentz) |
| hayashi-shirafuji-teleparallel | historical | gyro.precession | FAIL (zero precession; 31160 sigma) | 5 PASS (static tests) |
| causal-sets | alternative | cosmo.dark_energy_density | strict FAIL 41.7 sigma; PASS 1.1 sigma within its stated spread, vagueness 44% | 19 PASS |
| vacuum-zero-point-planck-cutoff | historical | cosmo.dark_energy_density | FAIL by 120 decades | none |
| strained-spacetime | continuum | the cosmology pack (fitted), cosmo.relativistic_species | 15 PASS, all in-sample or sharing the fitted numbers; FAIL 7.3 sigma on the radiation-density eval (out of sample) | 9 PASS (four static tests, five lorentz) |
| logarithmic-nonlinear-vacuum | continuum | lorentz.photon_time_of_flight | TENSION 3.0 sigma (implied) | 8 PASS (three lorentz, five quantum) |
| superfluid-vacuum | continuum | cosmo.dark_energy_density, lorentz.photon_time_of_flight | strict FAIL 11.8 sigma; PASS 0.3 sigma within a spread of 0.5 dex that is our reading of "of order", vagueness 46% (implied); PASS as a null (implied) | 8 PASS (three lorentz, five quantum) |
| cosmic-fabric | continuum | none | | 5 PASS |
| causal-dynamical-triangulations | alternative | none | | 12 PASS (gravity, dynamics without the preferred-frame test); lorentz pack out of scope on the programme's own statement |
| swampland-quintessence | alternative | the cosmology pack (slope postulated, Omega_m and H0 fitted) | 14 PASS (counted ones in-sample), TENSION on the distance ladder (as Lambda-CDM), FAIL 6.1 sigma out of sample on desi-dr2-bao-absolute | 19 PASS (general relativity, on the assumption that the field does not couple to matter) |

Evals:

- `cosmology/dark-energy-density`: the vacuum energy density in Planck units, asked as a prediction.
  Target from Planck 2018 Table 2 (p.16).  Not counted, by the reviewer's call: once H0 is handed
  out the scored content is Omega_Lambda to 1-3%, and simple fractions land within three sigma.
  Its use is to place the zero-point estimate (120 decades off) and the order-of-magnitude claims.
- `cosmology/planck2018-radiation-density`: N_eff = 2.99 +- 0.17 (Planck 2018 p.1, p.62).  Not
  counted.  Written to check the row built here that gained from early radiation-like energy.

Borrowed cells carry the status `postulated` in the rows that only assert a reduction to general
relativity or to quantum theory (causal-sets, strained-spacetime, cosmic-fabric,
hayashi-shirafuji-teleparallel, logarithmic-nonlinear-vacuum, superfluid-vacuum), with one sentence
saying on what the borrowing rests; in einstein-cartan they keep general relativity's `derived`,
because there the field equations outside matter are Einstein's.

## What is honest to claim

- With one exception, no row from these folders passes anything that general relativity with a
  cosmological constant, or quantum theory, does not also pass.  Every pass of einstein-cartan,
  causal-sets, cosmic-fabric and causal-dynamical-triangulations is borrowed code.  The exception
  is strained-spacetime on `cosmology/shoes-distance-ladder`: an in-sample PASS where the status quo
  is in tension, bought with the early radiation-like energy that then fails
  `cosmology/planck2018-radiation-density`.  It must not be quoted without that second cell.
- Two historical rows fail where their authors said the measurement would decide
  (Hayashi-Shirafuji on Gravity Probe B) or where the estimate is famous for failing (zero-point).
- Causal set theory's argument lands within half a decade of the vacuum energy density with no
  fitted input.  It does not predict Omega_Lambda: the sign is random, the mean is assumed zero,
  the coefficient is not fixed.  Strict FAIL, PASS only inside a spread of 0.42 dex.
- The published strained-spacetime theory (a0 = 1.97) is excluded by the CMB acoustic scale and BAO.
  Refitted, it beats the Lambda-CDM limit by Delta chi2 = 23.6 with one extra number, and then
  fails the one eval that looks at how it does so.  That sequence, an in-sample gain followed by a
  targeted out-of-sample failure, is the main result of this job.
- The swampland conjecture read as "c = 1" is not excluded by the board's background data: chi2 115.3
  against 118.0 for a cosmological constant with the same two fitted numbers.  With the slope free
  the data prefer 0.77 (Delta chi2 = -7.3 for one number, slopes 0.5 to 0.9 within 4), and exclude
  sqrt(2), where the paper's explicit string constructions sit, by +65.  The row's one out-of-sample
  check, the absolute BAO scale, fails at 6.1 sigma.  None of this is "string theory predicted
  evolving dark energy": c is not derived and the field's coupling to matter is assumed away.
- A linear vacuum dispersion at 1e19 GeV (Zloshchastiev) is in tension with Fermi-LAT at 3.0 sigma on
  this board, as lqg-linear-dispersion is at 2.1.

## What is not honest to claim

- That causal sets "pass" the dark-energy eval.  That strained-spacetime "resolves the Hubble
  tension".  That superfluid-vacuum or logarithmic-nonlinear-vacuum pass Bell tests: those cells are
  quantum theory's, borrowed on the authors' statement that low-energy physics is ordinary quantum
  theory.
- Weak points of my own work.  (1) The causal-sets coefficient (one) and the half-normal reading of
  "order of magnitude" are mine; the authors' simulation was not reproduced, and my closed-form
  estimate of its amplitude disagrees with what they report (theories/causal-sets/README.md).
  (2) superfluid-vacuum's "of order the matter density" is scored as equality with a spread of half
  a decade that is ours (set at the reviewer's request, to be even with causal-sets).  (3) The N_eff eval
  treats smooth elastic energy as if it were neutrinos; the expansion-rate effect is the larger
  part of the constraint, but not all of it.  (4) strained-spacetime's sound horizon uses z_* and
  z_drag from the Lambda-CDM analysis, as every cosmology row here does.

## What a classical continuum model of space would have to say

Collected from the papers read, for the owner's hypothesis.  Each item is a place where the models
in the uploads either state a number, or stop.

1. **Why there is no longitudinal wave.**  An elastic solid carries a pressure wave faster than its
   shear wave.  Gravitational and electromagnetic waves are transverse only.  Tenev and Horstemeyer
   resolve it by demanding Poisson's ratio = 1 (1603.07655 p.17); MacCullagh's ether (already a
   row) by a rotational elasticity.  The eval is `lorentz/gw-polarization`: any scalar or
   longitudinal mode has to be below its limits.
2. **Why gravitational waves travel at exactly c** (`dynamics/gw170817-speed`, 1e-15).  In
   cosmic-fabric the density is chosen to make it so (Eq. 3.14).  In analogue models light and
   "gravity" are different excitations with, in general, different speeds: one metric for all
   excitations "is relatively difficult to arrange" (Barcelo, Liberati, Visser p.145).
3. **Where the Einstein equations come from.**  Analogue systems give the kinematics (an effective
   metric) and not the dynamics: a condensate "does not fulfil, at any regime, the Einstein
   equations" (same review, p.125); in superfluids the Einstein action is a small term among
   non-covariant ones (Volovik p.12, p.107).  The strained-spacetime and cosmic-fabric papers add an
   elastic term to, or rebuild, the Einstein-Hilbert action; they do not derive it from a medium.
4. **Lorentz invariance of matter to 1e-18** (`lorentz/light-speed-isotropy`,
   `lorentz/electron-isotropy`).  In the medium pictures it is emergent and approximate, with a
   preferred frame.  The models that state the first correction differ: linear in E/E_Planck
   (Zloshchastiev: in tension with gamma-ray bursts) or quartic in the dispersion relation (Volovik,
   Bogoliubov: untouched by present data).  A classical medium also has to explain why every kind of
   matter sees the same limiting speed.
5. **What the medium weighs.**  cosmic-fabric's density is 1.3e96 kg/m^3 and the paper does not say
   whether it gravitates.  Volovik's answer is the only worked one in the folders: a self-bound
   liquid has zero pressure and therefore zero gravitating vacuum energy in equilibrium, and of the
   order of the matter density when disturbed (pp.10-11).  `cosmology/dark-energy-density` is
   where any such statement is now checked.
6. **Entanglement.**  None of the classical continuum papers (Tartaglia, Tenev) says anything.
   Volovik's medium is quantum from the start.  A classical medium that reproduces the Bell-test
   evals of the quantum pack would be new; nothing in these folders attempts it.
7. **Extra early energy.**  An elastic term that acts like radiation early is constrained by the CMB
   and by nucleosynthesis (`cosmology/planck2018-radiation-density`).

## Data wish list: the measurement each theory says would decide it

| theory | deciding measurement | on this machine? |
|---|---|---|
| causal-sets (everpresent Lambda) | the dark-energy density at several epochs, z = 2 to 1100, of either sign; a table of early-dark-energy limits by redshift | no |
| causal-sets ("swerves") | limits on spontaneous heating of cold gases or a diffusion constant from CMB spectral distortions | no |
| strained-spacetime | primordial helium and deuterium abundances (they feel only the expansion rate); the expansion rate at z = 5 to 20 | no; Planck's N_eff is used instead |
| hayashi-shirafuji-teleparallel | done: Gravity Probe B | yes |
| einstein-cartan | none within reach (the authors give no number) | |
| logarithmic-nonlinear-vacuum | time-of-flight of TeV photons (LHAASO GRB 221009A limits as a table); the cosmic-ray spectrum above 5e19 eV | no |
| superfluid-vacuum | dark-energy equation of state against redshift (a density that tracks matter is not w = -1); DESI's w0-wa posterior as a table would do | partly (the DESI BAO evals) |
| swampland-quintessence | the dark-energy equation of state against redshift (w = -0.84 today at slope 1), and a free-fall test once a coupling of the field to matter is stated | partly (DESI BAO, supernovae; no w(z) table) |
| cosmic-fabric | limits on a scalar gravitational-wave polarization; the nonlinear theory is missing, so the perihelion cannot yet be asked | yes for the first |
| analogue gravity (not a row) | the measured Hawking spectrum of an analogue black hole as numbers, with the horizon gradients: Munoz de Nova et al. 2019, Figs. 2 and 4b.  The arXiv PDF has the prediction (0.35 nK) in text and the measurement in figures only | figures only |
| causal-dynamical-triangulations | none exists: a spectral dimension of 1.80 +- 0.25 at short distance; and its own answer on Lorentz invariance at large distances, which the programme has still to state | |
| Tajmar's rotating-superconductor signals (not a row) | the later null results of the same group and of others, as tables | no |

## Not built, and why

See `docs/THEORIES_FROM_UPLOADS_th-qg.md`.  In brief: twistor theory (a reformulation, no
prediction), TEGR (a copy of general
relativity), Jacobson (derives general relativity), Kleinert (no formula to test), analogue gravity
(its scoreable content is the superfluid-vacuum row), Heim (no theory paper in the folder), NGT
(no number for any eval).  A zero-point row with a supersymmetric or electroweak cutoff was asked
for and not built: no paper in the three folders states one.

## What I would do next

1. Reproduce the everpresent-Lambda simulation (Ahmed et al. Eqs. 3-6) so that causal-sets answers
   with the distribution its authors actually computed, and resolve the factor between my estimate
   and their reported amplitude.
2. Ask the owners of chaplygin-gas, w0wa-cdm and lambda-cdm to answer
   `cosmology/planck2018-radiation-density` (3.046 unless they carry early energy).
3. A nucleosynthesis eval (helium and deuterium against the expansion rate at 1 MeV): it would test
   strained-spacetime without the neutrino assumption and is a true cross-sector calculation
   (nuclear, thermal, cosmology).
4. Work out the wave equation of strained-spacetime (the graviton mass term) so that the dynamics
   pack can score it.
