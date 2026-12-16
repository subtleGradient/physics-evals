# th-engineering: engineering and simulation libraries as rows (session 3)

Written by the helper context that built `theories/eng-*` and [docs/ENGINEERING.md](../ENGINEERING.md).
That page has the table of rows, the findings and the list of everything tried; this file has the rest:
what is honest to claim, what was not built and why, what a continuum model would need from a fluid
code, the data wished for, and notes for whoever integrates the rows.

## What is committed

Fifteen rows of kind `engineering`, each with `main.py` (restarts under `.venv-eng`), one module,
`theory.yaml` (library, version, licence, `claims`), and a README with its numbers:

`eng-coolprop`, `eng-iapws97`, `eng-thermo-pr`, `eng-astropy`, `eng-camb`, `eng-rebound`, `eng-reboundx`, `eng-pymunk`,
`eng-mujoco`, `eng-qutip`, `eng-pyscf`, `eng-pythia8`, `eng-pypde`, `eng-xraylib`, `eng-radioactivedecay`.

Also `theories/eng-camb/derivations/compare.py` (answer-by-answer comparison of any two rows) and three
scripts under `theories/eng-pypde/derivations/`: `vortex_gpe.py` (a quantized vortex), `sink_sound.py`
(sound in the flow into a sink) and `taylor_green_lbmpy.py` (a check that the lattice-Boltzmann code runs).

## What is honest to claim

- **These rows are not theories and prove nothing about any theory.** A pass by a library that was fitted
  to the same kind of data (CoolProp on a table computed from the same formulation; Pythia at the Z) is
  a check of an implementation. The READMEs say which passes are of that kind.
- **Agreement with the status quo checks the status quo's code, not nature.** REBOUND, QuTiP, py-pde,
  CAMB (late times) and Pythia (the muon asymmetry) reproduce the status quo's answers with other people's
  code. That is worth having: it found one real difference (the acoustic angle, 0.11 %).
- **The failures are the informative part**: Newtonian integrators and game engines on Mercury; PySCF on
  spectroscopic precision; Pythia's tuned coupling; a table that is not the eval's table.
- **Adapters contain physics in four rows, and the manifests say so**: the inverse-square force in
  `eng-pymunk` and `eng-mujoco`; the fluid equations and the equation of state in `eng-pypde`; the
  detector model and the contrast fit in `eng-qutip` (copied from the status quo's row); the basis recipe
  in `eng-pyscf`. In those rows "the library says" means "the library integrates what the adapter
  states".
- **The water requests do not name the fluid.** `eng-coolprop` and `eng-iapws97` assume water because the
  evals' titles say so, and check the assumption against the inputs. A theory answers those evals from
  the inputs for any fluid; the libraries answer for water from the temperature alone. The jitter probe
  should flag them as not responding to most inputs, and that flag is correct.

## What is not honest to claim

- That a library "passes N evals" as if that ranked it against theories. The kind is excluded from
  badges for that reason; it should also stay out of any total of firm passes.
- That `eng-reboundx` passing Mercury is an independent confirmation of general relativity: its force law
  is the post-Newtonian expansion of general relativity.
- That the game engines "get Kepler right": they integrate a force the adapter supplies.
- That the Pythia three-jet cell at 91 GeV is a prediction: its tune was fitted to LEP data at the Z.
- Anything about the vortex-dipole eval: no row answers it; the worked example is one stationary vortex.

## Numbers typed from memory

No measured number was typed into a row. Theoretical or definitional numbers in adapters: the speed of
light and the Julian century (exact by definition); cv = 5/2 R for a diatomic gas (`eng-pypde`, as the
status quo). In READMEs and docs, marked where they occur: the exact non-relativistic energy of helium
(-2.903724 hartree), the Pade value 0.450 of the vortex density at one healing length, the size of the
planetary part of Mercury's perihelion advance (about 530 arcsec per century), and the remark that the
shorter samarium-146 half-life was withdrawn by its authors. References
(authors, journals, years) in the manifests are from memory and were not checked against files on this
machine; the library versions and licences are those in the installed packages' metadata
(read with importlib.metadata on 2026-12-16; CAMB's reads "LGPLv3-arxiv").

## Not built, and why

- **A fluid-code answer to matter/bec-vortex-dipole.** It needs the three-dimensional condensate, or a
  two-dimensional reduction whose error is stated; in two dimensions the single-vortex precession differs
  from the three-dimensional formula the eval's frequency unit is built on (the status quo's module has
  the factor 3 + w_r^2/(5 w_z^2) that a disk does not have). Estimated cost in docs/ENGINEERING.md. The
  status quo's answer there uses an interaction factor b = 1.35 taken from someone's numerical study; a
  direct Gross-Pitaevskii run would replace that number by the field equation, which is the strongest
  case on the board for a simulation row.
- **A compressible flow into a sink with a sonic surface.** PyFR is the right tool among the installed
  ones and was tried: it starts (with the mpich wheel) and imports a mesh, then stops for want of
  `libxsmm.so`, which pip cannot supply. It needs the owner to install libxsmm (and libGLU for gmsh).
- **A lattice-Boltzmann flow round a vortex or sink.** lbmpy runs here and passes a Taylor-Green decay
  test to 0.3 %; no sink or single-vortex case was set up. Lattice Boltzmann is limited to low Mach number,
  so it cannot make a sonic surface.
- **CLASS** as the independent check of CAMB, **LHAPDF**, **Rivet**: no wheels; source builds not attempted.
- **A second, independent reference water**: Cantera's water (not IAPWS-95) has no speed-of-sound method
  for pure fluids in the installed version. (`eng-thermo-pr` is a cubic equation, not a reference.)
- **Lookup rows from PDG masses and NIST ionization energies** (`particle`, `mendeleev`): each would carry
  the scored numbers of an eval; `eng-xraylib` and `eng-radioactivedecay` stand for the type.
- **eng-pythia8 on the three-jet energy sharing, the parton sums, and the R ratio below 10 GeV**: see its README.
  For the parton sums a trial (not committed as a cell) with Pythia's built-in parton distributions
  (NNPDF2.3 LO, its default set 13) gave a quark momentum fraction of 0.544 at 2 GeV against the eval's
  0.593 +- 0.010, and 0.0857 for the anti-down excess against 0.0869 +- 0.0225: a leading-order set of 2013
  held against next-to-next-to-leading-order fits, which is a difference of scheme and order as much as of
  data. It was stopped there when the lead asked for the summary.
- **eng-qutip on the Innsbruck scan; eng-pyscf on excited levels of two-electron ions and on sodium above n = 6.**
- **Probes.** One run with probes was made (2026-12-16 UTC, before the last three rows existed). Flags it
  raised, all expected: `lookup-like` on the four water cells of `eng-coolprop` and `eng-iapws97` (they
  ignore most inputs); `insensitive` on `eng-pyscf` (it ignores the nuclear mass and radius) and on
  `eng-rebound`'s two zero answers; `rough-response` on the two Pythia counting cells (the seed is fixed
  from the energy, so a jittered energy gets a different random sample) and on the Mercury cells of
  `eng-pymunk` and `eng-mujoco` (numerical noise of a thousandth of an arcsecond round zero).

