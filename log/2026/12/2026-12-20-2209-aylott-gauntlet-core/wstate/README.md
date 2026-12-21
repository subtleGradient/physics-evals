# A2 · Frozen chain on the three-term W preparation

**Failed.** The [predeclared A2 threshold](../../2026-12-20-2207-aylott-invalidator-gauntlet.md)
was a single cell off by more than 10⁻⁹. At 932f4ffe, 26 of 64 mixed W cells miss.
The largest error is 0.15. All 64 GHZ controls pass. This bounds the extension of
the pattern algorithm beyond complementary junctions. The contestant has no W
adapter, so this is an internal failure, separate from its scored results.

**Assumed.** Supply one unit-normalized pattern each for VHH, HVH and HHV with
equal positive amplitudes. Use Z = H/V, X = (H±V)/√2. H and X+ are plus.
All settings, signs and orders count. No losses, noise or free parameters.

**Numerically checked.** [WState.lean](WState.lean) calls the actual
`chainOrder` six times, then `chain`. It compares to a direct coherent sum of the
three projections, squaring only in the independent reference. [Every cell](output.txt)
has the minimum and maximum over orders, the mixed law and the reference. Bit k
of a cell index is 1 for minus at lab k (A=0, B=1, C=2). Assertions check the
unrounded tables for normalization, bounds and the witnesses below. The script
succeeds when it *reproduces the failure*.

**Why it fails.** In XXX every order starts with two fair signs. Pattern shares
still give 1/2 for the second X+ even after the first X+. The last anchor for
two plus signs is proportional to 2H+V, so its X+ arc has mass 9/10.
The result is 9/40 in **every** order. Projection gives (3/√24)² = 3/8.
Changing the order weights cannot rescue this cell.

**The more serious failure.** Fix A=X and C=Z. Switch B from Z to X.
The entire sample at C changes, without conditioning on either remote result.

| Setting | C reads H when last | C reads H otherwise | Mixed | Reference |
|---|---:|---:|---:|---:|
| XZZ | 2/3 | 2/3 | 2/3 | 2/3 |
| XXZ | 2/5 | 2/3 | 26/45 | 2/3 |

In XXZ with C last, the two X signs coincide half the time. Matching signs
give H with probability 4/5, opposite signs with probability zero. C is last
in two orders out of six. Hence the change is 4/45, or 8.89 percentage points.
This is signalling in the **attempted extension**, not a laboratory observation.

**Where to look.** After the first X+, the remaining pair has coefficient
matrix proportional to [[1,1],[1,0]]. The two rows overlap. Pattern weights
discard their cross term, but the last force adds them coherently. Rebuilding
principal axes from the conditional coupling would be a new rule in the
implementation. Test it separately and charge it. This test does not show
that every conceivable C5 rule fails.

Run from the repository root.

```sh
cd theories/aylott
lake build
lake env lean --run ../../log/2026/12/2026-12-20-2209-aylott-gauntlet-core/wstate/WState.lean
```
