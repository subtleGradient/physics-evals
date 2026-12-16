# lib-fluids: the engineer's friction factor

**What the code is.** [fluids](https://github.com/CalebBell/fluids) 1.3.1 (Caleb Bell), the fluid-dynamics
component of the Chemical Engineering Design Library: the correlations of the handbooks as Python
functions (pipe friction, fittings and valves, pumps, flow meters, packed beds, two-phase flow, drag, the
standard atmosphere). Pure Python, installed from PyPI. Its sibling ht (heat transfer) is installed too
and has no eval to answer.

**Who uses it.** Chemical and mechanical engineers sizing pipes, pumps and relief valves; it is the free
counterpart of the correlations inside commercial process simulators.

**What it is asked.** mechanics/pipe-friction-oregon (shown, not counted): the Darcy friction factor of a
smooth pipe against Reynolds number, told whether the flow was laminar, intermittent or turbulent.
modules/pipes.py calls friction_laminar where the flow is laminar and the package's default
friction_factor elsewhere (Clamond's solution of the Colebrook equation; for a smooth pipe this is the
Prandtl-von Karman law, whose constants were fitted to pipe measurements). The adapter contains no formula.

**Last run (no probes, 2026-12-15).** FAIL, closeness 87%. Laminar, 32 points: chi2 per point 16, the
same as the exact solution 64/Re, because it is the same answer; the numbers lie above it by a smooth
offset that the eval's README discusses and cannot explain. Intermittent, 7 points: chi2 per point 3.0.
Turbulent, 20 points from Re = 3264 to 10^6: chi2 per point 2.8, largest miss 3.4 standard deviations, with
an error of 1.4 per cent estimated from scatter; the correlation follows the numbers to within 5 per cent, typically 1 to 3.
Had the adapter ignored the observed state of the flow and called the default function everywhere, the
three laminar points between Re = 2040 and 2868 would have been given turbulent friction, 40 to 57 per
cent too high: the package switches at 2040, and this flow stayed laminar to 2900.

**What the row shows.** The turbulent branch of the oldest curve in fluid dynamics is answered, on this
board, only by a fit. The status quo has the equations (theories/status-quo answers the laminar branch
with the exact solution and declines the rest); nobody here has a derivation or runs the simulation. The
data themselves are shipped inside this package, which is how the eval came to exist.

**What it cannot do.** Derive anything: every turbulent number in it is a correlation of experiments. It
could answer sphere drag, orifice meters, two-phase pressure drop and the standard atmosphere if measured
data for them were on the machine (docs/ENGINEERING_CODES.md).

**What it costs.** libraries: [fluids]: 2.1 million bits of description length, nearly all Python source.

**Who is favoured.** This row, by the eval: correlations of this kind were fitted to smooth-pipe data, and
the data were taken from the package. Said in the eval's README.
