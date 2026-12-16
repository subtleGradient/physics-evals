# Engineering libraries on the board

The board was built for theories. This page is about the other half of "implementation-agnostic": the
same evals answered by **off-the-shelf software that professionals use**, through the same JSON
interface. Each such row is a directory `theories/eng-<name>/` of kind `engineering`:

- it is **not a theory**: an installed library behind an adapter of 30 to 200 lines;
- it runs **outside the sandbox** (it has to load the library), and every cell carries the flag `library`;
- what the library knows (fitted equations of state, tuned generators, tables of constants) is **opaque to
  the harness and not charged**; the description length on the board is the adapter's only;
- it **cannot win a badge** and is drawn after the parts of the status quo;
- its manifest names the library, version and licence, and says for each observable whether the answer
  is computed from a model the library implements (`postulated`, with whose model), rests on numbers the
  library's authors fitted (`fitted`, with what they fitted to), or is read from a table (`lookup`).

What the rows are for:

1. **Checking the status quo's implementation.** A cosmology code or a quantum-optics toolbox given the
   same model must give the same numbers. Where it does not, that is a finding about
   `theories/status-quo`, not about nature.
2. **Calibrating the evals from the other side.** A Newtonian N-body code and two game engines fail
   Mercury exactly as the historical row `newton` does; a table that is not the eval's own table fails a
   metrology eval; a tuned generator carries a "wrong" coupling constant. The board ranks them correctly.
3. **Showing what a professional tool is and is not.** Most of these libraries are fits and tables with
   excellent interpolation. They answer "what is measured?" for the substances and ranges they were
   fitted to and nothing else. A theory on this board is asked to do the opposite.

## How the libraries were installed

    uv venv .venv-eng --python 3.12            # at the root of the repository; git-ignored (3.7 GB)
    uv pip install --python .venv-eng/bin/python --only-binary :all: <package>
    uv pip install --python .venv-eng/bin/python reboundx     # the one source build (C, about a minute)

The machine reaches PyPI, npm and crates.io and nothing else, so only what ships as a wheel (or builds
from a source distribution with gcc; there is no Fortran compiler) could be tried. Installed on
2026-12-16 UTC. Each row's `main.py` is started by the harness with the system Python and restarts itself
under `.venv-eng/bin/python`; without the virtualenv every question is declined with the reason
"library not installed". Develop with `./pe run -t eng-<name> -e '<pack>/*' --no-probes --no-board`.

## Rows on the board

Verdicts from runs of 2026-12-16 UTC without probes; chi2 per degree of freedom in brackets. "=" means
the answers equal the status quo's (or the named row's) to the figures printed.

