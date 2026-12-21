Source: [[log/2026/12/2026-12-20-2209-aylott-gauntlet-core/2026-12-20-2209-aylott-gauntlet-core|Gauntlet core]]

# A circular analyzer fixes the last-end law

**Proved conditionally on paper.** A common binary law with blind prefixes fixes
every driven probability, including its dependence on force magnitude. A
half-circle sign model then fixes Lambert's density. For the pure couplings in
the row, this also fixes the earlier observable odds. The microscopic mechanism
that produces them remains open. This argument uses no fitted curve or prior
probability assignment to coupling energy.

## Assumed

1. Use nonzero pure couplings of unit norm and arbitrary orthonormal port pairs.
   For the key step it suffices to admit all normalized real two-by-two coupling
   matrices and circular analyzers. Rows index A's outcomes, columns B's.
   The force at the last site is the **unnormalized** coherent contraction of
   the other selected ports. Its two component magnitudes in the last basis
   are the magnitudes of the corresponding two entries in the new basis.
2. The last site chooses its first port with probability $R(x,y)$ given those
   two magnitudes. Each lab can have its own function. It is the same across
   preparations, port choices, histories and spectator systems.
   $R(x,y)+R(y,x)=1$ and $R(x,0)=1$ for $x>0$. This assumes port exchange,
   blindness to the individual component phases, and perfect alignment.
   Magnitude dependence is allowed. Only $0<x^2+y^2\le1$ is needed.
3. Every trial has outcomes. For each choice of last site, the orders used
   give the **same normalized joint table**, and the other outcomes' joint
   distribution is unchanged by changing that last setting. These are two
   parts of the consistency requirement. No first-end rule is specified.
   All conditional statements below concern positive conditioning mass.

## Proof with two ends

**The circular test.** Define
$f_A(t)=R_A(\sqrt{t/2},\sqrt{(1-t)/2})$ for $0\le t\le1$.
If the top row of a real coupling has squared length $t$, turn B's analyzer to
$(H\pm iV)/\sqrt2$. In each column the two magnitudes are now exactly the
arguments of $f_A(t)$, since $|u\pm iv|^2=u^2+v^2$ for real $u,v$.
Putting A last gives this probability on either positive column, hence on
average. Putting B last carries the A marginal back to the original setting.
So the top row has probability $f_A(t)$. By exchange the same statement holds
for B and its column weights with its own function $f_B$.

**The midpoint test.** For arbitrary $s,t\in[0,1]$, use the real matrix

$$
M=\frac1{\sqrt2}
\begin{pmatrix}\sqrt s & \sqrt t \\ \sqrt{1-s} & \sqrt{1-t}\end{pmatrix}.
$$

B's columns have equal length, hence each has probability $f_B(1/2)=1/2$.
Reading A last in these columns and comparing with its marginal gives

$$
f_A((s+t)/2)=(f_A(s)+f_A(t))/2.
$$

Alignment and exchange give the endpoints 0 and 1. For $d(t)=f_A(t)-t$,
taking one endpoint at a time gives $d(t/2)=d((1+t)/2)=d(t)/2$.
These two half intervals cover the domain, so $\sup |d|\le\sup|d|/2$.
Probabilities are bounded. Thus $f_A(t)=t$ everywhere. Repeat for B.
This uses no smoothness, positivity in the interior or Fourier expansion.

**All force strengths.** Given $x,y\ge0$ with $0<x^2+y^2\le1$, try

$$
M=\begin{pmatrix}x & 0 \\ y & \sqrt{1-x^2-y^2}\end{pmatrix}.
$$

The top row has probability $x^2$. Its entire mass goes to the top left
by alignment when B is last. This also holds for an empty row.
The first column has probability $x^2+y^2$. Putting A last therefore fixes

$$R_A(x,y)=x^2/(x^2+y^2).$$

Transpose to get B's response. The proof used only real input matrices
and one change of basis at a time. The dependence on component magnitudes
transfers the result to complex forces. Each lab must admit these tests or
share its response with one that does. A model that makes its response depend
on the number of ends owes a new argument for extra ends.

## What follows for the row

**Driven density.** On a great circle let $\gamma\in[0,\pi]$ be the doubled
angle from the force to the port. The normalized component magnitudes are
$\cos(\gamma/2),\sin(\gamma/2)$. Assume that at fixed force a single
offset density $\rho$ on $[-\pi/2,\pi/2]$ is used for every analyzer angle,
and the sign is that of $\cos(\delta-\gamma)$. The result implies

$$
\int_{\gamma-\pi/2}^{\pi/2}\rho(\delta)\,d\delta
=\cos^2(\gamma/2).
$$

Differentiating almost everywhere gives $\rho(\delta)=\cos\delta/2$.
A full physical model must still justify this sign representation and the
universal force response. A port-dependent density would defeat this inversion.

**Earlier odds.** Apply the [finite-cube proof](../../2026-12-20-2209-aylott-gauntlet-core/consistency/README.md)
using the response just established. All cells are fixed to squared contraction
magnitudes. For a positive prefix flatten the remaining tensor at the next
site into $D$ and write $G=DD^\dagger$. Summing completions in an orthonormal
product basis gives port probability $e^\dagger G e/\mathrm{tr}(G)$.
On a principal port this is its eigenvalue share. The spectral decomposition
therefore realizes every port's law by a weighted pair of Lambert arcs.
Coincident eigenvalues give fair odds in every basis. The eigenvector draw
is **one realization**. The columns of $D$, selected by squared length and
read by a Lambert arc about the normalized column, give the same binary odds
even when the columns are nonorthogonal. Neither prescription specifies a
detector's whole local record or a field equation.

