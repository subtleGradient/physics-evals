# Engineering codes: off-the-shelf software as rows of the board

A row of kind `engineering` is a code that working engineers, astronomers, chemists or game developers
already run, asked the evals' questions as it ships. It is not a theory and is drawn apart from the
theories: off the frontier, out of the badges. It answers two questions the other rows cannot: *what can
one already compute by calling something?* and *how long is the thing one calls?*

## How a row uses a library

```yaml
# theories/lib-rebound/theory.yaml
kind: engineering
libraries: [rebound]
```

- **Only that row can import it.** Libraries live in `.libraries/<name>/` at the repository root (made by
  `pip install --no-deps --target`; the directory ignores itself in git). No ordinary theory can read that
  directory: it is outside the sandbox's read list and off the Python path. A row that declares the name gets
  the directory added to its Landlock read list, to `PYTHONPATH` and to `LD_LIBRARY_PATH`, and nothing else
  changes: no data, no evals, no network. Two parts of the ordinary runtime that every theory is denied
  behind a stub (`scipy.constants`, `sympy.physics`; see CONSTANT_LIBRARIES in harness/theory.py) are
  named with dots and unmasked for the declaring row only. `libraries:` is refused on any row whose kind
  is not `engineering`. tests/test_libraries.py checks all of this, including that an ordinary theory
  cannot import a hidden library.
