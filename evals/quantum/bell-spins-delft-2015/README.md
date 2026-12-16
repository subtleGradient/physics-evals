# quantum/bell-spins-delft-2015

**This eval separates nothing at three sigma, and is shown, not counted.** Quantum theory and a local model on
the CHSH bound both pass it; the experiment's own p-value against local realism is 0.039. The pass of
`local-hidden-variables` here is real. The quantum rows' pass is of an idealization, as the local pass is of a
bound: their ideal-singlet answer (S = 2.82) is itself 2.0 σ above the data (2.42 ± 0.20), while the paper's own
expectation from the measured state fidelity is 2.30 ± 0.07 (p.5). Read the eval as the record of the first
loophole-free experiment, not as a test that ranks. Not counting it was the independent reviewer's ruling
(`counts_note` in `eval.yaml`): the observable is already counted on experiments that decide it, and counting
this one would hand every local row a pass that reflects 245 trials and nothing else.

**What is asked.** The four spin correlators of the Delft 2015 Bell test: two electron spins in diamonds
1.3 km apart, heralded into the singlet state, each read out along one of two directions chosen at random.
The existing observable `bell.correlations`; one case, four numbers.

**Why these data.** It is the first Bell experiment in which the detection loophole and the locality
loophole were closed together (Hensen et al., arXiv:1508.05949, in
`~/Uploads/01b_arxiv-outsider-toes/thooft-cellular-automaton/`, next to the interpretation it tests). The paper
prints, above the bars of its Fig. 4a, the number of correlated and anti-correlated outcomes for each pair of
inputs. Those eight numerals are typed in
[data/delft-bell-2015/hensen2015.yaml](../../../data/delft-bell-2015/hensen2015.yaml) and checked against three
totals printed in the text (245 trials, k = 196, S = 2.42).

| inputs (a,b) | correlated | anti-correlated | E | binomial error |
|---|---|---|---|---|
| (0,0) | 46 | 7 | +0.736 | 0.093 |
| (0,1) | 63 | 16 | +0.595 | 0.090 |
| (1,0) | 46 | 16 | +0.484 | 0.111 |
| (1,1) | 10 | 41 | −0.608 | 0.111 |

S = E₁ + E₂ + E₃ − E₄ = 2.42 ± 0.20, as printed.

## What this eval can and cannot do

The experiment had 245 trials. Its own p-value against local realism is 0.039, about two standard
deviations. On this board's three-sigma rule a local model on the bound S = 2 passes, and so does quantum
theory for the ideal state (S = 2.82, which is 2 σ above the measured 2.42; the paper expected 2.30 ± 0.07 for
its real state). The eval separates neither from the other. It is on the board because it is the experiment
that first left no loophole, and because a pack that kept only the experiments that separate best would be
biased. The loophole-free experiments with enough trials to decide are `bell-photons-nist-2015` and
`bell-atoms-munich-2016`.

## Results (run of 2026-12-16, no probes)

| row | answer | χ²/dof | verdict |
|---|---|---|---|
| `status-quo`, `quantum-theory`, `pilot-wave`, `standard-model`, `eng-qutip`, `diosi-penrose`, `csl`, `csl-adler`, `logarithmic-nonlinear-vacuum`, `superfluid-vacuum` (one calculation, borrowed by all but the first; `eng-qutip` by a library) | ideal singlet: +0.762, +0.762, +0.647, −0.647 | 1.45 | PASS |
| `local-hidden-variables`; `fluid4d`, `asymmetric-tensor-fork` (+`-plus-gr`), `semiclassical-radiation`, `_patchwork` with the same local answer | the nearest point to the quantum answer that satisfies the CHSH inequalities | 1.58 | PASS |
| `superdeterminism` | none: contests the premise | | out of scope |

Both answers pass, as said in `eval.yaml` before they were run; every row above is named under `selected_for`. The difference in χ² between them, 0.5 for four
numbers, is the whole of what this experiment says on this board.

## What is theory-laden

Listed in `eval.yaml`. The main one: the state handed over is the ideal singlet and no calibration sample is
offered, because the paper's characterization data are figures. The real state has a fidelity of 0.92 ± 0.03.

## Known weaknesses

- Four numbers from 245 trials; no holdout; no calibration.
- The counts are numerals read from a rendered figure (not in the PDF's text layer), checked by three printed totals.
- The group's second run (2016) and the raw event record are not on this machine.
- The other test paper in the same folder, the BIG Bell Test (arXiv:1805.04431: thirteen experiments with
  settings chosen by people), is not an eval: each experiment has its own state and statistic, and a theory
  would need each apparatus's characterization to answer.
