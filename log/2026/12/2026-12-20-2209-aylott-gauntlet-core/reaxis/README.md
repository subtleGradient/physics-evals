# A2 follow-up · Recompute principal axes after each clamp

**Decision before running.** Keep the [failed frozen test](../wstate/README.md).
Change only what counts as a principal frame for an end while others remain free.
Use the contracted coupling's two local principal directions, retaining the
overlap of different patterns on every remaining leg. Keep the energy shares,
the Lambert arc, the force at the last end and all orders. Count the new choice
as one additional rule. Reject this candidate on any cell error above 10⁻⁹,
normalization error or order disagreement above 10⁻⁹. Require the original
algorithm to fail again on W. Check every X/Z setting plus deterministic complex
settings, the GHZ control, a pair, a weighted junction and a generic dense state.
No fits, losses or postselection. This is a separate Python research candidate.

## What changed

After fixing a port, build the two-by-two Gram matrix of the remaining coupling
viewed from the next end. For active pattern weights $w_r$, directions $x_{rj}$
and remaining sites $R$ excluding the current end $k$, it is

$$
G_k=\sum_{r,s}w_r\overline{w_s}\,x_{rk}x_{sk}^\dagger
       \prod_{j\in R}\langle x_{sj},x_{rj}\rangle .
$$

Choose one eigenvector with probability proportional to its eigenvalue and
integrate its Lambert arc. Equivalently sum the two weighted arc masses.
When every pair of patterns differs orthogonally on at least one remaining
site, all cross terms vanish. With normalized pattern legs this recovers the
old mixture for strings in principal form and complementary junctions.
For W after X+, the next matrix is proportional to [[2,1],[1,1]], so X+
now has probability 5/6. The last arc still gives 9/10. Multiplication gives
(1/2)(5/6)(9/10) = 3/8.

**Analytical check.** Let M flatten the remaining pure coupling at k. Then
$G_k=MM^\dagger$. By the Lambert arc identity, a normalized port e is selected
with probability $e^\dagger G_k e/\mathrm{tr}(G_k)$, the ratio of squared
norms after and before contraction. These ratios telescope in **any** order.
The final normalized force gives the last ratio. A zero-mass branch is skipped.
This is the ordinary pure-state projection law, including for complex ports.
Consequently one order suffices in exact arithmetic for the new rule. The
candidate still runs every order to test the assertion. A general density
operator, losses, physical selection of the axes and stability near a vanishing
force are outside this argument.

**Price.** One added rule for choosing axes from all remaining legs, no fitted
numbers. For r stored patterns and m free legs the direct Gram calculation
uses O(m r²) work per node and a two-by-two eigensolve. It avoids a dense
tensor when r is small. Arbitrary states can require exponentially many
patterns. The full output still has 2ⁿ cells. The identity supplies no new
empirical distinction from quantum theory and no equation of motion. Whether
the extra rule follows physically from the original elastic picture remains open.

## Reproduction

[Code](principal.py) imports the existing v0.2 Python arc primitives and chain.
Run from the repository root with NumPy installed.

```sh
.venv/bin/python -IB log/2026/12/2026-12-20-2209-aylott-gauntlet-core/reaxis/principal.py
```

**Numerically checked.** [Output](results.txt) includes every order, summarized
by the maximum single-order error, range across orders and mixed error. All
80 setting tuples across seven encodings passed with the revised frame.
Largest individual cell error 4.45 × 10⁻¹⁶ or less. Removing the new step restores
the W error of 0.15. The weighted three-term fixture was added after the
independent challenger suggested it. The four-term parity fixture also came
from the challenger. The dense complex example and four complex settings per
encoding use seeds 22091 and 22092.

Splitting H on the first leg of the HHH pattern into its two X components
leaves GHZ unchanged as a tensor. This intentionally violates the original
canonical pattern restriction. On the first run the old Python code divided by
zero in the last force and failed normalization. The rerun traps that error
and reports all three affected settings explicitly. The remaining maxima
in that row cover only the nine defined settings. The revised algorithm
has no undefined settings. Hence the frozen failure remains on record.
