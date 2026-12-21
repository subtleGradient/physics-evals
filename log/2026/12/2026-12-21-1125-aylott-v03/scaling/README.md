Source: [[log/2026/12/2026-12-21-1125-aylott-v03/2026-12-21-1125-aylott-v03|Aylott v0.3]]

# Time to produce one full GHZ table

[Native benchmark](Scan.lean) · [Replay](measure.py) · [Raw timings](first-trial.txt)

**Observed first trial.** The v0.2.1 parent enumerates n! orders. The
first v0.3 trial computes a single order. At six legs the median time
fell from 47.92 ms to 58.73 µs, a factor of 816 on this input. The
candidate still produces all 2ⁿ cells. From eight through 16 legs its
time grows by about four for each two additional legs. No extrapolation
to the whole row or a different class of state follows.

| Legs | Parent µs | First trial µs | Speedup |
|---:|---:|---:|---:|
| 2 | 6.18 | 2.46 | 2.51× |
| 3 | 42.02 | 5.90 | 7.13× |
| 4 | 367.67 | 13.16 | 27.93× |
| 5 | 3810.53 | 28.52 | 133.60× |
| 6 | 47919.65 | 58.73 | 816.00× |
| 8 | — | 247.41 | — |
| 10 | — | 994.20 | — |
| 12 | — | 3994.51 | — |
| 14 | — | 16302.67 | — |
| 16 | — | 66465.75 | — |

The parent stops at six legs to bound the cost of factorial enumeration.
The largest absolute cell or total error was 1.42e−14 on the parent
and 6.88e−15 on the first trial. The latter fails the separate numerical
cancellation stress in the [challenge](../challenge/README.md).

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
python3 -IB log/2026/12/2026-12-21-1125-aylott-v03/scaling/measure.py a53296ef
```
