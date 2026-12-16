# evals/quantum — foundations of quantum mechanics

Some theories on the board say that entanglement is not real, or that space is a classical medium. This pack
puts to every theory the experiments that were built to decide that: correlations between distant
measurements (Bell tests), and counting statistics that a classical wave cannot have. A theory answers
with its own numbers or is drawn as out of scope.

| eval | observable | data | scored numbers | counted |
|---|---|---|---|---|
| [bell-atoms-munich-2016](bell-atoms-munich-2016/README.md) | `bell.correlations` | event tables of two runs of the Munich atom-atom experiment (every valid event; counted here) | 8 (2 runs x 4 correlators) | yes |
| [bell-photons-nist-2015](bell-photons-nist-2015/README.md) | `bell.ch_ratio` | NIST's counts per setting pair for the published run | 1 | yes |
| [bell-photons-innsbruck-1998](bell-photons-innsbruck-1998/README.md) | `bell.correlation_scan` | the experimenters' coincidence counts for a scan of one analyser | 84 (21 voltages x 4 correlations) | yes |

The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md).

## What the three Bell evals have in common

- **The targets are counts.** Correlators and ratios are computed here from event tables or count tables,
  with binomial or Poisson errors. No published S value or p-value is a target.
- **The analysis choices were written down before the statistic was computed**, in the first entry of each
  eval's `theory_laden`, and where a choice was made after seeing numbers the entry says so.
- **No theory is asked to predict the quality of an apparatus.** The ideal quantum prediction (S = 2√2)
  is not what any of these experiments measured, because states and analysers are imperfect. Where the
  paper gives the state and efficiencies, they are inputs (NIST). Where it does not, an independent
  sample from the same apparatus is offered as calibration (Munich: the other heralded state; Innsbruck:
  alternate points of the scan), and the harness measures how many numbers a theory draws from it. Every
  theory gets the same offer.
- **A bound is not a prediction.** Local realism says S ≤ 2 (or R ≤ 1) and no more. The row
  `local-hidden-variables` therefore answers with the most generous local answer: the correlations a
  smooth fit of the calibration gives, moved to the nearest point that satisfies every CHSH inequality.
  Where that fails, every local model fails (given the eval's stated assumptions).
- **All three name `quantum-theory` and `pilot-wave` under `selected_for`**: the builder knew they would pass
  (and that the local row would fail). Those cells are places to check a claim, not passes that could
  have failed.

Loopholes, as the experiments state them: Innsbruck 1998 closes locality (fast random switching) and
needs fair sampling; NIST 2015 and Munich 2016 close locality and detection together. None closes
"superdeterminism" (settings not free), which no experiment can.

## What is in the uploads and is not an eval, and why

- **Double slit with electrons or molecules.** `17_zenodo.../electron_atomic-scale-double-slit_18189081`
  holds diffraction images (TIFF) and multislice simulations, not a fringe table with errors; turning
  images into a fringe visibility needs an image analysis that was not attempted here. The papers in
  `18_arxiv.../matter-wave-double-slit` (Bach 2013, Juffmann 2012, Shayeghi 2019) and the delayed-choice
  papers (Kim 2000, Jacques 2007) give their results as figures; nothing was digitised by eye.
- **Quantum eraser kit** (`quantum-eraser_open-source-kit_18001275`): results are PNG pictures only.
- **NIST raw time tags**: the one processed HDF5 file supplied is a run NIST marks "BAD SET, DO NOT
  ANALYZE" and has no clicks; see [data/nist-bell-2015/PROVENANCE.md](../../data/nist-bell-2015/PROVENANCE.md).
- **Innsbruck**: some thirty further run files carry no record of their analyser settings; the published
  "typical run" (S = 2.73 ± 0.02) is identified and vendored (`data/weihs-1998/longdist35_R.dat`; S
  recounted from its matrix: 2.728 ± 0.024) but is one number from the same experiment as the scan, and
  one survey is counted once.
- Not yet used, usable: the quantum-dot g2 and Hong–Ou–Mandel histograms
  (`HOM_quantum-dot_hollow-core-fibre_18234291`), two-photon tomography counts
  (`multiphoton-interference_entanglement-induced_10927445`), the typed results of the NV-centre tests
  (Hensen 2015, 2016), the four-photon GHZ test (Zhao 2003) and the Leggett-inequality test (Gröblacher 2007).

## What a classical continuum model of space has to say here

See the section of the same name in each eval's README. In one sentence: a medium with local dynamics
and signals no faster than light is a local realistic model, so it is bound by S ≤ 2 and R ≤ 1, and these
three experiments exceed those bounds by 5 to 30 standard deviations; it must either contain a
non-local element (and declare `ftl` and `entanglement` accordingly), deny the free choice of settings,
or fail these evals with its own numbers.
