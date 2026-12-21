Source: [[log/2026/12/2026-12-21-1125-aylott-v03/2026-12-21-1125-aylott-v03|Aylott v0.3]]

# What can a detector tell us after it reports a sign?

**Conditional result.** In a broad class of extensions of the binary law, a perfect
sign accompanied by a pulse, time stamp or other record carries exactly as much
information about the last force as the sign alone. This makes a proposed experiment
more specific. To distinguish the two surviving ensembles by such a record, at least
one of the assumptions below must fail.

## Assumed

- Fix A's analyzer and a local event D, for instance a pulse above threshold in a
  particular time bin. Count every trial and keep the true sign. D may describe a
  missing pulse. Use the [ideal binary law](README.md) on arbitrary normalized
  pure triples A, B, C with independently adjustable orthonormal ports.
- Given B and C's **binary** outcomes and the settings, the probability of A+ and D
  is a fixed function of A's unnormalized last force F alone. It is the same across
  preparations and histories. Arbitrary dependence on the complex components and
  the strength of F is allowed. Marginalize any other remote records.
- Extend K to the local record. The same joint table applies when A or B goes
  last. The joint distribution of A's sign, D and C's sign is blind to B's setting.
  This last requirement concerns a joint marginal. Checking each bit separately
  misses it.

## Proved on paper

In A's port basis write $F=(x,y)$. Define
$q(F)=\|F\|^2 P(A+,D\mid F)$ for nonzero F and $q(0)=0$.
The binary law gives $0\le q(F)\le |x|^2$. The factor is the probability of
the chosen B,C prefix. This argument uses the derived binary law.

Take any two columns F,G with $\|F\|^2+\|G\|^2\le1$. Put them in the C+ slice
of the preparation, indexed by B's two ports. Fill C− with the remaining norm.
Then $q(F)+q(G)$ is the all-trial probability of A+, D, C+. Rotating B's
orthonormal ports mixes the columns by an arbitrary unitary and leaves this sum
unchanged. The extra leg lets us use **any** total norm up to one.

1. A phase change on one column leaves q unchanged. For fixed F in the unit
   ball, set $h(t)=q(\sqrt t F)$. Mixing the parallel columns $\sqrt s F,\sqrt t F$
   into $\sqrt{s+t} F,0$ gives $h(s+t)=h(s)+h(t)$ for $s+t\le1$. Nonnegativity
   makes h monotone. Rational subdivision and squeezing give $h(t)=t h(1)$.
   Thus $q(\lambda F)=|\lambda|^2 q(F)$ within the ball.
2. Extend q to all vectors by $q(F)=q(cF)/c^2$ for any sufficiently small
   positive c. The scaling law makes the definition independent of c and
   preserves the bound. Mixing equal-weight sums and differences at small
   common scale now yields
   $q(F+G)+q(F-G)=2q(F)+2q(G)$ everywhere.
3. Set $a_j=q((x,jy))$ for any integer j. Since $q((0,y))=0$, the sequence
   satisfies $a_{j+1}+a_{j-1}=2a_j$. Its first difference is constant.
   The bound $0\le a_j\le |x|^2$ forces that difference to vanish. Hence
   $q((x,y))=q((x,0))=|x|^2 q((1,0))$.

Dividing by the A+ mass where it is positive gives
$P(D\mid A+,F)=q((1,0))$. Repeat for A−. This constrains the whole conditional
distribution, including correlations among pulse and timing bins, since D was arbitrary.
The constants may depend on the local analyzer, sign, instrument and event.
The argument does not forbid all analog records. It does not constrain a general
history-dependent detector, a detector that erases the sign, or all cross-lab
correlations between extra records. It does not identify a unique instrument.

## A direct failure test

**Predicted for a hypothetical coupling.** Keep C fixed in an aligned product
state. Take the real stretch $a=\cos(\pi/8), b=\sin(\pi/8)$, A horizontal,
B horizontal or diagonal. Suppose A when last reveals the true sign and whether
its Lambert offset satisfies $|\sin\delta|<1/\sqrt2$. For the Lambert density
$\sin\delta$ is uniform on [−1,1]. Put $r=1/\sqrt2$.

| All trials, A last | A+ | High | A+ and high |
|---|---:|---:|---:|
| B horizontal | (1+r)/2 | r | r(1+r)/2 |
| B diagonal | (1+r)/2 | r | r |

In the first case only the horizontal branch passes. In the second, the driven
directions are ±π/8 in director angle, so both pass regions contain the high interval.
The joint event moves by $(\sqrt2-1)/4$, about **10.36 percentage points**.
This excludes that extension under the assumed consistency. It is a synthetic
prediction for the A-last conditional prescription, distinct from the old
[equal-order example](../../2026-12-20-2207-aylott-r01/readout/README.md).
No laboratory signal has been observed here. A null result can occur in many
instruments. A different sign-conditioned pulse distribution between two models
could still reflect different assumed instruments.
