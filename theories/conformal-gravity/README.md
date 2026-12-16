# conformal-gravity

Mannheim's conformal (Weyl) gravity, on the one class of data its author has fitted most: galactic
rotation curves without dark matter.

## What is claimed

Gravity is described by the square of the Weyl tensor instead of the Einstein-Hilbert action. The
field equations are fourth order. The exact exterior solution of a static point source (Mannheim and
Kazanas 1989) contains the Newtonian potential and a potential that grows linearly with distance.
Because a linear potential does not fall off, the rest of the universe also acts on a galaxy; in
Mannheim's treatment this gives one universal linear term and one universal quadratic term. The
rotation curve of a galaxy is then fixed by its visible matter and three universal constants:

    v^2(R) = v_Newton^2(R) + v_linear^2(R; gamma*) + gamma_0 c^2 R/2 - kappa c^2 R^2 .

Mannheim and O'Brien (2011, 2012) fitted 111 galaxies with these three constants and one
mass-to-light ratio per galaxy.

## What is computed here

`modules/galaxies.py` evaluates that formula on the SPARC inputs: the Newtonian part is the eval's;
the linear part is the closed form for a thin exponential disk (Bessel functions), applied to the
stellar disk and, with a scale length four times larger, to the gas; the bulge is a point. The three
constants are the published ones, declared in the manifest with status `fitted` (by those authors, to
their sample), **typed from memory and not refitted here**.

| eval | verdict | median chi2 per point |
|---|---|---|
| `galaxies/sparc-rotation-curves` (mass-to-light ratio 0.5 for every galaxy) | TENSION | 2.05 |
| `galaxies/sparc-outer-from-inner` (one stellar scale per galaxy fitted to the inner half) | FAIL | 4.5 |

## What is honest to claim

- **This is not the test Mannheim and O'Brien ran.** They fit the stellar mass-to-light ratio of each
  galaxy freely. The first eval fixes it at the SPARC value of 0.5 at 3.6 micron for every theory;
  with that value the model's speeds are low by a median of 15% on the dev split, which is what
  a mass-to-light ratio about 1.4 times higher would remove. The second eval gives the
  model one stellar scale per galaxy, with the same 0.1 dex prior that `mond` is given; the
  outer halves of the curves are then missed more badly than the whole curves were.
- The three constants were fitted to a sample that overlaps SPARC, with other photometry and
  distances. They are therefore neither out of sample nor tuned to this eval.
- The bulge and gas treatments are approximations of this implementation (the cells are flagged
  `approximate`). The closed form for the disk and the constants should be checked against the
  papers before the row is quoted.
- A refit of the three constants on the dev split of the eval would be a fairer test of the
  functional form and has not been done.

## Out of scope, and why

Only rotation curves are implemented. Not implemented, and contested in the literature: the
solar-system limit (the theory's Newtonian limit has been disputed), gravitational lensing by the
linear potential, cluster dynamics, the expansion history (Mannheim's conformal cosmology has a
negative effective gravitational constant and no deceleration epoch; the supernova evals could test
it), primordial nucleosynthesis, and the speed and polarizations of gravitational waves in a
fourth-order theory. `galaxies/sparc-rar-binned` and `galaxies/sparc-btfr` give the theory the
Newtonian acceleration only, which is not enough for a force that depends on the total mass and its
distribution; they are left unanswered.

## References

Cited from memory; none is on this machine.

- P. D. Mannheim and D. Kazanas, Astrophys. J. 342, 635 (1989).
- P. D. Mannheim and J. G. O'Brien, Phys. Rev. Lett. 106, 121101 (2011); Phys. Rev. D 85, 124020 (2012).
- P. D. Mannheim, Prog. Part. Nucl. Phys. 56, 340 (2006).