- **It pays for all of it.** harness/metadata.py `library_charge()` adds to the row's description
  length the compressed size of everything the library installs: its Python source reduced to the skeleton
  (no docstrings or comments, exactly as a theory's own files are measured), gzip level 9, 8 bits per byte;
  plus every other file (compiled extensions, data tables, basis sets, SQLite files) as an opaque file,
  gzip level 9, 8 bits per byte. Licence and metadata directories (`*.dist-info`) and byte-code caches
  are not charged. The same number, with the numeric literals of the Python source counted as for borrowed
  modules, goes into the row's knob bits. Why the whole package and not the lines that ran: the rule of the
  board is that what a row can read it pays for, and a row that answers by calling a million lines is a
  million lines long. Why compiled files at their compressed size: the source is not installed, and a
  compressed binary is the nearest measurable stand-in (it overstates tight C and understates nothing).
  A dependency that the ordinary runtime lacks (h5py for PySCF, SQLAlchemy for XrayDB, pyerfa for astropy)
  is installed into the same directory and charged with it; numpy and scipy, which every theory may
  import, are not charged to anyone.
- **Its cells are flagged** `library:<name>` (harness/run.py).
- **No physics in the adapter.** `modules/*.py` of a `lib-*` row sets the problem up in the code's
  terms, calls it, converts units and reads the answer. Parameters the code needs are declared parameters
  with their source. Where an eval defines a combination the code has no function for, the adapter forms
  it from the code's outputs as the eval's text defines it and says so in a comment.

To install a library on a machine with access to PyPI:

    python3 -c "from harness.theory import install_library; install_library('rebound')"

(pinned requirements in LIBRARY_REQUIREMENTS, harness/theory.py). A row whose library is missing reports
"library 'x' is not installed" in every cell instead of failing obscurely.

## Rows on the board (2026-12-15)

Charges are description-length bits for the library alone, as measured on this machine (python3 -c "from harness import metadata; print(metadata.library_charge('rebound'))" prints one).

| row | code, version | who uses it | evals it answers | result (no probes) | charged |
|---|---|---|---|---|---|
| lib-astropy-cosmology | astropy.cosmology 8.0.3, built-in Planck18 | observers, survey pipelines | cosmology: supernovae, BAO (relative), chronometers, T(z), distance ladder | all PASS out of sample except the distance ladder, FAIL 5.1 sigma; abstains where a sound horizon is needed | 86.2 Mbit |
| lib-camb | CAMB 2.0.5 with Planck 2018 Table 2 parameters | CMB and galaxy-survey collaborations | the same, plus the acoustic angle and DESI absolute (its own sound horizon) | acoustic angle PASS (restated: fitted with this code); DESI absolute 2.8 sigma; distance ladder FAIL 5.4 sigma | 18.5 Mbit |
| lib-rebound | REBOUND 5.2.2 + REBOUNDx 5.1.0 | planetary dynamicists | Kepler's third law, Moon test, Mercury's perihelion, the double pulsar's periastron | PASS on all four by simulation; abstains on delays and orbital decay | 8.4 Mbit |
| lib-pyscf | PySCF 2.15.1 | quantum chemists | ionization of one- and two-electron atoms | strict FAIL everywhere, closeness 40 to 49%; helium right within its stated basis error | 346 Mbit |
| lib-sympy-physics | sympy.physics 1.14.0 | teaching, symbolic work | hydrogen levels, one-electron ions | FAIL at the fourth digit (no reduced mass in the library) | 2.7 Mbit |
| lib-coolprop | CoolProp 8.1.0 | refrigeration and power engineers | water: sound speed, saturation slope | PASS, identities (the targets are the same IAPWS-95 formulation) | 87.1 Mbit |
| lib-iapws | iapws 1.5.5 | steam-table users | the same | PASS, identities | 0.9 Mbit with scipy.constants |
| lib-scipy-constants | scipy.constants 1.16.3 (CODATA 2022) | everyone | seven constants by lookup; the measurements of G | identity passes; FAIL on G (the experiments disagree) | 0.33 Mbit |
| lib-particle | particle 1.1.0 (the PDG table, 2026 edition) | collider analyses | Higgs, W, top and tau masses; Lambda, Omega-minus, eta | PASS, near-identities (lookups in the next edition of the table the targets come from) | 1.6 Mbit |
| lib-fluids | fluids 1.3.1 | chemical and mechanical engineers | pipe friction against Reynolds number | FAIL (the laminar numbers sit above 64/Re; see the eval); turbulent branch within 5 per cent by a fitted correlation | 2.1 Mbit |
| lib-pymunk, lib-box2d, lib-pybullet, lib-mujoco | Chipmunk2D 7 (pymunk 7.4.0), Box2D 2.3.10, Bullet (pybullet 3.2.7), MuJoCo 4.1.0 | games, robotics, reinforcement learning | Newton's pendulum collisions | PASS: the sum of the motions is kept to rounding; pybullet's default damping and MuJoCo's soft contact are the findings (their READMEs) | 9.9, 28.0, 777.5 (pybullet ships its example meshes and robots), 83.9 Mbit |
| lib-xraydb | XrayDB 4.6.2 (Elam tables) | synchrotron beamlines | K-alpha lines | strict FAIL from rounding, closeness 88.6% (best computing row: 52%) | 56.8 Mbit with scipy.constants |

What the rows show together: the cosmology and orbit codes reproduce the status quo's passes and its one
failure (the distance ladder) with nothing fitted here; the tables and fitted equations of state pass by
identity and say so; the first-principles chemistry code stops at the fourth digit of helium; and every one
of them is between a hundred and a hundred thousand times longer than a theory written out in this
repository.

## Installed, with no eval yet to answer

| code (installed version) | who uses it | eval that would use it |
|---|---|---|
| pymunk, Box2D, pybullet, MuJoCo (rows, answering one eval) | games, robotics, reinforcement learning | more rigid-body mechanics with measured outcomes: a pendulum at large amplitude, a rolling or sliding body, a spinning top, a bouncing ball with a measured restitution. These engines have uniform gravity only, so the Moon test and Kepler's law are not theirs to answer; a fixed-step integrator's errors would show on any eval with a time or a period in it, and none exists. |
| fluids 1.3.1 (a row), ht 1.2.0 | chemical and mechanical engineers (pipe networks, heat exchangers) | drag of a sphere against Reynolds number; Nusselt number of pipe flow; orifice-meter coefficients; the standard atmosphere. No measured fluid-dynamics data are in the upload folder; the one fluid eval (mechanics/pipe-friction-oregon) was built from numbers the fluids package itself ships. |
| einsteinpy 0.5.0 | teaching | integrates geodesics and could answer light deflection and Shapiro delay by ray tracing. Not built tonight. |

## Checked: installable from PyPI as wheels, not yet rows

pip can download binary wheels for all of these here (checked 2026-12-15 with `pip download --only-binary=:all:`):

| code | what it is | eval it would answer |
|---|---|---|
| LAMMPS 2025.7, OpenMM 8.6 | molecular dynamics (materials; biomolecules) | matter: sound speed, density and heat capacity of water or argon from a force field; glass relaxation |
| Cantera 3.2 | chemical kinetics and thermodynamics (combustion engineers) | thermal: gas laws, heat capacities, speed of sound in gases, flame temperatures |
| Drake 1.58, PyChrono 1.1 | multibody dynamics for robotics and vehicles | the rigid-body evals above |
| NGSolve, scikit-fem, FiPy, PyFR | finite elements and finite volumes, including Navier-Stokes | laminar pipe and channel flow, vortex shedding frequency behind a cylinder (Strouhal number), heat conduction |
| QuTiP 5.3, Qiskit 2.6 | quantum dynamics and circuit simulators | quantum: CHSH and GHZ correlations, Stern-Gerlach sequences (the textbook formalism, simulated) |
| PyNEC 2.3, scikit-rf, Meep | antenna, microwave-network and electromagnetic field solvers | devices and electromagnetism: resonant wavelengths of the historical oscillators, antenna patterns |
| LALSuite 8.0 | the LIGO-Virgo-KAGRA analysis library | dynamics: orbital decay, gravitational waveforms, the speed and polarization tests |
| pyccl 3.3 | the LSST dark-energy collaboration's cosmology library | cosmology, a third implementation beside astropy and CAMB |
| galpy 1.12 | galactic dynamics | galaxies: rotation curves from mass models |
| radioactivedecay, mendeleev, nuclearmasses | evaluated nuclear and atomic data as tables | nuclear: lookups (identity with the evaluated tables the evals are built from) |
| PySpice 1.5 | Python interface to ngspice | devices: every circuit eval; needs the ngspice shared library, which is not a pip package |
| geant4-pybind 0.1 | Geant4 particle transport | nuclear/gamma-spectrum-features and quantum/photon-attenuation by simulation; needs the Geant4 data sets (G4EMLOW and others), which are downloaded from CERN, not from PyPI |
| pythia8mc 8.318 | PYTHIA 8, the event generator of the LHC experiments | particle: jet rates and angles, R ratio, total pp cross-section, lepton pairs above the Z. The source build was still compiling after 25 minutes tonight on a loaded four-core machine; the sources are also in Uploads/13_pythia8318-rivet4.1.5-sources. |

## Could not be installed here, and what it would take

The desktop reaches the package indexes (PyPI, npm, cargo) and nothing else. Anything distributed as a
system package, a container, a vendor installer or a licence is out of reach.

| code | why not | what it would take | eval it would answer |
|---|---|---|---|
| OpenFOAM | no pip package; apt or a source tree of several hundred MB | the openfoam.org source tarball or Debian packages in the upload folder, and an hour of compiling | pipe friction (laminar by solution, turbulent through its turbulence models: the honest comparison with lib-fluids), cylinder wake, a "fluid model of physics" test bench |
| SU2, Nek5000, Basilisk | source builds from GitHub | source tarballs | the same fluid evals |
| Geant4 (physics lists and data) | wheel installs, data sets do not | the G4 data tarballs (about 2 GB) | gamma spectra in germanium, photon attenuation, stopping powers |
| GROMACS | no wheel of the engine (gmxapi needs an installed GROMACS) | source tarball | water and simple liquids (LAMMPS and OpenMM install and cover it) |
| Quantum ESPRESSO, VASP (licensed), CP2K, GPAW, Psi4 | not on PyPI as binaries, or licensed | source tarballs with libxc and FFTW, or conda packages | matter: optical constants and Drude parameters of metals, work functions (quantum/photoelectric), lattice constants |
| GRASP, FAC (atomic structure) | source only | source tarballs | atomic/xray-k-lines and helium-like ions with relativity: the calculation no row here attempts |
| CLASS | no wheel for this Python (source build needs nothing exotic) | allow a few minutes of compiling | the cosmology pack, beside CAMB |
| MESA | 2 GB SDK | the SDK | cross/white-dwarf-mass-radius, stellar structure |
| ngspice, Xyce, LTspice | not on PyPI | the ngspice shared library (apt or source) | every circuit eval of the devices pack |
| Unreal Engine (Chaos), Unity (PhysX), Havok | licensed engines with editors; PhysX 5 is open source but has no official wheel | PhysX source, or the engines themselves | the rigid-body evals; MuJoCo, Bullet, Box2D and Chipmunk stand in for them |
| COMSOL, ANSYS (Fluent, Mechanical, HFSS), Abaqus, NASTRAN | commercial licences; the PyPI packages (mph, ansys-mapdl-core, pyaedt) are remote controls for a licensed installation | a licence server | fluid, structural, thermal and electromagnetic evals; nothing a free code above does not also cover |
| NIST REFPROP | licensed | a licence | the matter pack (CoolProp covers the same fluids) |
| MCNP, SCALE (export-controlled), OpenMC | not pip-installable (OpenMC is conda or source, and needs nuclear data libraries) | OpenMC source and ENDF/B data | neutron cross-sections, criticality benchmarks (none on the board yet) |
| NASA CEA | distributed on request | the Fortran source | rocket and flame thermochemistry (Cantera covers the thermodynamics) |
| Einstein Toolkit, GADGET/AREPO, ENZO | large source trees, MPI | source and hours of compute | black-hole shadows and waveforms; structure formation (no eval yet) |

## Data wished for

Measured, with published errors, machine-readable: pipe friction against Reynolds number (Princeton
Superpipe; Oregon), drag coefficient of a sphere against Reynolds number, Strouhal number of a cylinder
wake, Nusselt number correlations' source data, speed of sound and density of liquids from single
experiments (not from a fitted formulation), restitution and friction coefficients with a motion-capture
record of a collision or a rolling body, a driven pendulum at large amplitude, NIST standard-reference
spectra of simple circuits. With these the engines and the fluid codes above become scored rows.
