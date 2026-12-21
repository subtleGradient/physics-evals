Source: [[log/2026/12/2026-12-21-1125-aylott-v03/2026-12-21-1125-aylott-v03|Aylott v0.3]]

# Independent test of the binary chain

[Protocol](protocol.md) committed on the tests branch at `3027381a` before
seeing the candidate. The author received the new cases after the first
freeze. Subsequent tuning on these cases is development work.

**Numerically checked.** [Parent](parent.txt) is `a96bb254`.
[First freeze](first.txt) is the Lean `Aylott/Medium.lean` blob
`76dba5b3eb9e7681a9f4db51da070c29668915a2`. The two versions use identical
[inputs and oracle](challenge.py) and [Lean driver](Probe.lean).
Across 344 ordinary settings the first freeze passes 16 of 16 families,
the parent 4 of 16. The parent explicitly limited its scope to selected
preparations. These failures measure the cost of extending its algorithm.

| Absolute error, 344 ordinary settings | Parent maximum | First freeze maximum |
|---|---:|---:|
| One cell, any order vs exact reference | 0.527 | 3.89e−16 |
| Same cell, range over orders | 0.500 | 3.89e−16 |
| Public chain vs exact reference | 0.476 | 3.89e−16 |
| Broken ends vs independent singles | 0.703 | 3.33e−16 |
| Joint marginal after a remote switch | 0.500 | 5.55e−16 |
| Same tensor up to scale, changed encoding | 0.703 | 3.33e−16 |
| Total probability vs one | 0.500 | 2.22e−16 |

- For W, XXX gives 0.225 → 0.375 for +++. Changing XZZ to XXZ
  gives a shift of −4/45 → 0 in the third plus probability.
- For the Hardy example HH + HV + VH, both public chains give zeros for
  X−Z+, Z+X− and Z−Z−. X−X− changes from 1/4 to the reference 1/12.
- A split of HHH into (H+iV)HH + (H−iV)HH, up to scale, gives a branch
  with a vanishing last force. The parent loses as much as half of the mass.
  The first freeze also handles rotations, a passive spectator, two pairs,
  complex nonorthogonal legs and dense re-encoding.

**Stress failure.** Another 25 settings use (2²⁸+1)HH − 2²⁸ HH + VV. This
is exactly HH + VV. Even the ZZ ports and input coefficients are exactly
representable in binary64. Yet P(++) is 1 for the parent and 0 for the
first freeze, against 1/2 exactly. In the latter, forming Gram entries
pairwise squares the large coefficient before the cancellation. The unit
term disappears. Remote setting changes move a marginal by as much as
0.81. This is a numerical failure of this implementation. It gives no
evidence for a physical signal or a breakdown of the exact identity.

## What changed after disclosure

**Numerically checked.** The [selected traversal](candidate.txt) at `4d8ef752`
passes all 369 settings including the large cancellation. The largest cell error
in any order is 2.22e−16, the largest order range and joint prefix movement are
each 3.33e−16. The largest mass error is 2.22e−16. These are development results
after seeing the stress failure.

- Collecting identical patterns before the first clamp fixes the disclosed case.
  [Rescale a leg or expand the large canceling terms](edges-group-equal.txt)
  and that strategy still fails. A fixed H/V sum first works even on these
  alternative encodings. [Diagonalizing in the analyzer basis](edges-port-frame.txt)
  also works. The selected frame uses H/V throughout preparation, so one can
  ablate its off-diagonal element independently of the port being read.
- Seven of [256 aligned inputs](edges-before.txt) at `0f8f5035` reached a zero
  conditional tensor after a unit probability rounded down. The child received
  a residual of about 1e−16. The [final traversal](edges-after.txt) skips
  exactly zero descendants. All 306 [extra cases](edges.py) pass. No probability
  threshold, angle tolerance or calibration was introduced. Extreme conditioning,
  overflow, underflow and malformed preparations remain outside these checks.
- The [ablation runs](variants.txt) repeat the original suite. Each block tests
  all orders even if the public chain uses only the list order. The early
  dephasing variant still passes all five historical experiments but loses
  nine synthetic families. The force-column ensemble passes every synthetic
  family. The two ensembles remain indistinguishable on these bits.

## What was measured

Each of 369 settings supplies every clamping order separately, the public
chain, and the independent-ends prescription, totaling 3,076 tables. The
oracle contracts Gaussian integers directly. A checked bound keeps
intermediate products and sums within binary64's exact integer range.
Squared moduli use Python integers and normalization uses rational
fractions. The equal norm of each basis's two columns cancels. The Lean
side gets normalized ports and raw weights and legs, transported as bits.
Bit k set means minus at site k, starting with 0. Broken ends are compared
to the product of the exact singles, testing the independent-end assumption.

The prefix column compares all joint cells after summing over the switched
site, for each table type, including each fixed order. The encoding column
compares matched cells of equivalent inputs in every table type. A dash
means there was no earlier companion to compare against. Invalid counts
tables containing nonfinite or out-of-range values. Absolute tolerance
is 1e−9. These are synthetic pure binary tests. Detector records, dynamics,
real data, scoring and mixed preparations are outside this check.

## Replay

From the repository root use a built row for each revision. The driver
itself stays at this path for both tests. A standard Python 3.10+ interpreter
with assertions enabled suffices.

```sh
probe=log/2026/12/2026-12-21-1125-aylott-v03/challenge/challenge.py
(cd theories/aylott && lake build check)
python3 -IB "$probe" theories/aylott --strict
python3 -IB "$(dirname "$probe")/edges.py" theories/aylott
python3 -IB "$probe" /path/to/built/parent/theories/aylott --parent
```

The parent mode expects a W failure with working stretch, GHZ and pair
controls. Default candidate mode rejects any failure on the ordinary
families and reports the stress result. Add `--strict` to reject the
stress failure too.
