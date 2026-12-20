# evals/quantum — foundations of quantum mechanics

Some theories on the board say that entanglement is not real, or that space is a classical medium. This pack
puts to every theory the experiments that were built to decide that: correlations between distant
measurements (Bell tests), and counting statistics that a classical wave cannot have. A theory answers
with its own numbers or is drawn as out of scope.

| eval | observable | data | scored numbers | counted |
|---|---|---|---|---|
| [bell-atoms-munich-2016](bell-atoms-munich-2016/README.md) | `bell.correlations` | event tables of two runs of the Munich atom-atom experiment (every valid event; counted here) | 8 (2 runs x 4 correlators) | yes |
| [bell-spins-delft-2015](bell-spins-delft-2015/README.md) | `bell.correlations` | eight counts printed in Fig. 4a of Hensen et al. (245 trials, electron spins 1.3 km apart; the first test with both loopholes closed; **separates nothing at 3 sigma**: the experiment's own p-value is 0.039, and quantum theory and `local-hidden-variables` both pass) | 4 | no (reviewer's ruling: the weakest of four experiments on an observable already counted; counting it would hand every local row a pass from 245 trials) |
| [bell-photons-nist-2015](bell-photons-nist-2015/README.md) | `bell.ch_ratio` | NIST's counts per setting pair for the published run | 1 | yes |
| [multipath-interference-2017](multipath-interference-2017/README.md) | `interference.higher_order_term` | Kauten et al. 2017 (NJP 19, 033017): three-, four- and five-path interference terms of a five-path interferometer, laser and single photons, Table II | 9 | yes |
| [bell-photons-innsbruck-1998](bell-photons-innsbruck-1998/README.md) | `bell.correlation_scan` | the experimenters' coincidence counts for a scan of one analyser | 84 (21 voltages x 4 correlations) | yes |
| [ghz-four-photons-2003](ghz-four-photons-2003/README.md) | `ghz.fourth_correlation` | four visibilities typed from Zhao et al. 2003 (three given, one scored) | 1 | yes |
| [contextuality-ions-2009](contextuality-ions-2009/README.md) | `contextuality.square_product` | Kirchmair et al. 2009 (Nature 460, 494): the six row and column products of the Mermin-Peres square for two ions in the singlet state, Fig. 2 (five given, one scored) | 1 | yes |
| [positron-talbot-lau-2019](positron-talbot-lau-2019/README.md) | `interference.talbot_lau_relative_contrast` | Sala et al. 2019 (Sci. Adv. 5, eaav7610): fringe contrast of single positrons behind two gratings at 16, 11, 9 and 8 keV relative to 14 keV, Table 1; a de Broglie wave loses contrast away from the Talbot revival, a ballistic shadow does not | 4 | no (allowance of 0.15 ours: with the printed errors the ideal wave answer misses at 8 and 9 keV, and the authors call their model qualitative) |
| [delayed-choice-single-photon-2006](delayed-choice-single-photon-2006/README.md) | `photon.delayed_choice_interferometer` | three numbers typed from Jacques et al. (anticorrelation, visibility closed, visibility open) | 3 | no (error allowance set by the builder knowing the numbers) |
| [collapse-radiation-gran-sasso](collapse-radiation-gran-sasso/README.md) | `collapse.spontaneous_radiation_counts` | two counts typed from Donadi et al. (measured and simulated background, 1 to 3.8 MeV, germanium underground); an exclusion test of spontaneous collapse, scored on the counts and not on the published limit | 1 | yes (error model ruled on by the reviewer before any theory ran) |
| [photon-antibunching-quantum-dot](photon-antibunching-quantum-dot/README.md) | `photon.pulsed_coincidence_ratio` | a raw coincidence histogram of a pulsed single emitter behind a beam splitter (Zenodo record 18234291, here without any description): zero-delay peak over the mean of 26 side peaks, 0.0214; any classical wave gives at least 1 | 1 | no (reviewer's ruling before the target was computed: the record is undescribed, and the allowance of 0.1 that lets an ideal emitter's 0 pass is ours) |
| [hong-ou-mandel-quantum-dot](hong-ou-mandel-quantum-dot/README.md) | `photon.pulsed_coincidence_ratio` | the sister histogram: successive pulses meeting in an interferometer with one period of delay (layout **inferred** from the histogram); zero-delay peak over the far peaks, 0.0351; classical pulses of unrelated phase give at least 1/2 | 1 | no (the same record; the layout is our reading; allowance 0.05 ours) |

The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md).

The first three are counted from event or count tables. The last two are typed from papers, each number
with its page; the GHZ eval uses the printed error, the delayed-choice eval an allowance of ours and is
therefore shown and not counted. The delayed-choice eval is the nearest thing to the double-slit
experiment for which the uploads hold numbers: one quantum, two paths, and the choice between
"which path" and "interference" made after the quantum is inside. For matter, the nearest is the
positron eval: single positrons through two gratings, where a de Broglie wave loses contrast away from the
energy of the Talbot revival and a ballistic shadow does not. It too is shown and not counted (an allowance
of ours; see its README).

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

