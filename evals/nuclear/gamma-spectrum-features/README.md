# nuclear/gamma-spectrum-features

## What is asked

A gamma ray of known energy E enters a germanium crystal and the crystal records how much energy each
event left in it. The recorded spectrum has a sharp peak at E (everything absorbed) and other features.
The eval asks where four of them lie, in keV:

- the **single-escape** and **double-escape** peaks, two satellites found below every strong line of
  high energy;
- the **Compton edge**, where the continuum of partly absorbed gamma rays drops;
- the **annihilation line**, a peak near half an MeV that appears in every spectrum and belongs to no
  nuclear transition.

A theory is told which feature, the energy of the line it belongs to, and that the crystal is germanium.
It is not told the answer of any other case. The textbook answers need the photon as a particle,
relativistic kinematics and the rest energy of the electron. A wave picture of light has no edge, and a
theory without E = mc² has no escape peak.

## Data

Five pulse-height spectra from germanium detectors, the sample files shipped with the `becquerel`
package (upload folder 01): kelp in a lead cave (165 hours), the background of that cave (122 hours), an
activated pottery fragment (4.6 hours), and two quarter-hour field measurements (a beach, an island).
The raw channel counts are read by `build.py`; nothing is typed. The energies of the calibration lines
are read from the IAEA decay-radiation tables (upload folder 06).

The three scintillator spectra of the same folder (NaI, CsI) are not used. Their resolution smears a
Compton edge over 40 keV and more, none of them has a single dominant line, and the light output of a
scintillator is not proportional to energy, so a calibration on three broad peaks would carry an error
that cannot be estimated from the spectrum itself.

## Procedure (fixed before any theory was run)

1. **Energy scale, on full-energy peaks only.** Ten or eleven lines of ⁴⁰K and of the thorium and radium
   chains (¹⁵²Eu and ⁶⁰Co for the pottery) are located with a Gaussian on a straight background. Channel to
   energy is a weighted quadratic. The calibration stored in each file by the vendor's program is used
   only to tell which peak is which line (it is off by up to 6 keV). No escape peak, no annihilation line
   and no edge enters a calibration: this is how the eval avoids measuring its own assumption.
2. **Peaks.** Within 15 keV of the place where a rest energy of 511 keV would put the peak (E − 511,
   E − 1022, 511) the most significant bump that is not a listed gamma line is fitted with a free Gaussian
   on a straight background, over ±8 keV. Listed lines inside the window (intensity at least 0.1 per 100
   decays) are fitted along with it at their calibrated positions and with the width of the resolution
   curve. A peak is kept if its area is at least five standard errors.
