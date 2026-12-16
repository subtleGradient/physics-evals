# pk-hom: photon counting (antibunching and two-photon interference), session 3

Builder: pk-hom. Reviewer: audit-evals-a. All times PST, 2026-12-15.

## What was asked, and what was found on this machine

The owner asked for evals on quantum interference. The uploads hold raw coincidence histograms of a
quantum-dot single-photon source (`~/Uploads/17_zenodo-quantum-foundations-data/HOM_quantum-dot_hollow-core-fibre_18234291/`:
`g2.txt`, `hom.txt` and the same two "with laser"). **No paper, README or settings file of that record is on
this machine**; a search of the uploads for "hollow-core" and for the record number finds nothing about it.
Everything the two evals say about the apparatus is read from file names and from the histograms, and is
declared as our reading.

## Order of events

1. 20:53. A peak finder was run on the four files (positions and heights of peaks). Seen: a peak every
   12.5 ns; none at zero delay in any file; in `hom.txt` the peaks at one period about 0.79 of the far ones;
   in `g2.txt` the peaks nearest zero some 5 per cent higher than distant ones.
2. 20:54. The reduction rule and the error model were sent to audit-evals-a **before any window was
   summed**: whole-period windows of 250 bins, raw counts, no background; ratio of the zero-delay window to
   the mean of the reference windows; sigma² = Poisson² + (ratio × rms spread of the reference areas)² +
   allowance², allowance one tenth of the gap between the ideal single-emitter answer and the classical
   bound (0.1 and 0.05). The rule was early, not blind: the peak finder had shown that the zero-delay peak
   is under 2 per cent of the side peaks in height.
3. 20:54. The reviewer ruled: build both, **both shown and not counted**, because nothing here states
   what was measured and the allowance is invented; the antibunching eval to be counted when the record's
   description is on this machine. Year: that of the upload, with "date of measurement unknown".
4. 20:55. Red commit 691d432 (evals, reduction, five tests on synthetic histograms; no theory answers).
   Targets: 0.02135 and 0.03515.
5. 20:57. While writing the classical row's answer, before any theory ran: the bound "classical ≥ 1/2"
   for the interferometer is **not a theorem** (commit 069c79e; see below). No target, rule or error
   changed.
6. 20:57 onward. Theory answers (below).

## The two evals

| eval | target | Poisson | reference spread | allowance (ours) | classical answer | ideal quantum answer |
|---|---|---|---|---|---|---|
| `quantum/photon-antibunching-quantum-dot` | 0.02135 | 0.00008 | 0.00014 | 0.1 | ≥ 1 (theorem) | 0 |
| `quantum/hong-ou-mandel-quantum-dot` | 0.03515 | 0.00012 | 0.00012 | 0.05 | ≥ 1/2 if successive pulses have unrelated phases | 0 |

Not scored, in `meta`: the "with laser" files by the same rule (0.0233 ± 0.0007 and 0.0364 ± 0.0009,
Poisson only); the ratio of the peaks at one period to the far peaks in `hom.txt`, 0.784 (3/4 for single
photons in the inferred layout, 1 for classical pulses): the check of the layout that could have failed;
the visibility 1 − 2 × ratio = 0.930, which assumes ideal splitters and takes the distinguishable level
from a counting argument, because no run with crossed polarisations is in the folder.

## Last run (20:59, these rows only; the two evals with probes for the first two rows, without for the rest)

| row | antibunching | Hong–Ou–Mandel | how |
|---|---|---|---|
| `status-quo` | PASS, 0 against 0.0214 (0.2 σ) | PASS, 0 against 0.0351 (0.7 σ) | its own Fock-space calculation (`modules/photon_counting.py`) |
| `quantum-theory`, `standard-model` | PASS | PASS | the status quo's module, through fixer-2's generated files |
| `pilot-wave` | PASS | PASS | borrowed from the status quo, declared; asserted for light |
| `semiclassical-radiation` | FAIL, 1 (9.8 σ) | FAIL, 0.5 (9.3 σ) | its own classical calculation; the 0.5 by a declared extra reading (phases unrelated) |
| `classical-wave-light` | FAIL | FAIL | borrowed from `semiclassical-radiation`, declared; `stated: false` |
| `fluid4d` | FAIL, 1 (9.8 σ) | declined | by the lead's authorisation: the antibunching answer from P4, borrowed from `semiclassical-radiation` |
| `local-hidden-variables` | declined | declined | local realism does not constrain this ratio |
| `asymmetric-tensor-fork` | declined | declined | at-fork-2: nothing is printed about a wave at a beam splitter |
| `maxwell-electrodynamics` | declined | declined | fixer-2: no theory of a detector |

The σ are of the evals' allowances. Without the allowance the classical answers are 0.98 and 0.46 from the
targets against errors of 0.00016 and 0.00017, and the ideal quantum answer 0 is 130 and 210 such errors
from the targets.

## What is honest to claim

- In a raw histogram on this machine, the zero-delay coincidence peak of light that (by its file name and
  its shape) comes from a pulsed single emitter behind a beam splitter is 2.1 per cent of the other peaks.
  For **any** classical wave with detectors that fire in proportion to the intensity it is at least 100 per
  cent. That is a theorem (Cauchy–Schwarz for a stationary train), it does not depend on the allowance, and
  it is the most direct evidence on this board that light is detected in quanta.
