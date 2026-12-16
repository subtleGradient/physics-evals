# evals/radiation — gamma rays in matter, from raw data

What a photon of a few hundred keV to a few MeV does in a detector: it scatters off an electron, it
is absorbed by an atom, or it makes an electron and a positron. The first two evals of this pack take
their targets from raw pulse-height spectra of germanium detectors, reduced here by code that is in
the repository ([_shared.py](_shared.py)). The third takes published measurements of the X-ray lines
that atoms emit after absorbing a photon. Nothing is typed from a paper.

| eval | observable | data | cases | counted |
|---|---|---|---|---|
| [compton-edge-hpge](compton-edge-hpge/README.md) | `photon.compton_edge` | the Compton edge of the 1461 keV line in a raw spectrum (becquerel samples, 2013) | 1 (+3 off-grid) | yes (measured here; error model ours, stated in advance) |
| [pair-escape-peaks-hpge](pair-escape-peaks-hpge/README.md) | `photon.pair_peaks` | single- and double-escape peaks of 1461 and 2615 keV and the annihilation line in three raw spectra (2013 to 2017) | 5 (+4 off-grid) | yes (measured here; statistical and scale errors) |
| [k-alpha-x-ray-lines](k-alpha-x-ray-lines/README.md) | `xray.k_alpha` | K-alpha-1 energy and doublet splitting of 89 elements, Mg to Fm (NIST X-ray Transition Energies, measured column) | 89 (+3 off-grid) | yes (published measurements and errors) |

The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md).

## How the spectra are reduced

One reduction serves both evals, so that a choice made for one is visible in the other.

- **Energy scale.** Each spectrum gets its own: a quadratic from channel to energy through the fitted
  centroids of up to ten gamma lines of the natural decay chains and potassium-40, at the energies
  evaluated in ENSDF (read from `data/iaea-gamma-decay/`). The calibration stored in the file is used only
  to find those lines. The rms of the residuals (0.02 to 0.10 keV) is carried as an error.
- **Peaks** are found without a list: local maxima of the spectrum smoothed over 1.5 keV, at least 4
  standard deviations above the local median, each fitted with a Gaussian on a straight line.
- **Steps** are fitted as a Gaussian-smeared drop between two straight lines, with peaks left out.

## What is measured and what is evaluated

The positions of peaks and of the step are measured here, from counts. The gamma-line energies that
fix the energy scale and that are handed to a theory as inputs are evaluated (ENSDF averages of
published measurements). Both evals therefore test a relation between energies on one scale, not an
absolute energy.

## Who made the measurements

The builder of the evals, who knew the textbook answers. Each README lists the rules that were fixed
before any theory was run, the two rules that were changed after a first look and why, and what was
seen and is not scored. A reader who thinks that disqualifies a number can see which.