| row | library (version, licence) | who uses it | what it answers here |
|---|---|---|---|
| `eng-iapws97` | iapws 1.5.5 (IAPWS-IF97), GPL-3 | steam-turbine and power-plant engineering (the industrial steam tables) | water sound speed PASS (0.08; the liquid is 0.05 to 0.19 % above IAPWS-95), Clausius-Clapeyron slope PASS (1.15) |
| `eng-coolprop` | CoolProp 8.1.0, MIT | refrigeration, power-cycle and process engineers (the free counterpart of NIST REFPROP) | water sound speed PASS (0.00003: the eval's table is the same IAPWS-95 formulation), Clausius-Clapeyron slope PASS (0.92), sound in air PASS (0.53) |
| `eng-thermo-pr` | thermo 0.6.1 (Peng-Robinson equation of state), MIT | process simulation: refineries, gas plants | asked about water on purpose, outside its range: sound speed **FAIL** (3777 m/s in the liquid at 290 K against 1472), vapour-pressure slope **FAIL** (16 % low at 278 K); within 0.5 % in steam |
| `eng-astropy` | astropy 8.0.3, BSD | observational astronomy | the library's `Planck18` cosmology: supernovae, BAO shape, chronometers, T(z) PASS; distance ladder **FAIL 5.1 sigma** (status quo: 3.9); black body PASS (lookup of constants); light deflection by the Sun PASS (0.79) and annual aberration PASS (1.14) from ERFA, the IAU SOFA routines under astropy |
| `eng-camb` | CAMB 2.0.5, LGPL-3 + citation clause | CMB and large-scale-structure analyses (Planck) | the status quo's two fitted numbers through the field's Boltzmann code: late-time cells = status quo (5e-5); BAO absolute PASS (0.82); acoustic angle **TENSION 3.8 sigma** where the status quo restates (2.8 of it is the 0.06 eV neutrino CAMB adds by default; like for like the two codes differ by 0.7 sigma) |
| `eng-rebound` | REBOUND 5.2.2, GPL-3 | planetary dynamics research | Kepler's third law PASS (0.73), Moon test PASS, no extra acceleration PASS, Mercury **FAIL** (0.0 arcsec); all = `newton` |
| `eng-reboundx` | REBOUNDx 5.1.0, GPL-3 (built from source) | the same, when relativity or tides matter | Mercury PASS, 42.9808 arcsec per century by integration (general relativity's formula: 42.9807); the double pulsar's periastron advance by integrating two comparable masses at first post-Newtonian order, 16.8959 deg/yr (formula 16.8970, measured 16.8993 +- 0.018; the delay cases declined, so the cell is partial) |
| `eng-pymunk` | Pymunk 7.4.0 (Chipmunk2D), MIT | 2D games, teaching | third law PASS, Moon test PASS (1.7 % low at 60 frames per second), Mercury **FAIL**; the integrator's own artefact is -24 arcsec per century at 16 000 steps per orbit |
| `eng-mujoco` | MuJoCo 4.1.0, Apache-2.0 | robotics, reinforcement learning | third law PASS, Moon test PASS, Mercury **FAIL** (+0.0003 arcsec) |
| `eng-qutip` | QuTiP 5.3.1, BSD | quantum optics, superconducting-qubit and ion-trap laboratories | four of the five quantum evals, = status quo; the Innsbruck scan declined |
| `eng-pyscf` | PySCF 2.15.1, Apache-2.0 | quantum chemistry, materials | ionization energies of H to C5+, He, Li+ to C4+: within 0.001 to 0.05 eV, **FAIL** on all three evals (clamped nucleus, finite basis, no QED); sodium's term values from the empty orbitals of Na+ (3s 4.947 eV against 5.139; 4f to 7 parts in 10 000), **FAIL**, n up to 6 only |
| `eng-pythia8` | Pythia 8.317, GPL-2+ | every collider experiment | three-jet fraction by event generation PASS marginal (2.24), muon-pair asymmetry PASS (1.69), total cross section PASS (1.40, low at the LHC), R ratio above 10 GeV (partial; 0.90 where answered), Z-pole asymmetry PASS (a setting), strong coupling **FAIL** (its tuned 0.130) |
| `eng-pypde` | py-pde 0.60.0, MIT | soft-matter and pattern-formation research, teaching | sound speed of water and of air by integrating the fluid equations: PASS, = status quo |
| `eng-radioactivedecay` | radioactivedecay 0.6.1 (ICRP-107 decay data), MIT | radiation protection, nuclear engineering | alpha half-lives **FAIL** (a table: 55 of 100 nuclides, 46 of them within 1 % of the eval's ENSDF values; samarium-146 differs by 52 %, platinum-190 by 31 %) |
| `eng-xraylib` | xraylib 4.3.0, BSD | synchrotron beamlines, X-ray fluorescence analysis | K-alpha lines **FAIL** at closeness 94 % (a table good to about 1 eV against metrology); Compton edge PASS and Compton's 1923 wavelength shift PASS (the library's kinematics, = status quo); the Compton cross-section table declined (ends below 1 MeV) |

Each row's README has the numbers, what the library got right and wrong, and why.

## Findings

- **The status quo's acoustic angle is 0.11 % off the field's own code.** With the status quo's
  Omega_m = 0.295 and H0 = 68.85, CAMB gives 100 theta* = 1.04227 (1.04139 with massless neutrinos);
  Planck measured 1.04110 +- 0.00031. The status quo's H0 was fitted to this angle through its own
  approximate early-universe calculation, so its cell passes by construction (flag `restated`) and it
  states a 0.1 % uncertainty. The 3.8 of Planck's sigma by which CAMB misses with the same two numbers are
  not all the size of that approximation, and the split must be kept (reviewer audit-rows-b): 2.8 sigma is
  the one neutrino of 0.06 eV that CAMB adds by default and the status quo's model does not have (1.04227
  against 1.04139); like for like (massless neutrinos, the status quo's model) CAMB and the status quo
  differ by 0.02 % = 0.7 sigma (1.04139 against 1.04117), inside the 0.1 % the status quo states; the
  last 0.2 sigma is the status quo's own residual against Planck. In H0 at fixed Omega_m: 68.85 becomes
  68.81 like for like and 68.69 with the neutrino. So eng-camb is the same model as the status quo
  except for that neutrino, and on this cell the exception is most of the difference. Late-time
  distances agree to 5 parts in 100 000.
- **The Hubble tension is larger than the status quo's cell shows.** With Planck's own parameters
  (`eng-astropy`) the distance ladder is off by 5.1 sigma; the status quo reads 3.9 because its H0 is a
  compromise fitted with the ladder among the data.
- **The status quo's formulas for orbits, Bell correlations and sound are confirmed by codes that do not
  contain them**: an N-body integrator, a quantum-optics toolbox, a PDE stepper.
- **Game and robotics engines contain no gravitation.** With an inverse-square force added by the user,
  their integrators give Kepler's third law and the Moon test, and for Mercury either nothing (in the
  limit of small steps) or a large artefact: nearly three turns per century backwards at 60 Euler steps
  per orbit in a 2D game engine; a quarter turn per century forwards in MuJoCo when a user force is
  held fixed across a Runge-Kutta step.
- **A tuned code's internal constants are not measurements.** Pythia's strong coupling is 0.130 at the Z
  mass (the evals' cases at the Z have 0.116 to 0.122) because a leading-order shower absorbs missing
  orders into it. It fails the running-coupling eval and describes jets well.
- **Three professional descriptions of water are ranked correctly**: the reference formulation (CoolProp)
  reproduces the eval's table, the industrial steam tables are 0.05 to 0.19 % off in the liquid and pass,
  and a generic cubic equation of state (Peng-Robinson) is wrong by a factor of two in the liquid and fails.
- **A table passes a metrology eval only if it is the same table.** xraylib's K-alpha energies differ
  from the NIST values of the eval by a median 0.36 eV; phosphorus by 3.5 eV.
- **Precision atomic evals are beyond a quantum-chemistry code** for reasons that are all known
  (nuclear motion, basis, QED); the same is true of the status quo's own atomic rows at a smaller size.

## What was tried

| package | result | note |
|---|---|---|
| CoolProp, iapws, astropy (with pyerfa), camb, rebound, pymunk, mujoco, qutip, pyscf, pythia8mc, py-pde, xraylib | installed, **row built** | the two implementations of IAPWS-95 (CoolProp, iapws) agree to 9 figures on the speed of sound, the two of IF97 to 15 |
| reboundx | built from source, **row built** | needs REBOUND's shared object on the loader path (set in its `main.py`) |
| galpy, pynbody | installed, no row | galactic dynamics; the galaxy evals give the baryonic rotation curve as an input, so the library would add nothing to Newton's quadrature sum |
| thermo | installed, **row built** | its Peng-Robinson equation of state, asked about water |
| cantera, chemicals, fluids | installed, no row | combustion thermochemistry and chemical-engineering correlations; Cantera's water (not IAPWS-95) has no speed-of-sound method for a pure fluid in this version; its air would be a second, independent answer to the sound-in-air eval |
| radioactivedecay | installed, **row built** | a table (ICRP-107), declared lookup |
| xraydb, periodictable, mendeleev, particle | installed, no row | tables (Elam X-ray data, NIST ionization energies, PDG masses); each would be a `lookup` row that carries the eval's own numbers |
| fastjet, vector, uproot, pylhe, pyhepmc, hepunits | installed, no row | collider analysis tools; Pythia's own clustering was enough for the one jet eval |
| skyfield, jplephem | installed, unusable | need ephemeris files from JPL, which this machine cannot reach |
| ase, openmm, MDAnalysis, lammps | installed, no row | molecular dynamics; no eval on the board asks for a property of a simulated liquid or solid |
| lbmpy, pystencils, pylbm, XLB, fipy, scikit-fem, fluidsim, pyfr, taichi, warp-lang, jax, brax, dm_control, pyccl | installed, no row | see the next section for the fluid codes; pyccl (cosmology, LSST) would duplicate eng-camb |
| pyclaw, libxsmm, pychrono | wrong packages | the PyPI name `pyclaw` is an unrelated program (the real PyClaw is part of `clawpack`); `libxsmm` on PyPI is an empty placeholder; `pychrono` on PyPI is a timing utility, not Project Chrono (the multibody engine, distributed through conda) |
| mpich, gmsh | installed | for PyFR; mpich works, gmsh needs the system library libGLU |
| pybullet, box2d-py | no wheel for Python 3.12 | the two best-known game engines with Python bindings; Pymunk and MuJoCo stand in |
| lhapdf | no wheel | parton distributions; the grids are in ~/Uploads/09 but the library must be built with its C++ toolchain |
| classy (CLASS), clawpack, dedalus, shenfun, phiflow, rapier, meep, nbodykit, pyne | no usable wheel | CLASS is the second Boltzmann code and would be the independent check of CAMB |
| hoomd, openmc, fenics-dolfinx | not on PyPI | conda or system packages only |
| OpenFOAM | not installable | the PyPI name `openfoam` is a placeholder; the real code is a system package |
| Pythia 8.318 and Rivet 4.1.5 from ~/Uploads/13 | not built | the wheel of 8.317 was enough; Rivet would give the experiments' own analysis routines for the jet evals and needs a long C++ build with HepMC, YODA and FastJet |

## Fluid dynamics: what is installable and what it could do

The owner wants to build fluid models of physics. The questions such a model raises are of three kinds,
and they need different codes.

| task | what it needs | installed code that can do it | state |
|---|---|---|---|
| small disturbances of a fluid at rest or in a given steady flow (sound speed, dispersion, rays bent or dragged by a flow) | linear hyperbolic system, smooth fields | **py-pde** (finite differences, any equations written as text) | done: sound speed (`eng-pypde`, on the board) and a pulse climbing out of a sink flow (below) |
| a superfluid with quantized vortices (Gross-Pitaevskii equation) | complex field, 2D or 3D, long integration, ideally split-step spectral | **py-pde** (explicit Runge-Kutta; slow but correct), **taichi** or **warp** or **jax** (write a split-step solver in about 40 lines, compiled), **fluidsim** (pseudo-spectral, other equations built in) | one stationary vortex done (below); the vortex-dipole eval not attempted |
| weakly compressible viscous flow at low Mach number (a vortex, a slow sink, flow past a body) | lattice Boltzmann | **lbmpy** + **pystencils** (Erlangen; generates C kernels, needs gcc: present), **pylbm**, **XLB** (JAX) | lbmpy runs and is right on a standard test: the kinetic energy of a Taylor-Green vortex array after 400 steps is 0.5243 of its start against 0.5259 from exp(-4 nu k^2 t) (`theories/eng-pypde/derivations/taylor_green_lbmpy.py`, 7 s); pylbm and XLB not run |
| compressible flow with a sonic surface or shocks (a sink with a horizon, a transonic vortex) | shock-capturing finite volume or high-order flux reconstruction | **PyFR** (Imperial College; Euler and Navier-Stokes on unstructured meshes, used in aerospace research) | tried, does not run here: it starts once the `mpich` wheel supplies an MPI library and it imports a hand-written Gmsh mesh of a periodic box, but its CPU backend then needs the C library `libxsmm.so`, which has no wheel (the PyPI package of that name is an empty placeholder) and whose source this machine cannot reach; the `gmsh` wheel itself needs `libGLU`, a system library that is absent |
| steady potential or diffusion problems | finite volume or finite elements, implicit | **FiPy** (NIST), **scikit-fem** | installed, not run |
| the standard tools: OpenFOAM, Clawpack, Dedalus, FEniCS, SU2, Athena++ | | none: no wheel, or not on PyPI | would need the owner to install system packages or a Fortran compiler (and libxsmm for PyFR) |

**What a classical continuum model has to get from such a code.** Sound rays in a steady flow follow the
geodesics of an "acoustic metric", so a sink or a vortex deflects and delays sound as a mass deflects and
delays light; that is the idea behind the rows `fluid3d-sink` and `fluid3d-river`. For stationary flows
this is ordinary differential equations and needs no CFD. A fluid code is needed where the model must
*produce* its flow rather than assume it: (1) is the assumed steady flow a solution of the fluid
equations with a stated equation of state, and is it stable; (2) what does a finite-wavelength wave do
where rays fail (scattering by a vortex core, a horizon); (3) how do two defects (vortices, sinks) move
under each other's flow, which is the model's "force law"; (4) what does the medium radiate when they
accelerate. Only (3) has an eval on the board today: matter/bec-vortex-dipole.

### Worked example: the flow round a quantized vortex

`theories/eng-pypde/derivations/vortex_gpe.py` relaxes the two-dimensional Gross-Pitaevskii equation in
imaginary time with py-pde, from a condensate with the phase of one vortex imprinted, on a 96 x 96 grid of
24 healing lengths with reflecting walls (20 s on one core). What comes out, in units of the healing
length xi = hbar / sqrt(m g n0) and the bulk density n0:

| quantity | simulated | expected |
|---|---|---|
| circulation round circles of radius 2, 4, 6, 8 xi, in units of 2 pi hbar/m | 0.9974, 0.9995, 0.9998, 0.9998 | 1 exactly (quantization) |
| density at r = 4 and 8 xi | 0.965, 0.992 | 1 - xi^2 / (2 r^2) = 0.969, 0.992 (the far field of the equation) |
| density at r = 1 and 2 xi | 0.449, 0.819 | 0.450 at r = 1 from the Pade approximant of the vortex profile (recalled from memory, not checked against a source on this machine) |
| radius where the density is half the bulk value | 1.09 xi | |

So an installed code holds an irrotational flow with speed hbar / (m r) round a core one healing length
wide, with the circulation quantized to a quarter of a per cent on a coarse grid. This is the object a
superfluid model of anything is built from. It is a stationary state; nothing here tests dynamics.

### Worked example: sound in the compressible flow into a sink

`theories/eng-pypde/derivations/sink_sound.py` takes the steady, spherically symmetric, isothermal inflow
of a gas into a sink with no body force (continuity and Bernoulli: v^2/2 - ln|v| - 2 ln r = 1/2 in units of
the sound speed c and of the radius r* where the inflow becomes sonic), and lets py-pde integrate the
linearized equations for a sound pulse on that background (798 radial points from 1.02 to 9 r*, 30 s).
The pulse is released at r = 1.6 r*, where the inflow has Mach number 0.24.

| time (r*/c) | outgoing peak, PDE | ray dr/dt = c + v0 | the same pulse in a fluid at rest |
|---|---|---|---|
| 1 | 2.442 | 2.440 | 2.6 |
| 2 | 3.367 | 3.366 | 3.6 |
| 3 | 4.319 | 4.324 | 4.6 |
| 4 | 5.296 | 5.298 | 5.6 |

Two things come out. First, the field equations reproduce the ray picture that the rows `fluid3d-sink`
and `fluid3d-river` assume (sound moves at c relative to the flow) to 0.005 r* or better, and the pulse is
0.3 r*/c late after four time units: the sink's analogue of a signal delay. Second, a limit that belongs
to the equations and not to the code: from continuity and Bernoulli,
dv/dr = 2 c^2 v / (r (v^2 - c^2)), which diverges where |v| = c. **A barotropic flow into a sink with no
body force has no steady continuation inside its sonic sphere.** A fluid model that wants a horizon (a
surface where the inflow exceeds the wave speed) has to supply what makes the flow pass through it: a
body force, a different equation of state, or a sink of finite size. The rows `fluid3d-sink` and
`fluid3d-river` prescribe the inflow (the speed of free fall from infinity, by their summaries); whether
a fluid with a stated equation of state and force law flows that way is the first question a CFD code
would put to such a model.

**What the vortex-dipole eval would take.** The experiment's condensate has a Thomas-Fermi radius of
9.4 oscillator lengths (from the eval's inputs: 17 micrometres, 35.8 Hz, rubidium-87) and a healing length
of 0.11, so the grid needs about 440 x 440 points, and the pair has to be followed for about two of its
oscillation periods, some 150 trap time units. With py-pde's explicit Runge-Kutta that is about 90 000
steps, of the order of an hour on one core. A split-step Fourier solver in taichi, warp or jax would take
minutes. Neither was done. The reduction of the three-dimensional condensate to two dimensions would have
to be stated and its error estimated before the answer could be scored.

## Adding a row

1. `uv pip install --python .venv-eng/bin/python --only-binary :all: <package>`; record the version.
2. Copy a small row (`theories/eng-coolprop`): `main.py` unchanged, one module, `theory.yaml` with
   `kind: engineering`, a `library:` block and one entry per observable.
3. Decline (`raise Abstain("out of scope: ...")`) whatever the library cannot compute; do not fill gaps
   with formulas of your own, or say so where the adapter supplies physics the library lacks (the
   inverse-square force of the game engines, the equation of state of `eng-pypde`).
4. State in the README what is the library's model, what is its fit, what is a table, and compare with
   the status quo's cell: `python3 theories/eng-camb/derivations/compare.py eng-<name> status-quo '<pack>/*'`.
