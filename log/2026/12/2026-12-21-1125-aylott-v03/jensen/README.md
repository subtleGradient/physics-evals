Source: [[log/2026/12/2026-12-21-1125-aylott-v03/2026-12-21-1125-aylott-v03|Aylott v0.3]]

# Midpoint stability on any integer grid

**Proved.** [Grid.lean](Grid.lean) checks the arithmetic of the
[two-port derivation](../derivation/README.md) for integer masses on any
grid 0 through n. The endpoints are 0 and f(n), with all masses between them.
At each integer midpoint i of x and y, suppose the absolute error in
$2f(i)-f(x)-f(y)$ is at most d mass units. Then

$$|n f(i)-i f(n)|\le n d.$$

For exact midpoints, this forces the linear law on the entire grid.
The proof only needs endpoint comparisons. Choose the other point as
$2i$ or $2i-n$, whichever is in range. The discrepancy at i, doubled,
is within $nd$ of that other discrepancy. Any integer bound above $nd$
therefore drops by at least one unit. This also works for odd n.
In the convention that error is measured against the *average*, use
$d=2\varepsilon$. Testing a finite grid gives no bound between its points.

**Proved conditionally.** The final theorem `complete` takes the two
marginal ratios and an aligned dark cell as hypotheses. It fixes the
remaining conditional odds by cross multiplication, including the
vacuous identity for a column of weight zero. No answer is assigned on a
zero-probability prefix. The geometry, physical assumptions, continuum
extension and floating-point implementation are outside this proof.

Run from the repository root to check the [axiom report](axioms.txt).

```sh
cd theories/aylott
lake env lean ../../log/2026/12/2026-12-21-1125-aylott-v03/jensen/Grid.lean
```