## The two photon-counting evals

Both ask one question of one observable: in a histogram of delays between two detectors, how large is the
coincidence peak at zero delay relative to the peaks where the detected light comes from different pulses?
Behind one beam splitter a classical wave of any statistics gives at least 1 (Cauchy–Schwarz) and one
photon gives 0: `photon-antibunching-quantum-dot` is the cleanest evidence on this board that light is
detected in quanta, and the statement against classical waves is a theorem. In the interferometer
(`hong-ou-mandel-quantum-dot`) identical photons give 0 and classical pulses of unrelated phase at least
1/2; that bound is **not** a theorem for every classical wave (a train with phase steps of 0 or π empties
the zero-delay peak too), and the eval says so. Both are shown and not counted: the record they come from
is on this machine without its description, so the apparatus is our reading of file names and histograms,
and the allowance that covers the real source's imperfection (measured 0.021 and 0.035, ideal 0) is ours.
Rows: the status quo (a Fock-space calculation of its own), `quantum-theory`, `standard-model` and
`pilot-wave` (borrowed from it) answer 0 and pass by the allowance; `semiclassical-radiation`,
`classical-wave-light` and `fluid4d` (antibunching only) answer the classical minimum and fail whatever
the allowance; `local-hidden-variables`, `asymmetric-tensor-fork` and `maxwell-electrodynamics` (which has no theory of a detector) decline with their reasons.

## What is in the uploads and is not an eval, and why

- **Double slit with electrons or molecules.** `17_zenodo.../electron_atomic-scale-double-slit_18189081`
  holds diffraction images (TIFF) and multislice simulations, not a fringe table with errors; turning
  images into a fringe visibility needs an image analysis that was not attempted here. The papers in
  `18_arxiv.../matter-wave-double-slit` (Bach 2013, Juffmann 2012, Shayeghi 2019) and the delayed-choice
  paper of Kim et al. (2000) give their results as figures; nothing was digitised by eye. (Jacques et al.
  print three numbers in their text; those are the delayed-choice eval.) Searched on 2026-12-20 for open
  copies with fringe numbers and errors, without success: Zeilinger et al. 1988 (neutrons, Rev. Mod. Phys.,
  paywalled; profile a figure), Arndt et al. 1999 and the C. R. Physique 2001 follow-up (C60, paywalled),
  Nairz et al. 2001 (C70 single slit, arXiv:quant-ph/0105061: two beam widths in the text, no errors, velocity
  not given), Brezger et al. 2002 and Eibenberger et al. 2013 (Talbot-Lau visibilities, model-dependent; the
  printed V = 33(2) % at 10 123 u is below the paper's own closed formula evaluated by us with its stated parameters and velocity spread, about 46 %), Frabboni et al. 2012
  (camera length not given), Harada et al. 2018 (fringe spacings without errors), Jacques et al. 2005 (biprism;
  alpha = 0.13 +- 0.01 set by background light the paper does not quantify).
- **Quantum eraser kit** (`quantum-eraser_open-source-kit_18001275`): results are PNG pictures only.
- **NIST raw time tags**: the one processed HDF5 file supplied is a run NIST marks "BAD SET, DO NOT
  ANALYZE" and has no clicks; see [data/nist-bell-2015/PROVENANCE.md](../../data/nist-bell-2015/PROVENANCE.md).
- **Innsbruck**: some thirty further run files carry no record of their analyser settings; the published
  "typical run" (S = 2.73 ± 0.02) is identified and vendored (`data/weihs-1998/longdist35_R.dat`; S
  recounted from its matrix: 2.728 ± 0.024) but is one number from the same experiment as the scan, and
  one survey is counted once.
- The quantum-dot g2 and Hong–Ou–Mandel histograms (`HOM_quantum-dot_hollow-core-fibre_18234291`) are now
  the two photon-counting evals above; the BB84 count rates and the fibre attenuation table of that folder
  are not used. Not yet used, usable: the Hong–Ou–Mandel scans of `HOM_hyperentangled-photons_18833943`
  (coincidences against delay with settings files; a dip whose baseline is in the data), two-photon tomography counts
  (`multiphoton-interference_entanglement-induced_10927445`), the typed results of the NV-centre tests
  (Hensen 2015, 2016: S = 2.42 ± 0.20 and 2.35 ± 0.18 as printed) and of the Leggett-inequality test
  (Gröblacher 2007), and the four-photon Bell value of Zhao 2003.

## What a classical continuum model of space has to say here

See the section of the same name in each eval's README. In one sentence: a medium with local dynamics
and signals no faster than light is a local realistic model, so it is bound by S ≤ 2 and R ≤ 1, and these
three experiments exceed those bounds by 5 standard deviations and more; in the GHZ test its elements of
reality give a correlation of the wrong sign; and if its light is a wave with detectors that fire on
intensity, two detectors behind a beam splitter must fire together at least as often as chance, against
a measured 0.12 of chance; it must either contain a
non-local element (and declare `ftl` and `entanglement` accordingly), deny the free choice of settings,
or fail these evals with its own numbers.