3. **Edges.** Only for a line that owns the continuum: its peak at least ten times the area of any other
   calibration line above 500 keV (the kelp's ⁴⁰K line is the only one). The spectrum is cleaned of
   peaks and smoothed, the steepest descent between 300 and 150 keV below the line is the first guess,
   and two straight lines joined by a Gaussian-smeared step are fitted to the raw counts within 50 keV
   of it, peaks masked. The midpoint of the step is the edge. It is kept if the step is at least five
   standard errors high. The same fit with the sign reversed looks for the onset of the backscatter
   bump between 150 and 300 keV.
4. **One case per question.** A feature seen in several spectra is one case: the weighted mean, its
   error scaled by √(χ²/dof) if the spectra disagree.

## Error model (fixed before any theory was run)

- **Statistical:** the standard error of the fitted centroid or midpoint, scaled by √(χ²/dof) of the fit
  when that exceeds 1.
- **Calibration:** the covariance of the quadratic, plus a scatter term: the one number that, added in
  quadrature to every calibration line, brings χ²/dof of the calibration to 1 (0 for the kelp, 0.02 to
  0.04 keV for three spectra, 0.20 keV for the Alcatraz instrument). A feature is assumed to share the
  non-linearity of the full-energy peaks.
- **Closure test:** each calibration line is predicted from the others and compared with its listed
  energy. If the root-mean-square pull in a spectrum exceeds 1, all errors of that spectrum are multiplied
  by it (1.0, 1.3, 1.0, 1.3, 1.6 for the five spectra; 53 pulls, overall rms 1.24).
- **Annihilation line, hidden line:** the 510.77 keV line of ²⁰⁸Tl sits inside the peak. Its share is
  estimated from the ²⁰⁸Tl line at 583 keV and the listed intensities (efficiency difference neglected);
  share/(1 − share) times its distance from the centroid is added as an error, and a spectrum in which the
  share exceeds 10 % is dropped for this feature. Three of five are dropped (22 %, 60 %, 65 %).
- **Edge, procedure:** half the fitted smearing width (the midpoint of a smeared step is the step only if
  the smearing is symmetric), in quadrature with the larger of (a) the change of the midpoint when the fit
  window is 35 or 65 keV instead of 50 and (b) its distance from the model-free steepest descent. This
  allowance is ours. It is 4 keV, against 0.9 keV statistical.

## What the search assumes

The peak search looks where the textbook says, within 15 keV, and the edge search within a band 150 keV
wide. A feature elsewhere would not have been found. So the eval measures the position of the features
that are there (to 0.03 to 0.2 keV for peaks, 4 keV for the edge). It does not establish that there are
no others. A theory that puts an escape peak 100 keV away is scored against the peak that was found.

Because the windows are centred on the status quo's answers, which were known when the eval was built,
the eval names `status-quo` and `compton-1923` under `selected_for`: their cells are flagged
`selected` and are not counted among passes that could have failed. What the windows do to the test
is this. They cannot produce agreement at the level scored (a window 30 keV wide does not put a peak
within 0.05 keV of anything), so the pass is a real check of the numbers m c² and 2m c². They do
decide which bump is called the feature, so the eval cannot catch a theory that is right about a
feature the search never looked for, and it cannot show that the textbook's list of features is
complete.

## What was found, and what was dropped

| case | keV | from |
|---|---|---|
| annihilation | 510.991 ± 0.026 | kelp, cave background |
| single escape of ⁴⁰K 1460.82 | 949.76 ± 0.20 | kelp |
| double escape of ⁴⁰K 1460.82 | 438.80 ± 0.05 | kelp |
| Compton edge of ⁴⁰K 1460.82 | 1241.8 ± 4.2 | kelp |
| single escape of ²⁰⁸Tl 2614.51 | 2103.42 ± 0.14 | kelp, cave background, beach (χ² between them 4.5 for 2) |
| double escape of ²⁰⁸Tl 2614.51 | 1592.49 ± 0.10 | beach |

Dropped by the rules above (`python3 build.py` prints every one): the double-escape peak of ²⁰⁸Tl in the
kelp and cave spectra (4.8 and 4.9 standard errors), its single-escape peak at Alcatraz (20 ± 5 counts),
three annihilation peaks (hidden line), and the backscatter onset in the kelp (1.4 standard errors: a
gentle rise near 217 keV is visible by eye, and the fit cannot separate it from the slopes).

**The activated sample.** The pottery has lines of activation products for which the folder has no table.
On the first pass the search took a strong peak at 889.30 keV for the single-escape peak of the 1408 keV
line of ¹⁵²Eu, 7.7 keV from where that would be and far too strong; it is an ordinary gamma line of
another nuclide. Because "not a listed line" cannot be checked for this sample, it is used for the
annihilation line only (and dropped there by the hidden-line rule). This was decided after seeing that
one result and before any theory was run.

## Standings (2026-12-15)

| row | verdict | what happens |
|---|---|---|
| status-quo | PASS, χ²/dof 0.16, closeness 100 % | m c² for the annihilation line, E − m c² and E − 2m c² for the escape peaks, E − E/(1 + 2E/mc²) for the edge, with the electron mass from CODATA. Residuals: −8 eV (annihilation), −19 and −19 eV (double escape), −60 and −95 eV (single escape), −1.5 keV (edge). |
| compton-1923 | answers one case of six, the edge, and passes it | the kinematics of 1923 is the status quo's; it has no positron, so it declines the other five |
| thomson-scattering | out of scope | a classical wave has no quanta; it declines with that reason |
| every other row | out of scope | no row built on gravity, cosmology, nuclear structure or a medium says where these features lie |

A χ²/dof of 0.16 for six cases would happen by chance about once in eighty tries if the errors were exact,
so it was checked for a leak. There is none to find in the procedure: no theory sees the spectra, and a
search window 15 keV wide cannot place a peak to 0.05 keV. Taken spectrum by spectrum, before averaging,
the nine measurements give χ² = 6.4 for nine, which is ordinary; the three single-escape measurements
of the 2614 keV line scatter by more than their errors (−0.09, +0.21, −0.30 keV), and the scaling of
their mean for that, with the allowance on the edge, is what makes the six combined cases look too
good. All six residuals are negative. Two known effects push that way (the binding of the annihilating
electrons, the collection of the charge of a pair); the eval is not precise enough to claim either.

## Who is favoured

The status quo, in two ways. The search windows are centred on its answers. And the energies of nuclear
gamma lines, on which every spectrum is calibrated, were themselves evaluated by people who took the
textbook for granted; some older energy standards were tied to the annihilation line. A theory with a
different electron rest energy would contest the calibration as well as the answer. What the eval can
claim is this: on a scale fixed by nuclear lines alone, these six features lie where they lie, to the
stated errors.

## Known weaknesses

- Six cases, and the two lines (1460.82 and 2614.51 keV) that carry them are also calibration lines.
- One Compton edge. Its error is mostly our allowance for the procedure. A rival that moved the edge by
  less than 8 keV would pass.
- Escape peaks are known to sit a few tens of eV off the full-energy scale in some detectors; no
  allowance is made. The annihilation line is lowered by the binding of the electrons it annihilates
  with, by a few eV; none either.
- The single-escape cases from three detectors disagree mildly (χ² 4.5 for 2 degrees of freedom); the
  error of their mean is scaled for it.
- The backscatter peak, the one feature that depends on the surroundings of the detector, is not scored.