## What a classical continuum model would have to say, and which code would check it

A model that treats space or matter as a fluid makes three kinds of statement, and only the first is
testable with formulas.

1. *Kinematics of waves on a given flow* (rays, delays, frequency shifts): ordinary differential
   equations; the existing rows `fluid3d-sink` and `fluid3d-river` are of this kind. No CFD needed.
2. *That the flow exists and is stable*: that a sink or a vortex of the assumed profile solves the
   fluid equations with a stated equation of state and survives perturbation. This needs a compressible
   solver (PyFR; or Clawpack, Athena++ if the owner installs them) for a classical fluid and a
   Gross-Pitaevskii solver for a superfluid. The worked example shows the superfluid case is within reach
   of installed tools for one vortex in two dimensions.
3. *The force law between defects and what they radiate*: how two vortices or sinks move under each
   other's flow, whether that reproduces inverse-square attraction, the perihelion advance, orbital
   decay. This is the decisive one and the expensive one: three-dimensional, long, and sensitive to
   compressibility. The vortex-dipole eval is the only measured instance on the board (and the measured
   force between two vortices there is *not* the uniform-fluid one: that is the b = 1.35 against 2).
   A model that claims gravity from sinks should be asked to produce the Moon test and Mercury from a
   simulation of two sinks, the way `eng-rebound` produces them from two point masses.

## Data and software the owner could supply

- **Ephemeris kernels** (JPL DE440 or DE421, a few tens of MB): with REBOUND or skyfield they give the
  planetary part of Mercury's perihelion advance (about 530 arcsec per century, recalled from memory), so that the eval could ask for
  the whole observed advance instead of the residual, and N-body rows would have real work to do.
- **A Fortran compiler and MPI, or conda**: opens Clawpack, Dedalus, CLASS, FEniCS, OpenFOAM.
- **Measured sound speeds of water and steam** (raw laboratory data, not the IAPWS fit), so that the
  water evals become counted and CoolProp, IF97 and the status quo are judged against nature rather
  than against one another.
- **Measured single-vortex precession frequencies** (Freilich et al. 2010, the numbers and errors), so
  that the vortex-dipole eval no longer divides a measurement by a calculation.
- **A measured Hubble-diagram-independent H0 likelihood** is already there (the ladder); what would help
  the CAMB row is the **Planck CMB power spectra** (binned TT, TE, EE with covariance): an eval on the
  acoustic peaks is where a Boltzmann code does work no closed formula can.
- **LEP event-shape and jet-rate tables at several y_cut values with their correction level stated**:
  Pythia can be compared at hadron level directly, and the three-jet energy-sharing eval could be counted.
- **Game-engine-relevant measurements**: a measured pendulum, a measured collision (coefficient of
  restitution), a measured rolling or sliding body. The engines were asked about planets only because
  the board has no eval in their own domain.

## Notes for integration

- `.venv-eng/` is git-ignored and is 3.7 GB; it must exist for the rows to answer. Without it every cell
  of these rows is OUT OF SCOPE with the reason "library not installed".
- Run time without probes: under a minute each, except `eng-pypde` (about 40 s) and `eng-pythia8`
  (about 70 s); `eng-pyscf` about a minute with one thread. With many threads PySCF is far slower on
  a loaded machine; the harness sets OMP_NUM_THREADS=1, keep it.
- `eng-camb` carries copies of the status quo's Omega_m and H0. If the status quo is refitted, copy the
  new values or the comparison stops being like for like.
- `eng-astropy`, `eng-camb`, `eng-qutip`, `eng-rebound`, `eng-pymunk`, `eng-mujoco`, `eng-pypde`
  declare `same_physics_as` (status-quo or newton); `eng-reboundx` declares general-relativity.
