# quantum/bell-photons-innsbruck-1998

**What is asked.** Polarization-entangled photon pairs go to two stations 400 m apart. Each station
switches its analyser at random between two orientations, fast enough that the choice cannot reach the
other side in time, and records which of two detectors fires. A bias voltage on one modulator rotates
that station's two orientations together. For 21 bias voltages: the four correlations E(i,j), one per
combination of switch positions. The correlations at 21 other voltages of the same scan are given as
calibration.

**Data.** The experimenters' own evaluation file of the scan (coincidence counts per voltage and
channel pair), from the Zenodo deposit of the original files. The correlations are recounted from the
sixteen counts per row and agree with those printed in the file.

**What it tests.** Not the rotation per volt, the orientations or the contrast: nobody is told those, and
every theory takes them from the calibration rows. It tests the form of the dependence and whether the
four curves are jointly possible. Quantum theory says four sinusoids of one period with additive
phases and a contrast up to 1. A local model may have any four curves that obey the CHSH inequalities
at every voltage. At 17 of the 21 scored voltages the largest CHSH combination of the measured
correlations exceeds 2 by more than three standard deviations (case meta; the largest of eight
combinations is biased upward by about one standard deviation where the true value is near 2).

**Error model.** Binomial per correlation, about ±0.01 to ±0.025; stated before any theory was run.

**Weaknesses.**
- Fair sampling is assumed (about 5 % of photons are detected). A local model that exploits detection
  is not excluded by this experiment.
- One scan; alternate rows of the same scan as calibration. The split is by row parity, not random.
- The coincidence window was chosen by the experimenters after the run.
- The paper's headline number (S = 2.73 ± 0.02, a 10 s run at fixed optimal angles) is not scored; it is
  one number of the same experiment. It is vendored and its S recounted (2.728 ± 0.024).

**What a classical continuum model of space has to say.** Its answer must be four curves with S ≤ 2 at
every voltage if it is local and the switches are free; the best such answer is the one
`local-hidden-variables` gives. A model that reproduces Malus's law for each beam separately (any wave
theory does) has not thereby reproduced the joint correlations: classical waves with a shared random
polarization give a contrast of at most 1/2 in E, that is S ≤ √2 (a textbook result of semiclassical optics,
recalled from memory and not derived in this repository).
