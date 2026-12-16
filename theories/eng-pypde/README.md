# eng-pypde: a PDE solver integrating the equations of fluid motion

**What it is.** [py-pde](https://py-pde.readthedocs.io) 0.60.0 (MIT; Zwicker 2020) solves partial
differential equations written as text on regular grids (Cartesian, polar, spherical, cylindrical), with
finite differences and explicit, implicit or adaptive time steppers. It is used in soft-matter physics
(phase separation, active matter, reaction-diffusion) and for teaching. It is not an industrial CFD
code; it is the simplest installable tool that integrates a field equation one writes down, which is
what building a fluid model of anything starts with. [docs/ENGINEERING.md](../../docs/ENGINEERING.md)
says what the heavier installable codes would add.

**What this row is.** Not a theory. The adapter (`modules/acoustics.py`) gives the library the
conservation of mass, momentum and energy for a small disturbance of a fluid at rest, in one dimension:

    d(rho')/dt = -rho0 du/dx
    rho0 du/dt = -dp'/dx,   p' = (dp/drho)_T rho' + (dp/dT)_rho T'
    rho0 cv dT'/dt = -T0 (dp/dT)_rho du/dx

A bump of density is released on a periodic line of 256 points, the library steps the fields with its
Runge-Kutta scheme, and the speed of sound is the speed of the centre of the right-going pressure pulse.
The coefficients of the equation of state come from the request (heat capacities and expansion
coefficient, through Mayer's relation); for air, which the request only names, the adapter assumes an
ideal diatomic gas, as the status quo does.

**Results** (run of 2026-12-16 UTC, no probes):

| eval | eng-pypde | status-quo (thermodynamic identity) |
|---|---|---|
| matter/water-sound-speed (30 cases) | PASS, chi2/dof 0.82 | PASS 0.82, answers equal to all printed figures |
| mechanics/sound-speed-air | PASS, 353.05 m/s (measured 348.1 +- 7.0) | PASS, 353.05 |

**How to read them.** The integration reproduces the identity w^2 = (cp/cv) (dp/drho)_T to rounding.
That is not a coincidence and not a test of nature: central differences on a periodic grid conserve the
first moment of a linear wave exactly, so the pulse centre moves at exactly the speed the equations
imply. What the row shows is where Laplace's correction lives. Delete the third equation (hold the
temperature fixed) and the same run returns Newton's isothermal speed (for air, 14 % below the measured one); the factor
cp/cv is produced by the energy equation during the integration, not typed. It also shows the division
of labour in any fluid model: the solver contributes the dynamics, and everything specific to the
substance (here two coefficients of the equation of state) has to be supplied.

**What it cannot do here.** Nothing else on the board is asked in a form a PDE solver can take without
a model supplied by the adapter. The eval it should answer and does not is matter/bec-vortex-dipole
(a vortex pair in a trapped condensate): that is a two-dimensional Gross-Pitaevskii integration at the
experiment's parameters (Thomas-Fermi radius 9.4 oscillator lengths, healing length 0.11), which this
library can express but would take of the order of an hour on one core with its explicit steppers;
see docs/ENGINEERING.md for the estimate and for which installed code would do it faster.

**Installing.** `uv pip install --python .venv-eng/bin/python --only-binary :all: py-pde`. Another
package had put `mpi4py` into the virtualenv without an MPI library, which makes `import pde` fail; the
module hides `mpi4py` before importing the library. Run:
`./pe run -t eng-pypde -e 'matter/water-sound*' -e 'mechanics/sound*' --no-probes --no-board` (about 40 s).
