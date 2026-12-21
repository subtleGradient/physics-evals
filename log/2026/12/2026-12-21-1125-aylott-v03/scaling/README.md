Source: [[log/2026/12/2026-12-21-1125-aylott-v03/2026-12-21-1125-aylott-v03|Aylott v0.3]]

# Time to produce one full GHZ table

[Native benchmark](Scan.lean) · [Replay](measure.py) · [Before dark-child guard](final.txt) · [First trial](first-trial.txt)

**Observed on the selected code.** The [repeat after the dark-child guard](guarded.txt)
uses `4d8ef752`. Four legs took 393.451 → 9.986 µs (39.40×) and six legs
48,128.4 → 41.375 µs (1,163.23×). The new ten-leg run took 775.719 µs.
The largest absolute error across sizes on this candidate was 1.22e−15.
The earlier runs below document the numerical design choice.

## Before the dark-child guard

**Observed.** The parent `a96bb254` enumerates n! orders. Both v0.3
trials compute one order. At six legs the time fell from 50.55 ms to
43.15 µs for the final algorithm `0f8f5035`. The advantage narrowed
to 39× for the four-leg case. These factors only apply to this full
joint calculation. They do not predict whole-row speedups.

| Legs | Parent µs | First trial µs | Final µs | Parent / final |
|---:|---:|---:|---:|---:|
| 2 | 6.299 | 2.464 | 2.096 | 3.00× |
| 3 | 45.393 | 5.895 | 4.802 | 9.45× |
| 4 | 378.826 | 13.163 | 9.607 | 39.43× |
| 5 | 3875.126 | 28.521 | 20.436 | 189.62× |
| 6 | 50548.842 | 58.725 | 43.150 | 1171.47× |
| 8 | — | 247.406 | 186.098 | — |
| 10 | — | 994.203 | 832.375 | — |
| 12 | — | 3994.514 | 3704.431 | — |
| 14 | — | 16302.666 | 15313.604 | — |
| 16 | — | 66465.750 | 66539.125 | — |

The parent stops at six legs to bound the cost of factorial enumeration.
The largest absolute cell or total error was 1.42e−14 on the parent,
6.88e−15 on the first trial and 1.22e−15 on the final version. The first
trial fails the separate [cancellation stress](../challenge/README.md).

**Storage tradeoff, by code inspection.** Each trial takes r product
patterns and outputs 2ⁿ probabilities. In `a53296ef` the depth-first
traversal retains O(nr) pattern data and weights beside that output.
At each node it forms pairwise overlaps across the still-free legs,
giving O(r² 2ⁿ) total arithmetic for a full tree. In `0f8f5035` the
coupling is first summed into 2ⁿ complex coefficients. This costs
O(r 2ⁿ) work before the recursive contractions, which process a total
of O(2ⁿ) coefficients at each of n levels. Auxiliary space is now
exponential. At 16 legs the dense initial coupling alone contains 65,536
complex numbers, or 1 MiB of scalar payload before allocation overhead.
Peak resident memory was not measured. On this two-pattern input, the
final version was faster at six legs and essentially tied by 16.

**Timing variation.** An [earlier final run](interrupted.txt) included
a 23-second per-call outlier in one six-leg parent block during a host
clock jump. The table uses a complete repeat, preserving all seven
blocks including a 763 µs six-leg candidate block. The two runs gave
six-leg median ratios of 1137× and 1171×. The first trial column is
from a separate run, so small differences are inconclusive.

## Measurement and checks

Each binary uses its revision's Lean compiler pin, Lake file, manifest
and `Aylott/Medium.lean` in a separate temporary directory. The timed
region starts after preparation and port construction, immediately
before `chain`. A non-inlined Lean function receives the finished array
and takes the second monotonic timestamp. Compilation, Python, process
startup, port construction and validation are outside that interval.
Timer and call overhead are included. Each process warms up once and
checks that table too.

There are seven blocks per size and revision. In each block the two
binaries see identical angle lists at matched sizes. The order of
binaries reverses on alternate blocks. Each observation is the mean
duration per call in a block. The summary takes the median of those seven
observations, then divides parent by candidate at matching sizes. All
seven observations in microseconds and the number of timed calls per
block are in the raw files. Timings vary with hardware and concurrent
load. The process was neither CPU-pinned nor isolated from other jobs.

**Numerically checked.** The input is an equal all-H and all-V
superposition with equatorial port pairs. Angles change between calls.
Their sum stays in [0.8, 1.6] radians, so both parity classes have
positive mass and there is no shortcut through dark branches.
After stopping the clock, the driver checks every output cell against
the independent parity formula $(1+(-1)^{m}\cos(\sum_k \phi_k))/2^n$
where m is the number of minus signs. It rejects a wrong table size,
a nonfinite, zero or unit cell, or an absolute cell or normalization
error above 1e−9. The `worst_err` column includes both cell and total
errors. This one family tests computation at matched accuracy. It
does not test independent orders or other encodings. See the
[adversarial tests](../challenge/README.md) for those checks.

## Replay

Run from the repository root with Git history, Python 3.10+ and the
pinned Lean toolchain. No benchmark data, row protocol, board or live
build cache is needed.

```sh
python3 -IB log/2026/12/2026-12-21-1125-aylott-v03/scaling/measure.py 4d8ef752
python3 -IB log/2026/12/2026-12-21-1125-aylott-v03/scaling/measure.py 0f8f5035
python3 -IB log/2026/12/2026-12-21-1125-aylott-v03/scaling/measure.py a53296ef
```
