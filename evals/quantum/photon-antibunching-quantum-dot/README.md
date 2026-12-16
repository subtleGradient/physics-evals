# quantum/photon-antibunching-quantum-dot

**Asked.** Light from one emitter, excited once per pulse, is divided by a beam splitter onto two detectors.
How many coincidences fall in the peak at zero delay (both detectors on the same pulse), relative to the
mean of the peaks at other delays (detections on different pulses)?

**Why it is on the board.** It is the most direct test that light is detected in quanta for which raw numbers
exist on this machine. For any classical wave, with a detector that fires in proportion to the intensity,
the ratio is <I²>/<I>² and cannot be less than 1, whatever the fluctuations of the intensity
(Cauchy-Schwarz). One photon cannot be absorbed twice: the quantum theory of the field gives 0 for an ideal
single emitter.

**Data.** `data/quantum-dot-hollow-core-fibre/g2.txt`: counts per 50 ps bin against the time difference,
-175 ns to +175 ns. The histogram shows a peak every 12.5 ns and none at zero.
**No description of the record is on this machine**: that the file is the correlation of a pulsed single
emitter behind a beam splitter is read from the file name and the histogram (see
[PROVENANCE.md](../../../data/quantum-dot-hollow-core-fibre/PROVENANCE.md)).

**Reduction** (`../_photon_peaks.py`; fixed and sent to the reviewer before any window was summed). The
window of a peak is the whole period (250 bins) centred on it; raw counts, no background subtracted. Target:
the zero-delay window divided by the mean of the 26 windows at 1 to 13 periods on either side.

| quantity | value |
|---|---|
| counts in the zero-delay window | 78 140 |
| mean counts in a reference window | 3 659 911 |
| ratio (the target) | 0.02135 |
| Poisson error | 0.00008 |
| spread of the reference peaks (0.65 % rms) as an error on the ratio | 0.00014 |
| allowance (ours) | 0.1 |
| the file `g2_with_laser.txt`, same rule, not scored | 0.0233 ± 0.0007 (Poisson) |

**Error model.** The allowance of 0.1 is ours: one tenth of the distance from the ideal single-emitter answer
(0) to the classical bound (1). It stands for re-excitation within a pulse, background and dark counts, which
no file here characterises. A classical wave fails without it (the bound 1 is some six thousand
statistical errors from the measured ratio); the ideal quantum answer 0 passes only with it (with the Poisson error and the
reference spread alone, 0 would be some 130 standard deviations from 0.021, for reasons that belong to the
source and not to the theory). The eval therefore tells 0 from 1 and nothing finer.

**Shown, not counted** (the reviewer's ruling before the target was computed): the record is here without
its description; the reduction and the allowance are ours. It becomes counted when the record's description
or paper is on this machine.

**Weaknesses.** One number. The apparatus is inferred. The side peaks next to zero are 2 per cent higher than
the far ones (an emitter that blinks); the reference is the mean of all 26. The tails of the neighbouring
peaks are inside the zero-delay window, so 0.021 is an upper bound on what the source itself does.
