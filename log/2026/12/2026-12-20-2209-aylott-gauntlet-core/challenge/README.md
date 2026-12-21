# Challenge · a third binary single moves

Source: [[2026-12-20-2207-aylott-invalidator-gauntlet]]. Independent challenge branch
`aylott/r02/challenge`, parent `932f4ffeb026856156ee951ad537bc387d9eeaef`.
No kill threshold assigned. Nine deterministic synthetic checks, no fit, data, harness, or change
to the row. The parent baseline vector applies unchanged. These are internal numerical checks.

**Finding.** The frozen chain fails as a general recipe for C2 product patterns. Under the
narrow reading that only singular strings and complementary junctions are supplied, these
counterexamples are outside the family. The current board cells remain untouched.

**Numerically checked.** Use the three-end state (2 HHH + VVH + HVV)/√6.
Every pair of terms differs at two sites, so all three initial single-end matrices are diagonal.
Their H,V shares are (5,1), (4,2), (5,1) divided by 6. Each basis is unique up to phases and
permutation. Keep B at X and C at Z. Switch A from Z to X. X reads (H ± V)/√2 and Z reads H,V.

| XXZ | P(+++) | P(C+) |
|---|---:|---:|
| ABC, BAC | 9/40 | 7/10 |
| Other four orders and Born | 3/8 | 5/6 |
| Uniform mixture | 13/40 | 71/90 |

At ZXZ every order gives P(C+) = 5/6. The mixed binary single shifts by −2/45 with no filtering
or analog record. A separate four-term state (add VHV and renormalize) shifts it by +4/91.

**Why changing the odds cannot fix it.** With C last, each X read on H or V is fair for *all*
odds. Thus each AB pair has mass 1/4. C's driven vector is proportional to (2 + ab, b) for
signs a,b, giving H probabilities 9/10 or 1/2. No drive is zero. With C first and C+,
the residual string is 2 HH + VV. Its X,X equal-sign probability is 9/10, whereas
the C-last table gives (9/40 + 9/40)/(7/10) = 9/14. No C-first odds reproduce that conditional.
The missing operation is to find the principal axes of the *remaining coherent coupling*
after a clamp, instead of retaining pattern axes and updating only weights. A dynamic
decomposition would change the frozen algorithm and needs its own derivation and price.

**Minimality and controls.** With one product term or two locally orthogonal patterns, every
early read's pattern sum equals the squared norm ratio after contraction. Another free leg
keeps the residual terms orthogonal. Those ratios telescope through the final driven read.
This covers two-end singular strings and complementary GHZ. Two H/V words which agree on a
leg factor that leg out. Thus three terms suffice and are minimal for a connected three-leg
H/V example. If one treats a spectator as part of the junction, even (2 HH + VV) ⊗ H changes
the pair's XX double-plus rate from 9/20 to 23/60. Factorizing that source avoids this case.

**Representation check.** The same normalized tensor has compact X-basis words +++, ---
and expanded Z-basis words HHH, VVH, HVV, VHV, all equal within each representation.
At X,T,Z with T+ = (3H + 4V)/5 the first gives P(+++) = 49/200 in every order.
The second gives 1/8 with C last and 41/200 mixed. This tests representation dependence.
The compact form meets the complementary-axes condition.

**Replay from root.** `Challenge.lean` calls the original `chainOrder` and `chain`.
`check.py` checks every cell against independent integer projections, plus normalization
and averaging, using 1e-12 for agreement and 1e-9 for discrepancies. Results use 0=A, 1=B, 2=C.

```sh
(cd theories/aylott && lake build)
d=log/2026/12/2026-12-20-2209-aylott-gauntlet-core/challenge
.venv/bin/python "$d/check.py" | diff - "$d/results.txt"
```
