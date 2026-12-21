Source: [[log/2026/12/2026-12-20-2207-aylott-invalidator-gauntlet|2026-12-20-2207-aylott-invalidator-gauntlet]]

# Aylott gauntlet · The W failure and the price of fixing it

**Decision.** Retain the current binary mechanism for its supported strings and
complementary junctions. Freeze the W failure as a regression case. Keep the
conditional principal-frame algorithm as a separate candidate until its physical
origin is explained. No new benchmark pass is claimed.

## One switch moves a distant bit

Prepare the three-term W input. Alice reads X. Charlie reads Z and keeps
every trial. Bob chooses Z or X. Nothing in Charlie's procedure changes.

| Bob | Frozen P(Charlie H) | Direct projection | Recomputed axes |
|---|---:|---:|---:|
| Z | 66.67% | 66.67% | 66.67% |
| X | 57.78% | 66.67% | 66.67% |

The frozen extension lets Charlie infer Bob's choice from his own sample.
This is a model calculation. No physical signal was observed. The [W run](wstate/README.md)
also has a cell where every order gives the same wrong answer. With XXX,
P(+++) is 9/40 in all six orders against 3/8 from projection. No reweighting
of those six orders can fix it.

## Status against the frozen criteria

Each attack used 932f4ffe, the commit containing the criteria, within the
one-hour or 20-proposal cap. Deterministic sweeps of one algorithm are one
proposal. No new external dataset was used. The named branches remain reachable.

| Attack and commit | Decision | Evidence |
|---|---|---|
| [A1 · timelike](timelike/README.md) b7116e2c | Survives for distinct ends | Earlier bit changed by less than 8 × 10⁻¹⁶ across four 37 × 37 sweeps. Sequential interventions on one end remain undefined. |
| [A2 · W](wstate/README.md) ccc82e19 | Frozen extension fails | 26/64 mixed cells exceed 10⁻⁹. All 64 complementary GHZ controls agree. |
| [Independent challenge](challenge/README.md) af05536b | Confirms a family boundary | Three initially unique H/V axes still fail. One switch changes the third single by −2/45. Equivalent tensor encodings can give different answers. |
| [A5 · detector](../2026-12-20-2207-aylott-r01/readout/README.md) 4e9119d7 | Faithful joint drive readout fails | On a stretch the bit and threshold together leak 2.09 percentage points. No instrument coupling was established. |
| [B4 · spin 2](spin2/README.md) a035c1f7 | Linear displacement strain fails. Bare row undecided | Its transverse-traceless projection vanishes. The benchmark cannot reject a tensor mixture solely because a breathing mode exists. The row lacks a gravitational field equation. |

## What the repair buys

After the first clamp, two residual patterns may overlap. The frozen C5 pattern
shares discard the overlap even though the final force retains it. A [separate
candidate](reaxis/README.md), 53db114a, recomputes principal axes from the
remaining coupling after every clamp. All 80 tested setting tuples pass.
The rule adds a two-by-two eigensolve and pairwise pattern overlaps, with no new
fits. Its probabilities telescope to ordinary pure-state projection. That is a
check of consistency. It gives no new empirical distinction.

**A stronger result.** The [order-consistency argument](consistency/README.md),
e3297bcd, explains the apparent inevitability. Suppose each choice of last site
can give the same joint law and its setting cannot change the whole earlier
record. The coherent final force and Lambert arc then fix the law at all sites,
for any finite pure tensor. Lean verifies the binary cube and single-prefix
algebra in integer mass units. The geometry and probabilistic interpretation
are on paper. This also explains when a single clamping order can replace n!
enumeration. Doing that on the frozen W chain would change its predictions.

## Accounting and next test

The [round-one comparison](../2026-12-20-2207-aylott-r01/2026-12-20-2207-aylott-r01.md) supplies the full common baseline
vector for A1, A2, challenge, A5 and B4. For each frozen attack the harness
measures 0 explicit FAIL, 1 neither, 0.0562 mean closeness deficit, 2 knob bits,
75,938 description bits, fit rank 9 with the Innsbruck ceiling, 2 flagged cells
and 6 named postulates. Internal failures above are outside that score.
The repair is charged one extra rule for this research comparison. A tensor
detector or a margin instrument would need its own additional coupling.
No standalone description length, benchmark runtime, fit rank or protected
empirical score exists for those research alternatives.

**Next falsifier.** Derive the changing principal frame from the same local
mechanics that supplies the final force. Require the two encodings in the
independent challenge to agree without inserting a projection probability
or selecting a frame by state name. If that is impossible, retain the
conditional frame as a simulation of pure-state statistics. Then test a
second clamp on the same end with an explicit release law. A3, A4, the
full A6 scaling measurement and the other field attacks remain open.

## Replay

From the repository root with Lean 4.35 and the project Python environment,
run the command below. Omit `--bootstrap` for a faster run. The expected
failures are asserted, so losing the counterexamples also fails the replay.
The script builds Lean locally and reads the historical scan and polarization
data. It does not call the harness, touch the board or read the protected scan.

```sh
bash log/2026/12/2026-12-20-2209-aylott-gauntlet-core/replay.sh --bootstrap
```