## What breaks

- **Drop perfect alignment.** Use joint weights $|U|^2+c$ in every product
  basis for fixed $c>0$, normalized by $1+2^n c$. Prefix blindness follows
  from orthonormal completeness. Every order can use the same table and
  $R(x,y)=(x^2+c)/(x^2+y^2+2c)$, extended by a fair bit for zero force.
  This rival allows positive mass on dark prefixes. If zero force is separately
  forbidden there, restrict the witness to full-rank pairs where zero force
  never occurs.
- **Drop prefix blindness.** Joint weights $|U|^4$ give every order the same
  table with an aligned universal response. For the midpoint matrix with
  $s=1,t=1/2$, the top row has probability $5/6$ in the original basis and
  $9/10$ after the circular turn. The difference is $1/15$.
- **Restrict the preparations.** The earlier [one-stretch argument](../../2026-12-20-2206-aylott-one-stretch/2026-12-20-2206-aylott-one-stretch.md)
  needs only mixed singles on one unequal pair. It assumes a fixed driven
  density as force strength varies. Here each laboratory may use a different
  response and force strength may matter, but the same response must work
  across the test family. The two results pay for different premises.

## Real-port alternative with a separable spectator

**Proved under the same assumptions with real ports only** for the real
response. To use this route for complex couplings requires the magnitude
universality premise across both domains.

Let $a=1/\sqrt2$, $b=a/\sqrt2$. Prepare a real pair with each row of length
$a$, tensored with a unit spectator. Read the spectator either aligned or in
an unbiased basis. With the spectator last its outcomes have probabilities
$(1,0)$ or $(1/2,1/2)$. Establish this first in a real pair basis where no cell
is dark (avoid finitely many forbidden directions one site at a time), then
carry those probabilities to all pair settings by prefix blindness.
Condition on a positive spectator result. The remaining table obeys pair
consistency because each joint prefix including the spectator is blind to
the last setting. The two rows now have force length $d=a$ or $b$.

Rotate B's ports to bisect the two equal-length rows. Each column then has
equal magnitudes. For parallel rows choose a generic basis to avoid a zero
column. Thus A is fair and remains so at the original setting. Write
$p_d(x)=R_B(x,\sqrt{d^2-x^2})$. For any first-column magnitudes $x,y\le d$
with at least one positive, agreement gives

$$
p_d(x)=R_A(x,y)\big(p_d(x)+p_d(y)\big).
$$

This equality also holds when the column has no mass. Set $y=b$ and compare
the two scales. As $p_a(b)=1/2$ and $p_b(b)=1$, elimination gives
$p_a(x)=p_b(x)/2$ for $x\le b$. Now use **the same pair** with the two
spectator settings. The pair's top left probability is independent of that
choice. Both unbiased outcomes give the same conditional top left mass
because they have the same magnitude scale. Therefore
$f(t)=p_a(a\sqrt t)=p_b(b\sqrt t)$. Together these identities give
$f(t/2)=f(t)/2$. Port exchange gives $f(1-t)=1-f(t)$. The bounded argument
above gives $f(t)=t$. The column equation fixes $R_A$ for $x,y\le a$ and
exchange of labs fixes $R_B$ there.

To reach larger forces use a normalized product pair. A unit local force $u$
gives the same marginal as $u/\sqrt2$ by varying the remote analyzer from
aligned to unbiased. Remote outcome weights follow by placing the remote
site last, initially with generic local ports to avoid dark cells. Hence
the unit responses are known at both ends. Choose remote overlap $c>a$.
Its probability is now known to be $c^2$. In the other branch the local
force length $\sqrt{1-c^2}$ is already covered. The unchanged marginal thus
fixes the response at $cu$ for $a<c<1$. This covers all accessible strengths.

**Scope.** Analytical work on parent `a96bb254`. The circular shortcut
came from the independent proof reviewer. No claim of novelty, data read,
scored feedback, new fit or change to the contestant. The identities describe
ideal all-trial binary probabilities. Finite tests cannot establish universality.

## A quantitative check

**Proved.** If each of the two endpoint midpoint identities has absolute error
at most $\epsilon$ uniformly and alignment is exact, then
$\sup_t|f(t)-t|\le 2\epsilon$. The same half-interval covering gives
$D\le D/2+\epsilon$ for the supremum $D$. This requires a uniform bound over
all inputs. A finite collection of samples cannot supply it. It controls
the response at the tested length scale, independently of errors in the
separate transfer to other strengths.

[Midpoint.lean](Midpoint.lean) checks the one-step bound improvement for
arbitrary rational functions on rational arguments, in the sense of any
map $\mathbb Q\to\mathbb Q$. It assumes the two endpoint inequalities on
the residual and a uniform bound. The real supremum, physical construction
and inversion of the density are outside the Lean proof.

```sh
cd theories/aylott
lake env lean ../../log/2026/12/2026-12-21-1125-aylott-v03/derivation/Midpoint.lean
```

Lean 4.35.0 reports only `propext`, `Classical.choice` and `Quot.sound`.
