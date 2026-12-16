# radiation/compton-edge-hpge

**Asked.** A gamma ray of energy E scatters once off an electron at rest and escapes. What is the
largest energy the electron can be given? In a detector's pulse-height spectrum this is the Compton
edge: the step at which the continuum below a gamma line drops.

**Data.** Raw counts per channel of germanium detectors, from the sample files of the `becquerel`
package (LBNL / UC Berkeley), vendored unmodified under `data/becquerel-samples/`. Nothing is
typed from a paper. The target is measured here, by [../_shared.py](../_shared.py) and
[build.py](build.py):

1. **Energy scale.** Gaussian fits to up to ten lines of the natural chains and potassium-40 in the
   same spectrum; a quadratic from channel to the ENSDF energies (read from
   `data/iaea-gamma-decay/`). Residual rms in the kelp spectrum: 0.02 keV.
2. **Which line.** Only a line whose peak has at least ten times the counts of every other peak in its
   spectrum. Of the four spectra one qualifies: the kelp sample, whose potassium-40 line at 1460.82 keV
   has 184 000 counts (next peak: 14 000).
3. **Where the step is.** Not assumed. The step fit is started every 10 keV from E/2 to E − 60 keV
   (730 to 1401 keV) and the most significant downward step is taken. The scan finds one step above
   5 standard deviations (14.7); the next largest anywhere else in the scan is 3.0.
4. **The fit.** A Gaussian-smeared step between two straight lines, raw counts, Poisson errors, in
   ±45 keV; channels within 3.5 widths of any peak found by the blind peak search are left out.

**Result (one case).** Edge at **1243.0 keV**; statistical error 0.7 keV; fitted width of the step
6.1 ± 0.9 keV; scored with σ = 6.1 keV (the width, see below).

**Error model, fixed before any theory was run.** A free electron at rest would give a sharp edge.
In germanium the electrons move, which smears the step, and photons that scatter twice fill in the
region above it. Neither is modelled here. The whole fitted width of the step is taken as the 1σ
uncertainty of calling its midpoint the kinematic limit. The verdict is therefore a χ²/dof band
(PASS up to 2), and the eval separates theories that differ by tens of keV, not by one.

**What it can tell apart.** Relativistic kinematics with a photon of momentum E/c puts the edge at
E·(2E/mc²)/(1 + 2E/mc²). The same photon with a Newtonian electron gives a limit that saturates at
2mc² for E > 2mc². Scattering without recoil (Thomson's classical wave) gives the electron nothing.
The three are more than 200 keV apart at this energy.

**Who answers (first run, 2026-12-16, no probes; all three outcomes were expected by the builder).**
`status-quo` (relativistic kinematics, 1243.3 keV): PASS, 0.1 σ. `newtonian-light-quanta` (a
baseline built here: the same quantum, a Newtonian electron; 1022 keV): FAIL, 36 σ, closeness 21 %.
`classical-wave-light` (Thomson scattering, no change of frequency; our reading: no energy to the
electron, 0 keV): FAIL, 203 σ.

**What was looked at and is not scored.**

- *The lead-cave background, annihilation peak.* An earlier form of rule 2 (strongest peak, no factor
  of ten) admitted it and found a step at 346.4 ± 1.4 keV, 5.5 keV below the lead-214 peak at
  351.9 keV, which is a quarter as strong as the line. The factor of ten was added for that reason,
  after seeing the number and before any theory was run. The number is 5.7 keV above where relativistic
  kinematics puts the edge of a 511.0 keV photon. We think it is the foot of the neighbouring peak, and
  we cannot show that from these data.
- *Thallium-208 at 2614.5 keV.* Its edge is visible in three spectra at 3.5, 2.9 and 2.7 standard
  deviations each; no spectrum reaches 5, and their sum on a common 1 keV grid reaches 4.4. The summed
  fit puts the step at 2385.8 ± 1.0 keV (statistical) with a width at the lower bound of 1 keV.
  Relativistic kinematics says 2381.8 keV. Not scored: below the threshold, and thallium does not
  dominate any spectrum.
- *The backscatter peak.* Not resolved in any of these spectra (a sample wrapped around the detector
  in a lead cave scatters at all angles). No number is given.
- *The CsI and NaI sample spectra.* The caesium-137 edge in the CsI spectrum lies under the
  barium-133 lines at that resolution; we did not fit it.

**Weaknesses.** One number. The builder knew the textbook answer. The error model is a choice. The
energy scale uses the line itself. A second, stronger test would be a coincidence measurement of the
scattered photon's energy against angle, which these files do not contain.
