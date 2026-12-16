# data/fluids-oregon

**What it is.** Fifty-nine pairs (Reynolds number, Darcy friction factor) for fully developed flow in a
smooth pipe, from laminar flow at Re = 11 through the transition near Re = 3000 to turbulent flow at
Re = 10^6: the "Oregon" measurements made with liquid helium and room-temperature gases.

**Where the numbers come from.** Not from the paper, which is not on this machine. They are the lists
`oregon_Res` and `oregon_fd_smooth` in the source of the Python package fluids 1.3.1
(Caleb Bell, MIT licence; fluids/friction.py, sha256 in the header of the CSV), installed from PyPI. The
package's documentation attributes them to B. J. McKeon, C. J. Swanson, M. V. Zagarola, R. J. Donnelly and
A. J. Smits, "Friction Factors for Smooth Pipe Flow", Journal of Fluid Mechanics 511 (2004) 41-44,
doi:10.1017/S0022112004009796.

**How they were copied.** By machine: `extract.py` reads the two lists out of the package's source
with the Python parser and writes `oregon_smooth_pipe.csv`, the numbers as written there. Nothing was
typed.

**What has not been checked.** Whether the package's author copied the numbers correctly from the paper
(or from its supplementary table, or read them off a figure), and what uncertainties the paper gives. The
package prints none. The eval built on this file says so and is not counted.

**Used by** evals/mechanics/pipe-friction-oregon.
