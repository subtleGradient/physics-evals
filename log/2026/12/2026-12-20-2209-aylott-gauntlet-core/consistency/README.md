# Which joint law can every clamping order share?

**Conditional result.** For a fixed finite pure coupling, the last-end rule already
determines the entire joint law if orders agree and each prefix is blind to the
setting of the last site. This works for any number of legs. The result explains
why the [new principal frame](../reaxis/README.md) works. It also limits what the
algorithm can discover while retaining those requirements.

## Assumptions

1. The preparation is a fixed nonzero multilinear coupling T of n two-component
   phasors. Components can be complex. The same T is used in all orders and settings.
   Each site can choose any orthonormal pair of ports. All trials count.
2. For each choice of last site, take an order ending there. Those normalized tables
   agree cell by cell. The joint probability of the preceding n−1 port outcomes
   is unchanged when only the last analyzer rotates. The earlier algorithm need
   not be specified. This is stronger than requiring fair individual bits.
3. At a positive-mass prefix the last site uses the coherent contraction force F
   of all preceding ports, as in C2. Its outcome comes from integrating C4's
   Lambert arc, with the phasor great-circle angle. This assumes the driven law.
   No principal-axis law for earlier sites is assumed.

These are conditional statements about the pure, ideal experiment. The frozen
rule averages all orders, which does not imply premise 2. Its W extension fails
that premise. Even the proposed replacement assumes a measuring prescription
for the earlier ends.

## Proof for exact probabilities

**First choose a reference basis without dark cells.** Choose analyzers in turn.
Each nonzero partial contraction gives a nonzero map from the next two-component
port to a residual tensor. Its kernel excludes at most one ray in that two-dimensional
port space. Avoid the finitely many excluded rays and their orthogonal complements
over the prefixes already constructed. Both choices of the next outcome now
leave nonzero contractions. Repeat until all reference amplitudes are nonzero.

**Move around the reference cube.** Write Q(x) for the squared modulus of the full
contraction at outcome x divided by the squared norm of T. Completeness gives
total mass one. Two neighboring cells x,y differ on exactly one site. Put that
site last. Its plus arc has mass $(1+\cos\gamma)/2$ where $\gamma$ is the
angle between its force and its port on the phase sphere. Expanding the two
Bloch vectors gives $|e^\dagger F|^2/\|F\|^2$. The other port gets the
complementary mass. Therefore the candidate P satisfies

$$P(x)Q(y)=P(y)Q(x).$$

If the prefix has zero probability the equality is automatic. The law P is
common to the different orders, so we can do this on every edge of one cube.
All Q cells are positive. The ratio P/Q is constant along any path of sign flips,
and every cell can be reached. Normalization fixes that constant at one.

**Replace one analyzer at a time.** Suppose equality is known at the current settings.
Put the site about to change last. At any fixed prefix its two old cells sum to
$\|F\|^2/\|T\|^2$. This mass is unchanged in P by prefix blindness and
unchanged in Q by orthonormal completeness. If it vanishes both new cells vanish.
Otherwise the last arc gives exactly the new Q split. Do this for each site
until reaching the requested basis. No continuity assumption on the earlier
probabilities is needed, even for bases with zeros.

**Existence.** The conditional frame algorithm satisfies these hypotheses in exact
arithmetic by telescoping its norm ratios. This fixes observable conditional odds
on positive prefixes. It leaves the microscopic realization and the reason that
physical orders should agree open. Removing factorial enumeration is legitimate
for that candidate's exact pure law. It would change the frozen W result.

## Why earlier singles are insufficient

Consider two ideal Bell pairs, each $(HH+VV)/\sqrt2$. Use Q in all settings except
ZZZZ. There, assign probabilities $(t,1/2-t,1/2-t,t)$ to HHHH, HHVV, VVHH, VVVV,
zero elsewhere, with $0<t<1/2$ and $t\ne1/4$. Use this same table in every order.
Every bit stays fair. Every last-port conditional at a positive prefix is still
the correct deterministic one, since the partner fixes the missing bit.
Yet moving only the last basis changes the probability of the HHH prefix from t
back to 1/4. The altered law violates the joint prefix requirement.

## Formal boundary

[Consistency.lean](Consistency.lean) proves the arbitrary-length binary cube
argument and transfer of a single prefix in common integer mass units, including
a zero total. It assumes the cross-products, equal normalization and full support
of the reference table. It does not formalize real or complex geometry, the arc
identity, basis construction or floating-point execution. [Axiom report](axioms.txt).
An independent review checked the analytical steps and supplied the four-leg
counterexample. No empirical fit or new contestant code.

```sh
cd theories/aylott
lake env lean ../../log/2026/12/2026-12-20-2209-aylott-gauntlet-core/consistency/Consistency.lean
```
