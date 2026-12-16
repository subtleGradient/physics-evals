# quantum/bell-chsh — the CHSH combination in five Bell tests

**What is asked.** Two systems are prepared together and measured at two distant stations, each along one of two
directions chosen at random for every pair; each station records +1 or −1. A theory is told the four
directions and what the experimenters measured on their source beforehand (the correlation of the outcomes
with both stations along Z, and along X, and how faithfully each station reads out). It answers with
S = |E(a0,b0) + E(a0,b1) + E(a1,b0) − E(a1,b1)|. Any theory in which each system carries its own instructions
and the settings are free gives at most 2 (Clauser, Horne, Shimony and Holt); quantum mechanics allows up to
2√2 = 2.83.

**What a theory must supply.** A rule for the correlation of two outcomes at two directions, given the source.
Only the bound is needed to fail: a local theory may answer anything up to 2.

## Cases

| case | systems | what closes which loophole | inputs from the paper | measured S |
|---|---|---|---|---|
| weihs-1998-innsbruck | photon pairs, polarization, 400 m | fast random switching (locality); 5 % collection efficiency, so detection is open | polarizers 0°, 45° and 22.5°, 67.5°; visibility of the perfect correlations "about 97 %" | 2.73 ± 0.02 ("a typical observed value", 14 700 coincidences in 10 s) |
| hensen-delft-2015-2016 | electron spins in diamond, 1.3 km, heralded | locality and detection | readout rotations 0, π/2 and ∓(3π/4 + 0.026π); fidelity to the singlet 0.92 ± 0.03; readout fidelities 97.1 % and 96.3 % | 2.38 ± 0.136 (245 + 300 trials; 2.42 ± 0.20 and 2.35 ± 0.18) |
| rosenfeld-munich-2016-04-07 | rubidium atoms, 398 m, heralded | locality and detection | spin directions 0°, 90° and ∓45°; contrast of the preceding run (27 Nov 2015: S = 2.415 ± 0.185) | 2.256 ± 0.0537 |
| rosenfeld-munich-2016-04-15 | the same | the same | contrast of the run of 7 April | 2.221 ± 0.0332 (10 000 events) |
| rosenfeld-munich-2016-06-14 | the same | the same | contrast of the run of 15 April | 2.096 ± 0.0340 (10 000 events, the announced public run) |

Every number is typed in [data/quantum-foundations/bell_tests.yaml](../../../data/quantum-foundations/bell_tests.yaml)
with its page and the string as printed, and checked by `check_typed_numbers.py` there.

## Error model (fixed before any theory was run)

The error of a case is the printed statistical error of S in quadrature with the uncertainty of the
characterisation that is handed to the theory as input:

- Innsbruck: 0.02, and 2√2 × 0.005 = 0.014 for a visibility printed as "about 97 %" (half a unit of the last
  digit; the paper gives no error, so this number is ours). Total 0.024.
- Delft: 0.136, and the ±0.07 that the authors print for the S they expect from their characterisation. Total 0.153.
- Munich: the error of the run, and the error of the preceding run from which the contrast is taken.

The status quo's answer for Delft (2.28) was computed before the error model was written down, and the authors'
own expectation (2.30 ± 0.07) and Innsbruck's (at most 2.74) are printed in the papers. Nothing was adjusted
after the first run of the theories; the third Munich case, where the apparatus did worse in June than in
April, is left as it fell (2.6 standard deviations below the expectation, by the paper's own numbers).

**What was changed after the first run.** One thing, and it was changed after a flag on the favoured row.
Commit 1f13d8c removed the analyser directions from the jitter probe after the first run of the theories had
flagged the status quo `rough-response` on this eval. The physical reason: the experiments sit at the optimum
of their settings, where S is stationary to first order in the angles, so a small jitter of the directions
changes the answer only in second order and the probe read that as a rough response. The reason is sound, but
the order of events is what it is: the probe of this eval was edited after it had flagged the row that the eval
favours, and no target, error or verdict was changed by it.

## What the status quo scores and why

Quantum mechanics with the inputs as given: 2.744 for Innsbruck, 2.278 for Delft, and the preceding run's S for
Munich. PASS, χ²/dof 1.7. `quantum-theory`, `pilot-wave` and `superdeterminism` borrow the same calculation.
`local-hidden-variables` answers 2 (Bell's sign model at full contrast, the most a local theory can say) and
fails by 30 standard deviations, almost all of it from Innsbruck; on the loophole-free cases alone it is
2.5 (Delft), 1.3, 3.5 and 2.0 standard deviations low with the errors of this eval, which include the
characterisation's uncertainty although a bound does not use it (next section gives the printed-error values;
the papers' own p-values, which do not assume Gaussian errors, are in the YAML).

## The Munich chain, and the verdicts without it

The three Munich cases are not independent: each run is the target of one case and supplies the contrast of the
next, so neighbouring residuals share a run with opposite signs. The scored χ² treats them as independent. The
alternative, asked for by the independent reviewer: Munich as one block, the first run (27 November 2015, 300
events, S = 2.415 ± 0.185) as the only characterisation, the three later runs as targets, and the first run's
error as a term common to all three in the covariance.

| theory | as scored (five cases) | Munich as one block |
|---|---|---|
| status quo | χ² 8.7 for 5, 1.5σ: PASS | χ² 12.0 for 5 (Munich 11.2 for 3: the three runs disagree among themselves, 2.256, 2.221, 2.096), 2.1σ: PASS |
| local-hidden-variables | χ² 912 (Innsbruck 888, Delft 6.2, Munich 1.8 + 12.3 + 4.1): FAIL | χ² 905 (Munich 10.5 for 3): FAIL |

With the printed errors alone, which is the right comparison for a bound that uses no characterisation, the
runs stand above 2 by 2.8σ (Delft, both runs) and 4.8σ, 6.7σ, 2.8σ (Munich), and 36σ (Innsbruck, statistical).

## Who is favoured, and known weaknesses

- Quantum mechanics is favoured by the eval existing: the experiments were designed around its prediction, the
  source is described by two correlations (most of a quantum state), and the person who added the eval knew its
  answers. All rows that give them are named in `selected_for`.
- For Munich, no characterisation is printed; the "prediction" is that the apparatus repeats its last run, and
  neighbouring cases share a run. These three cases test "above 2, reproducibly", not the quantum value.
- Innsbruck's S is one run picked by its authors as typical, with a statistical error only, and with the
  detection loophole open. It dominates the verdict on local realism here. The time tags of eight runs of
  that experiment are in the uploads, and `data/quantum-foundations/innsbruck_time_tags.py` recomputes them
  with the experimenters' own clock shift and coincidence window: the run that matches the paper's typical one
  (`longdist35`, 14 576 coincidences in 10 s) gives S = 2.727 ± 0.024, and the eight runs of that day give
  1.949, 1.952, 2.053, 2.104 (settings away from the optimum) and 2.636, 2.703, 2.719, 2.727. So "typical" means
  the best of four runs at the good settings, by 0.03. The settings of the individual runs are not documented
  well enough in the archive to ask a theory about each, which is why the case stays the printed one.
- Delft's inputs rest on our reading of "fidelity 0.92" as pure dephasing.
- Not here, because they report other quantities: NIST 2015 (counts, see quantum/bell-nist-raw) and Vienna 2015
  (an Eberhard J-value of 7.27 × 10⁻⁶ against a pure-state expectation of "about 4 × 10⁻⁵", the difference
  attributed in words to visibility and background: no theory could be scored on that fairly).
