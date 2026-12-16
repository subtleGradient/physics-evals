# quantum/hong-ou-mandel-quantum-dot

**Asked.** A train of pulses from one emitter passes an interferometer whose two paths differ by one repetition
period, so that light of one pulse meets light of the pulse before at the second beam splitter. One detector
on each output. How many coincidences fall in the peak at zero delay, relative to the mean of the peaks two
or more periods away?

**Why it is on the board.** Two identical photons that meet at a 50:50 beam splitter leave together (Hong, Ou
and Mandel): the zero-delay peak is empty. Classical pulses interfere too, but if their phases are unrelated from pulse
to pulse their coincidences cannot fall below half of what non-overlapping pulses give. In the usual words:
dip visibility at most 1/2 for classical light, up to 1 for single photons.

**The bound 1/2 is not a theorem for every classical wave.** A classical train whose successive pulses differ
in phase by 0 or π at random sends all the light of a time slot to one output or the other, and its
zero-delay peak is empty. That train gives 1, not 3/4, for the peaks at one period, and at least 1 in the
antibunching eval. So this eval alone refutes classical light without a phase relation between successive
pulses; the unconditional statement is [photon-antibunching-quantum-dot](../photon-antibunching-quantum-dot/README.md).

**Data.** `data/quantum-dot-hollow-core-fibre/hom.txt`, the same format as the antibunching file.
**No description of the record is on this machine.** The layout above is *inferred* from the histogram, and
the whole eval rests on that inference.

**The inference, and the check that could have failed.** Let every pulse carry one photon; each photon takes
the short or the long path (probability 1/2 each) and, if it does not interfere, either output (1/2 each).
In time slot m there arrive the photon of pulse m by the short path and that of pulse m-1 by the long path.
Count the ways two *different* photons can arrive k slots apart, each way having probability 1/4:

| delay k | ways | coincidences relative to far peaks |
|---|---|---|
| 2 or more | 4 | 1 |
| 1 | 3 (the fourth would need the same photon twice) | 3/4 |
| 0 | 2 | 1/2 if the photons can be told apart; (1 - V)/2 if they overlap with visibility V; 0 if identical |

For classical pulses of steady intensity and unrelated phases the same layout gives 1 at k = 1 (a wave divides)
and, at k = 0, 1/2 with perfect overlap and 1 with none. Measured: the peaks at one period are **0.784** of
the far peaks (3/4 expected for single photons, 1 for classical pulses; the antibunching file shows the
nearest peaks 2 per cent high from blinking, which accounts for part of the difference from 0.75; the rest,
about 2 per cent, is unexplained and would follow from beam splitters that are not exactly 50:50). The
reading survives its check; it is still our reading.

**Reduction** (`../_photon_peaks.py`; fixed before any window was summed). Whole-period windows, raw counts,
no background. Target: the zero-delay window over the mean of the 24 windows at 2 to 13 periods.

| quantity | value |
|---|---|
| counts in the zero-delay window | 89 548 |
| mean counts in a reference window | 2 547 833 |
| ratio (the target) | 0.03515 |
| Poisson error | 0.00012 |
| spread of the reference peaks (0.33 % rms) as an error on the ratio | 0.00012 |
| allowance (ours) | 0.05 |
| visibility 1 - 2 x ratio, if the splitters are ideal (not scored) | 0.930 |
| the file `hom_with_laser.txt`, same rule, not scored | 0.0364 ± 0.0009 (Poisson) |

No run with crossed polarisations is in the folder, so the usual visibility 1 - C_parallel/C_crossed cannot
be formed from data; the 0.930 above takes the distinguishable level from the counting argument.

**Error model.** The allowance of 0.05 is ours: one tenth of the distance from identical photons (0) to the
classical bound (1/2). It stands for photons that are not perfectly identical, re-excitation and background.
A theory is not asked for the quality of this quantum dot. The classical bound 1/2 is far outside any error
here; the ideal quantum answer 0 passes only with the allowance.

**Shown, not counted** (the reviewer's ruling before the target was computed): the layout is inferred, the
allowance is ours, and the record is the same as that of `photon-antibunching-quantum-dot`.

**Weaknesses.** One number; an inferred apparatus; no distinguishable reference; the measured ratio contains
the source's multi-photon emission (the antibunching eval finds 0.021 behind a single beam splitter), which is
not separated from imperfect overlap.
