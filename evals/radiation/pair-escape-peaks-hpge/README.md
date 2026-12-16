# radiation/pair-escape-peaks-hpge

**Asked.** A gamma ray above 1022 keV can be absorbed by creating an electron and a positron. The
positron stops and annihilates into two photons. If one or both leave the detector, the event lands
in a satellite peak below the full-energy line. Where are the two satellite peaks? And what is the
energy of an annihilation photon? Each case asks for one number.

**Data.** Raw counts per channel of four germanium spectra from the sample files of the `becquerel`
package (LBNL / UC Berkeley), vendored unmodified under `data/becquerel-samples/`; line energies
for the energy scale from the IAEA/ENSDF decay tables under `data/iaea-gamma-decay/`. Nothing is
typed from a paper. The targets are measured here by [../_shared.py](../_shared.py) and
[build.py](build.py).

**Reduction, fixed before any theory was run.**

1. *Energy scale.* Gaussian fits to up to ten lines of the natural chains and potassium-40 in the same
   spectrum; a quadratic from channel to the ENSDF energies. Residual rms 0.02 to 0.10 keV.
2. *Peak search.* Local maxima of the spectrum smoothed over 1.5 keV that stand at least 4 standard
   deviations above the local median; each fitted with a Gaussian on a straight line (neighbours
   within 6 keV together), Poisson weights.
3. *Which peak is the escape peak.* Window of ±20 keV around the line energy minus one or two times the
   position of the strongest peak between 450 and 570 keV of the same spectrum. Peaks within 1.0 keV of
   a listed gamma line are dropped. The most significant remaining peak, if above 5 standard
   deviations, is the target. In every window exactly one unassigned peak remained.
4. *Annihilation line.* The strongest peak between 450 and 570 keV, refitted alone as one Gaussian in
   ±6 keV.
5. *Hidden lines.* For listed lines within 3.5 keV that the search did not resolve, the expected share
   of the peak (from a resolved line of the same nuclide and the tabulated intensities) times the
   distance is added to the error; above a 25 % share the peak is not scored.
6. *Error of one spectrum.* Statistical error of the centroid and the scale's residual rms, in
   quadrature.
7. *One case per question.* The same question measured in several spectra is scored once, on the
   weighted mean. If the spectra scatter by more than their errors allow, the error of the mean is
   multiplied by √(χ²/(N−1)) (the Particle Data Group's scale factor). The hidden-line bound pulls
   every spectrum the same way and is added to the mean's error undiminished, with the uncertainty
   of the line energy.

**Measured.**

<!-- table -->
Scored (one case per question):

| case | spectra | target, keV | σ, keV | of which uncorrelated | hidden-line bound | χ² between spectra | scale factor |
|---|---|---|---|---|---|---|---|
| 40k-1461:single-escape | 1 | 949.792 | 0.090 | 0.090 | 0.009 | 0.00 | 1.00 |
| 40k-1461:double-escape | 1 | 438.805 | 0.065 | 0.057 | 0.030 | 0.00 | 1.00 |
| 208tl-2614:single-escape | 3 | 2103.523 | 0.178 | 0.177 | 0.000 | 6.43 | 1.79 |
| 208tl-2614:double-escape | 3 | 1592.707 | 0.269 | 0.076 | 0.258 | 1.84 | 1.00 |
| annihilation-line | 2 | 510.977 | 0.028 | 0.023 | 0.017 | 0.24 | 1.00 |

Each spectrum:

| case | spectrum | centroid, keV | statistical | scale rms | hidden-line bound | fitted width, keV | significance |
|---|---|---|---|---|---|---|---|
| 40k-1461:single-escape | mendocino-kelp | 949.792 | 0.087 | 0.022 | 0.009 | 1.22 | 15.5 |
| 40k-1461:double-escape | mendocino-kelp | 438.805 | 0.053 | 0.022 | 0.030 | 0.49 | 10.0 |
| 208tl-2614:single-escape | mendocino-kelp | 2103.541 | 0.163 | 0.022 | 0.000 | 1.40 | 9.5 |
| 208tl-2614:single-escape | cave-background | 2103.788 | 0.157 | 0.050 | 0.000 | 1.42 | 10.3 |
| 208tl-2614:single-escape | half-moon-bay | 2103.156 | 0.163 | 0.092 | 0.000 | 1.49 | 10.4 |
| 208tl-2614:double-escape | mendocino-kelp | 1592.821 | 0.149 | 0.022 | 0.283 | 0.86 | 6.0 |
| 208tl-2614:double-escape | cave-background | 1592.765 | 0.120 | 0.050 | 0.336 | 0.63 | 5.6 |
| 208tl-2614:double-escape | half-moon-bay | 1592.582 | 0.079 | 0.092 | 0.174 | 0.88 | 10.3 |
| annihilation-line | mendocino-kelp | 510.971 | 0.013 | 0.022 | 0.016 | 1.12 | 81.5 |
| annihilation-line | cave-background | 510.999 | 0.014 | 0.050 | 0.020 | 1.05 | 68.8 |
<!-- /table -->

Lines: potassium-40 at 1460.82 keV and thallium-208 at 2614.511 keV (ENSDF). The table is written from
the output of `build.py`; the numbers are not typed.

**Not scored, and why.** The annihilation peaks of the two outdoor spectra (Half Moon Bay, Alcatraz):
the 510.77 keV gamma line of thallium-208 is expected to make up more than half of each (rule 5).
Potassium-40 escape peaks outside the kelp spectrum, and all escape peaks on Alcatraz: below 5
standard deviations.

**What was changed after a first look.** The first pass had no rule 5. It showed the double-escape
peak of thallium-208 at 1592.8 keV in two spectra, 0.3 keV above where the other peaks would put it.
The IAEA table lists a bismuth-214 line at 1594.75 keV that the search cannot resolve. Rule 5 was
written then. It does not move any centroid; it adds 0.17 to 0.34 keV to the error of that peak in each
spectrum, and it is applied to every peak by the same code. A reader may count
this against the eval: the rule came after a comparison with the expected value.

**What it can tell apart.** Little between live theories: every theory with the rest energy mc² and
pair creation gives the same answer, and the measurement checks it to about 1 part in 10⁴ of mc²
(0.03 keV on the annihilation line in the best spectrum). A theory without rest energy, or in which
light cannot make matter, has no answer and is shown as out of scope.

**Who answers (first run, 2026-12-16, no probes).** `status-quo` (E − mc², E − 2mc², mc²): PASS,
χ²/dof 0.26 on five cases; the largest residual is 0.8 σ. `newtonian-light-quanta` and
`classical-wave-light`: out of scope, each with its reason (no rest energy; no creation of matter).
The builder expected the pass.

**Weaknesses.** The energy scale rests on the evaluated energies of gamma lines, including the two
parent lines. The builder knew the textbook answer. The nonlinearity term is treated as independent
from peak to peak. The spectra are treated as independent of each other.
