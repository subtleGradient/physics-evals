# quantum/leggett-inequality — nonlocal realism of Leggett's kind (Gröblacher et al. 2007; shown, not counted)

**What is asked.** Photon pairs from a source characterised by its visibility in three polarization bases are
measured along directions on the Poincaré sphere: Alice along a₁ or a₂, Bob along b₁, b₂ or b₃ = a₂, with a₁, b₁ in
one plane, a₂, b₂ in a plane orthogonal to it, and the angle φ between the members of each pair. The number
asked is S = |E(a₁,b₁) + E(a₂,b₃)| + |E(a₂,b₂) + E(a₂,b₃)|.

Leggett's class of theories keeps realism, gives up locality, and still requires each photon to have a definite
polarization with Malus' law for its local averages. It is bounded by S ≤ 4 − (4/π)|sin(φ/2)|. Quantum mechanics
gives 2(1 + cos φ) for the singlet.

**What a theory must supply.** The correlation of two outcomes for directions anywhere on the sphere (not only in
one plane, as in a CHSH test). Local realism as such is *not* bounded by this number (its three correlations
share no loop of settings), so `local-hidden-variables` is out of scope here; the same data exclude it through a
CHSH value of 2.178 ± 0.0199.

## Data

One printed number at φ = 20°: S = 3.8521 ± 0.0227 (the preprint's corrigendum moved the angle from 18.8° to 20°).
Bound at 20°: 3.779. Visibilities 99.0 ± 1.2 %, 99.2 ± 1.6 %, 98.9 ± 1.7 %. Typed with pages in
`data/quantum-foundations/bell_tests.yaml`, block `groeblacher2007`; our reading of the inequality is checked
there against the paper's printed 3.792 and 3.893 at 18.8°.

## Error model (fixed before any theory was run)

The printed counting error, 0.0227, as in the paper's own comparison. The visibilities are known less well than
S (their mean to 0.9 %, which is 0.034 on a quantum prediction), and that is **not** added: the theory under
test is the bound, which does not use them, and adding it would turn the paper's 3.2σ into 1.8σ for a reason
that has nothing to do with the bound. The quantum answer is therefore compared as if the mean visibility were
exact; it lies 0.5σ from the measurement, and would lie 1.2σ away with visibility 1, so no verdict hinges on
this choice. (In `bell-chsh` and `ghz-mermin` the characterisation's uncertainty is added, because there the
verdict of the theories that use it would otherwise be overstated.)

This is the opposite of what is done in `ghz-mermin`, and the independent reviewer of this session pointed out
that each choice happens to favour quantum mechanics. So both treatments are reported, the eval is **not
counted**, and the reader can take either.

## What the theories score, under both treatments

| theory | answer | printed error, 0.0227 (scored) | with the visibility's uncertainty, 0.041 |
|---|---|---|---|
| status-quo, quantum-theory (pilot-wave, superdeterminism borrow it) | 3.842 | PASS, 0.5σ | PASS, 0.3σ |
| leggett-nonlocal-realism | 3.779 (the bound) | TENSION, 3.2σ (p = 0.0013) | PASS, 1.8σ (p = 0.07) |
| local-hidden-variables | out of scope | | |

So: the one printed number is 3.2 counting standard deviations above Leggett's bound, as the paper says, and
that is all it is. Whether it "excludes" the class depends on whether one takes the comparison with a bound
to need the source's characterisation. A blind guess in the prior range would also escape a FAIL a few per
cent of the time on a single number.

## Who is favoured, and known weaknesses

- Quantum mechanics; the author knew the answers (`selected_for`).
- **One number, 3.2σ.** That is a tension, not a refutation, by the rule used everywhere in this repository. The
  paper's figure shows the violation from 4° to 36°, but prints no other values.
- **Rotational averaging is assumed, not measured** (one pair of settings per plane), and detection and locality
  loopholes are open. Later experiments removed the averaging assumption and enlarged the violation; they are
  not in the uploads.
- The class tested is a particular one. De Broglie–Bohm theory is nonlocal and realistic, is not in the class,
  and passes.
