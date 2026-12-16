# evals/radiation — gamma rays, X-rays and alpha particles: radiation and matter, from data

What a photon of a few hundred keV to a few MeV does in a detector: it scatters off an electron, it
is absorbed by an atom, or it makes an electron and a positron. And what comes out of nuclei and
atoms in the first place. The first two evals take their targets from raw pulse-height spectra of
germanium detectors, reduced here by code that is in the repository ([_shared.py](_shared.py)). The
next two take published measurements from tables parsed by script. The last is a calculation and is
not counted. Nothing is typed from a paper.

| eval | observable | data | cases | counted | year | sectors |
|---|---|---|---|---|---|---|
| [compton-edge-hpge](compton-edge-hpge/README.md) | `photon.compton_edge` | the Compton edge of the 1461 keV line in a raw spectrum (becquerel samples) | 1 (+3 off-grid) | yes (measured here; error model ours, stated in advance) | 2013 | quantum, electromagnetism |
| [pair-escape-peaks-hpge](pair-escape-peaks-hpge/README.md) | `photon.pair_peaks` | single- and double-escape peaks of 1461 and 2615 keV and the annihilation line in three raw spectra | 5 (+4 off-grid) | yes (measured here; statistical and scale errors) | 2013 | quantum, electromagnetism, particle |
| [k-alpha-x-ray-lines](k-alpha-x-ray-lines/README.md) | `xray.k_alpha` | K-alpha-1 energy and doublet splitting of 89 elements, Mg to Fm (NIST X-ray Transition Energies, measured column) | 89 (+3 off-grid) | yes (published measurements and errors) | 2003 | quantum, electromagnetism |
| [alpha-decay-half-lives](alpha-decay-half-lives/README.md) | `nucleus.alpha_half_life` | partial alpha half-lives of 100 even-even nuclei, Nd to Fm, given Q (ENSDF and AME2020 via the IAEA table) | 100 (+3 off-grid) | yes (published evaluations of measurements and their errors) | 2020 (nominal) | nuclear, quantum, electromagnetism |
| [compton-cross-section-xcom](compton-cross-section-xcom/README.md) | `photon.incoherent_cross_section` | Compton cross section per electron, 14 elements, 0.1 to 100 MeV (NIST XCOM) | 14 elements, 574 numbers (+3 off-grid) | **no**: XCOM is a calculation | 1987 | quantum, electromagnetism |

No eval of this pack crosses two domains of the board's ledger: every sector named above is a field
theory. The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md).

## What the first runs say

First runs of 2026-12-16, each row alone; the lead's full run is the record.

| eval | status quo | rows that calibrate it |
|---|---|---|
| compton-edge-hpge | PASS, 0.1 σ (relativistic kinematics) | `newtonian-light-quanta` FAIL 36 σ; `classical-wave-light` FAIL 203 σ |
| pair-escape-peaks-hpge | PASS, χ²/dof 0.26 | both of the above: out of scope |
| k-alpha-x-ray-lines | out of scope (its real calculation is not in the repository) | `moseley-1913` FAIL, closeness 12 %; `sommerfeld-1916` FAIL, closeness 57 % |
| alpha-decay-half-lives | FAIL strictly, closeness 54 % (Gamow; a factor 2.3 over 32 decades, one fitted radius) | `geiger-nuttall-law` FAIL, closeness 26 % |
| compton-cross-section-xcom (not counted) | FAIL, χ²/dof 4.8, closeness 98 % (free-electron Klein–Nishina; no binding) | `classical-wave-light` FAIL, closeness 6 % |

`relativistic-light-quanta`, a part of the status quo shown as its own row, passes the first two with
the status quo's own code and is named under `selected_for` there.

So: of the four counted evals the status quo has two firm passes, both on kinematics. On the two
evals with many numbers it has no pass: on one its calculation is missing from the repository, on
the other its answer is a one-parameter barrier model measured against data a hundred times more
precise than the model.

## How the raw spectra are reduced

One reduction serves both spectrum evals, so that a choice made for one is visible in the other.

- **Energy scale.** Each spectrum gets its own: a quadratic from channel to energy through the fitted
  centroids of up to ten gamma lines of the natural decay chains and potassium-40, at the energies
  evaluated in ENSDF (read from `data/iaea-gamma-decay/`). The calibration stored in the file is used only
  to find those lines. The rms of the residuals (0.02 to 0.10 keV) is carried as an error.
- **Peaks** are found without a list: local maxima of the spectrum smoothed over 1.5 keV, at least 4
  standard deviations above the local median, each fitted with a Gaussian on a straight line.
- **Steps** are fitted as a Gaussian-smeared drop between two straight lines, with peaks left out.

The peak positions against the evaluated line energies are the residuals of the energy scale. They
test the linearity of a detector, not a theory, and are reported in the READMEs, not scored.

## What is measured and what is evaluated

- Measured here, from counts: the positions of the escape peaks, of the annihilation line and of the
  Compton edge.
- Measured by others, published with errors, parsed by script: the X-ray line energies (crystal
  diffraction); the half-lives and Q values (evaluated averages of measurements).
- Evaluated and used as inputs or as the energy scale: the gamma-line energies of ENSDF.
- Calculated: everything in XCOM. The eval that uses it is not counted.

## Who made the measurements of the first two evals

The builder of the evals, who knew the textbook answers. Each README lists the rules that were fixed
before any theory was run, the two rules that were changed after a first look and why (the dominance
rule of the Compton edge; the hidden-line rule of the escape peaks), and what was seen and is not
scored. A reader who thinks that disqualifies a number can see which.

## Looked at and not built

- **Decay-scheme consistency with recoil** (a crossover gamma ray against the sum of the two cascade
  gamma rays, which differ by E₁E₂/Mc²). In the IAEA files the crossover energies precise enough to
  show the recoil term are not independent measurements: cobalt-60's 2505.692 keV equals the cascade
  sum minus the recoil term to the last printed digit, and the most precise iridium-192 and
  europium-154 entries do the same to within one unit of the last digit. The evaluators derived
  them from the level scheme. The identity holds by construction.
- **Resolution against energy.** Peak widths were measured in four spectra. The widths scatter by
  several standard deviations around any two-parameter law (doublets, peak tails, a third term in real
  detectors), and a law with free coefficients tests a detector model, not a theory.
- **Backscatter peak; CsI and NaI spectra; the thallium-208 edge.** See the Compton-edge README.
- **Photoelectric scaling, pair threshold, total attenuation from XCOM.** See the XCOM README.