- Every row on the board that treats light as a classical wave and answers at all fails that cell.
- The status quo's answers are computed (eight modes, 256 × 256 matrices), not asserted; the detector
  model (Glauber's formula) is adopted and declared.

## What is not honest to claim

- **That quantum theory "predicted 0.021" or "0.035".** It answers 0 for an ideal source and passes only
  inside an allowance that the builder set. The eval tells 0 from the classical bound and nothing finer. The
  re-excitation probability, the background and the indistinguishability of this dot are not modelled and
  not given by any file.
- **That the Hong–Ou–Mandel eval refutes every classical wave.** A classical train whose successive pulses
  differ in phase by 0 or π at random sends all the light of a time slot to one output or the other and
  empties the zero-delay peak (ratio 0). It gives 1, not 3/4, for the peaks at one period (measured 0.784)
  and at least 1 behind one beam splitter, so the two histograms together exclude it; the scored number of
  the Hong–Ou–Mandel eval alone does not. The classical rows answer 1/2 by a declared reading (phases
  unrelated), which is the natural one for spontaneous emission and is not forced by their postulates.
- **That either cell is a counted pass or fail.** Both evals are shown only. The apparatus is inferred; the
  layout of the interferometer in particular is read off the 1 : 3/4 pattern of the histogram.
- **That the measured 0.784 confirms the layout to better than a few per cent.** 3/4 was expected; blinking
  (the antibunching file's nearest peaks are 2 per cent high) explains part of the difference, the rest is
  unexplained (unequal splitters would do it).
- **The year.** `year: 2026` is the year of upload; the date of the measurement is unknown.
- Citations of Kimble, Dagenais and Mandel (1977), Hong, Ou and Mandel (1987), Santori et al. (2002), Glauber
  and Bohm's Appendix A are from memory and marked so.

## Looked at and not built

- **Photon-subtraction duality tables** (`wave-particle-duality_photon-subtraction_24148733`,
  `results/table_S2_S_and_C.csv`: a phase-contrast measure S for twelve states). Not built: the control
  parameter s0 that would be the input is itself fitted to the same reconstructed states with the quantum
  model (table S1), so the question "given s0, what is S" is circular; and the table's own standard-form
  value of S is two to four times the measured one (0.169 against 0.046; 0.881 against 0.365), with the
  deposit's README saying that the standard-form curves are not overlaid on the data and that the
  efficiency which would connect them is frame-dependent and not quoted. No question with one honest
  answer can be put to a theory from these tables alone. The raw quadrature samples are there; an eval on
  them (a Wigner-function negativity, say) would be a new reduction and was not attempted.
- **Electron "atomic-scale double slit"** (`electron_atomic-scale-double-slit_18189081`). Not built: the
  deposit is experimental images (TIFF) and a notebook of multislice simulations of a focused probe in
  Si[110] with thermal vibrations from a fitted force-constant potential. The comparison the authors make
  is between figures; there is no table of a fringe contrast with an error, and the answer a theory would
  have to give needs a dynamical-diffraction simulation with a phonon model, which no row has. Reducing the
  images to a contrast would be our image analysis, not the experiment's number.
- **The hyperentangled-photon scans** (`HOM_hyperentangled-photons_18833943`): coincidences against the
  position of a delay stage for photons of one pair and of independent pairs, and polarisation-resolved
  scans with settings files (two analyser stages, all two-fold coincidences recorded, 99 positions, six
  bases, two prepared states labelled `HV_VH_minus` and `HV_VH_plus`). Looked at for a quarter of an hour
  and **not built**. What the counts show (computed here from the files, H/V basis): the fraction of pairs
  whose photons are found at different analyser stages is 0.505 far from the centre of the scan and 0.067
  at the centre for the state labelled minus, and 0.528 and 0.946 for the state labelled plus. That is
  two-photon interference that turns from bunching to antibunching with the prepared state, with the
  baseline in the same scan (no allowance for a reference is needed), and it would be a better eval than
  the two built here. Why it is not built: which of the two should bunch depends on the symmetry of the
  whole two-photon state, polarisation times frequency (an antisymmetric polarisation state bunches only if
  the frequency part is antisymmetric too), and the frequency state is described in the deposit's paper,
  which is not on this machine; the files do not say what "T" and "R" of a stage are, which is our
  reading again. A theory cannot be given the state as an input without guessing it from the answer.
- The BB84 count rates and the fibre attenuation table of the quantum-dot folder: a key-distribution
  demonstration and a property of a fibre; no theory on the board is divided by them.

## Changes to rows, all additive (a new module and an `observables.d` fragment each)

`status-quo` (`photon_counting.py`, with `derivations/photon_counting_check.py`), `semiclassical-radiation`,
`classical-wave-light`, `pilot-wave`, `local-hidden-variables`, and `fluid4d` (authorised by the lead;
README and WHAT_IT_WOULD_TAKE carry one line each; its counted tallies do not change).

## Data wishes

1. The description or paper of Zenodo record 18234291 (repetition rate, interferometer, polarisation of
   each run, meaning of "with laser", date). With it the antibunching eval can be counted.
2. From the same experiment, if it exists: a Hong–Ou–Mandel run with crossed polarisations (the
   distinguishable reference), and the source's independently measured re-excitation probability, so that
   the allowance can be replaced by an input.
3. The paper of the hyperentangled-photon deposit (Zenodo 18833943): with the two-photon state stated, the
   polarisation-resolved scans become an eval in which entanglement decides between bunching and
   antibunching, from counts, with the baseline in the data.
4. A double-slit fringe as a table with errors (already item 9 of docs/DATA_WISHLIST.md).
