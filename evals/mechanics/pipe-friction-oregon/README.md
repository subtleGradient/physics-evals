# mechanics/pipe-friction-oregon

**Not counted** (`counts: false`): shown on the board, not summed into any total. The numbers are copied
from a software package, not from the paper, and the error model is ours.

**What is asked.** A fluid flows steadily through a long, smooth, round pipe. Given the Reynolds number,
and told whether the flow was seen to be laminar, intermittent or turbulent, what is the friction factor
(the pressure drop over one diameter of length in units of the dynamic pressure of the mean flow)?

    darcy_friction_factor for each reynolds_number

**Why it is here.** It is the oldest measured curve of fluid dynamics and the one every engineer uses:
it sizes every pipe and pump. It is also the plainest place where the equations of a theory are known and
their consequence is not computable in closed form: the laminar branch is an exact solution of the
Navier-Stokes equations, and the turbulent branch, governed by the same equations, is known only from
experiment, from fits to experiment, and from large numerical simulations.

## Data

Fifty-nine points from Re = 11 to Re = 1 050 000, the "Oregon" measurements in liquid helium and gases
(McKeon, Swanson, Zagarola, Donnelly and Smits, J. Fluid Mech. 511, 41 (2004), as attributed by the
package). They are on this machine only as two lists in the source of the Python package fluids 1.3.1,
and were copied from there by script ([provenance](../../../data/fluids-oregon/PROVENANCE.md)). The paper
is not on this machine and the numbers have not been checked against it.

Three cases, cut by the data alone: the friction factor falls with the Reynolds number up to Re = 2868,
then rises and falls irregularly over seven points (Re = 2903 to 3080), then falls again.

| case | flow | points | Reynolds numbers | friction factor |
|---|---|---|---|---|
| laminar | laminar | 32 | 11 to 2868 | 5.5 to 0.028 |
| intermittent | transition | 7 | 2903 to 3080 | 0.032 to 0.043, not monotonic |
| turbulent | turbulent | 20 | 3264 to 1 050 000 | 0.043 to 0.012 |

The observed state of the flow is an input: whether a pipe flow at Re = 2500 is laminar depends on how
quietly it enters the pipe, and no row is asked to predict that.

## Error model (ours; written before any row was run)

The package prints no uncertainty. In the laminar and the turbulent case the error of every point is the
point-to-point scatter of that group: each interior point is compared with the straight line, in
logarithms, through its two neighbours, the difference is scaled to the variance of a single point, and
the root mean square over the group is taken: 2.1 per cent (laminar), 1.4 per cent (turbulent). In the
intermittent case the friction factor is not a function of the Reynolds number; the error there is the
standard deviation of the logarithms of the seven values, 11 per cent. No theory enters any of these.

## What this eval cannot do

- **It cannot see a smooth systematic offset**, and there is one. The laminar numbers lie above 64/Re: by
  about 3 per cent at Re of a few hundred, 10 per cent near Re = 1200, a quarter at Re = 2868. A pipe in
  which the flow is not yet fully developed at the faster speeds would do this; so would an error of
  transcription. The paper would say which, and it is not here. So a strict FAIL of the laminar solution on
  this eval is a statement about these fifty-nine numbers and **must not be read as a failure of the
  Navier-Stokes equations**. This is the main reason the eval is not counted.
- It has one pipe, one roughness (none) and one geometry.
- The error is estimated from the data it is applied to.

## The finding it is here for

**No row on the board computes turbulent friction from first principles.** The status quo has the
equations and an exact laminar solution, and declines the turbulent branch; the engineering code answers
the turbulent branch with a correlation whose constants were fitted to pipe measurements like these. A
theory of everything that reduces to a viscous fluid inherits the same gap: the friction of water in a pipe
at Re = 10^5 is obtained by measurement or by simulation on a large computer, not by derivation.

## Who is favoured by this eval existing

The engineering correlations (lib-fluids), which were fitted to smooth-pipe data of this kind, possibly to
these very measurements among others; the eval was added knowing roughly how lib-fluids and 64/Re compare
with the numbers (`selected_for`). A direct numerical simulation would be the honest competitor
and is wished for (docs/ENGINEERING_CODES.md).

## Last run (2026-12-15, no probes)

| row | laminar (32 points) | intermittent (7) | turbulent (20) | cell |
|---|---|---|---|---|
| status-quo (Hagen-Poiseuille, 64/Re) | chi2 per point 16; the answer is below the numbers at 30 of 32 points, median 2 standard deviations, 11 at Re = 2868 | declines | declines | FAIL, closeness 45% |
| lib-fluids (64/Re; Colebrook by Clamond's method) | the same answer, the same misfit | chi2 per point 3.0 | chi2 per point 2.8, largest miss 3.4 standard deviations | FAIL, closeness 87% |

Read with "What this eval cannot do": the laminar misfit is the smooth offset described there, identical for
the exact solution and for the handbook, and says nothing against either until the numbers are checked
against the paper. On the turbulent branch the fitted correlation follows the numbers to within 5 per cent (typically 1 to 3),
which is what such correlations claim for themselves; the error used here (1.4 per cent, from scatter) is
tighter than that. No other row answers.
