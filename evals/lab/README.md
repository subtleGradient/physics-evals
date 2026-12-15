# lab: laboratory continuum physics

Questions where a constitutive law of ordinary matter is the thing under test. All five evals
use measurements from the Roskilde University "Glass and Time" data repository; each directory
has its own SOURCES.md and an extract.py that rebuilds data/ from the archives in ~/Uploads.

| eval | split | points | question | reference |
|---|---|---|---|---|
| shear-spectrum-dc704 | train | 586 | G'(omega), G''(omega) of a supercooled liquid from its viscosity and loss-peak frequency | standard (empirical two-parameter response) |
| shear-spectrum-5ppe | test | 453 | the same for another liquid, parameters frozen | none: the fitted shape does not transfer |
| dielectric-viscosity-coupling | test | 22 | where the dielectric loss peak goes when the viscosity changes by 4-8 decades | standard (Debye-Stokes-Einstein) |
| aging-glycerol-180k | train | 30 | crossing times of one temperature-jump aging curve from another | none: single-parameter aging is right to 10-35 % only |
| aging-glycerol-176k-184k | test | 30 | the same at other temperatures and larger jumps | none |

Three of the five are declared open (reference: null). That is the state of the field, not a
defect of the evals: there is no accepted theory of the relaxation spectrum of a viscous
liquid or of its aging that works at the precision of these measurements, and the classical
answers (a single Maxwell element; linear superposition) fail by factors of 20-40 in units of
the measurement uncertainty. The distance and skill columns are the useful ones here.

None of the archives states measurement uncertainties. Each eval derives them from the data
themselves (repeat campaigns, repeat jumps, disagreement between methods, smoothness), by a
procedure written down in its extract.py and SOURCES.md and fixed before theories were scored.

## binyamin-at

Makes no prediction in this domain. The manuscripts "Cavitation Mechanics" and the Cheat Sheet
quote laboratory continuum formulas (Maxwell's viscoelastic element, Rayleigh's collapse time
0.915 R0 sqrt(rho/P), Keller-Miksis damping) and apply them to the vacuum; they state nothing
about a laboratory liquid, bubble or glass. The single Maxwell element is scored as the
classical baseline (theories/newton/cap_lab.py).

## Considered and not built, and what would make them possible

* Speed of sound and density of water, including negative pressure. The only water tables in
  ~/Uploads are NIST WebBook output, which is the IAPWS-95 formulation evaluated on a grid: an
  eval would test that formulation against itself, and no uncertainty source is on disk. The
  measured Brillouin sound speeds of Pallares et al. (arXiv:1311.1623) at negative pressure are
  in their supplementary tables S1-S3, which are not in ~/Uploads. Needed: those tables, or any
  primary sound-speed or density measurements with uncertainties.
* Cavitation (tensile) limit of water against temperature. No tabulated measurements on disk
  (the theses under cavitation-theses/ tabulate regimes of laser-induced bubbles in confinement,
  not thresholds; Brennen's book shows figures). Needed: a table of cavitation pressures, for
  example from the quartz-inclusion or acoustic experiments.
* Bubble collapse time against maximum radius (Rayleigh). The theses give single values for
  bubbles against a wall in a thin gap, not a table for free bubbles. Needed: tabulated radius
  and collapse time pairs with ambient pressure.
* Vortex-dipole orbits in a Bose-Einstein condensate (arXiv:0912.3773, 1104.0092). Periods
  appear only as "about 1.2 s" in the text and as points in figures. Needed: the trajectory
  data behind the figures.
* Hawking temperature of a sonic horizon (arXiv:1510.00621, 1809.00913). The second paper
  quotes a predicted 0.35 nK from the measured density profile and compares spectra in a
  figure; neither the gradient at the horizon nor a measured temperature with uncertainty is
  tabulated. Needed: the profiles n(x), c(x) and the correlation spectrum as numbers.
* More liquids for the shear-spectrum test (squalane, glycerol, cumene, polyisobutylene and
  others are in the archives). They lack an independently tabulated viscosity; with a
  capability that takes the loss-peak height instead of the viscosity they could be added.
* Aging of other liquids (archive J_Chem_Phys_142_241103): usable with the same capability
  once the aging constant is declared per material.
