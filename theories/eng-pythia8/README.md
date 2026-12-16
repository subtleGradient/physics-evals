# eng-pythia8: the Pythia event generator behind an adapter

**What it is.** [Pythia 8.3](https://pythia.org) (GPL; Sjostrand and collaborators, Lund; here version
8.317 from the PyPI package `pythia8mc`) generates complete collision events: a hard process from
Standard-Model matrix elements, initial- and final-state parton showers, multiparton interactions,
hadronization by the Lund string model, and decays. Every LHC experiment, and before them the LEP,
HERA and Tevatron experiments, used it (or its Fortran predecessors) to design detectors, correct data
and estimate backgrounds. It is the most-used piece of software in collider physics.

**What this row is.** Not a theory. Pythia is part first-principles calculation (the matrix elements),
part model (the string), part fit (the "Monash 2013" tune of a few dozen of its parameters to LEP, Tevatron
and LHC data, which is its default). The adapter runs it with default settings and either counts
generated events or reads out a parametrization the library carries. The manifest says which is which.

**Results** (run of 2026-12-16 UTC, no probes; the status quo's cell in the last column):

| eval | eng-pythia8 | how | status-quo |
|---|---|---|---|
| particle/three-jet-rate-energy | PASS (marginal), chi2/dof 2.24: 25.0, 22.1, 21.2, 20.1, 19.1, 17.8 % (measured 27.1, 23.1, 22.7, 20.1, 18.3, 18.4) | 5000 events per energy, hadron level, Pythia's JADE clustering at y_cut 0.08 | PASS (marginal) 2.23, scaled from the reference point |
| particle/muon-pair-asymmetry | PASS 1.69: 0.566 to 0.547 over 189 to 207 GeV | 40 000 events per energy with initial-state radiation and the s' cut | PASS 1.77: 0.565 to 0.546 at tree level |
| particle/r-ratio-continuum | PARTIAL: the two windows above 10 GeV answered, chi2/dof 0.90 there; 3.81 to 4.09 over 12 to 47 GeV, 4.23 to 6.09 over 50 to 64 GeV | ratio of two of the generator's own cross sections (quarks; muons through the photon alone) | PASS 1.00 on all four windows; 3.86 to 4.09 and 4.24 to 6.11 in those two |
| particle/total-cross-section-pp | PASS 1.40 (3.5 sigma over the 11 blocks) | `getSigmaTotal`, the library's parametrization | PASS 0.93 (its own fit, in-sample) |
| particle/z-pole-tau-polarization | PASS 0.40: 0.1472 for both leptons | couplings carried by the library (`lookup`) | PASS (marginal) 4.09 |
| particle/alpha-s-running | **FAIL** 3.45 (5.2 sigma): 0.130 at the Z mass (measured 0.1221 +- 0.0027 in that case) | the coupling of Pythia's hard processes | PASS 0.46 (in-sample) |
| particle/alpha-s-jets | TENSION 2.95 (4.4 sigma) | the same | PASS 1.63 |

**How to read them.**

- **Three-jet fraction.** Pythia does what the status quo's row cannot: it computes the fraction itself,
  hadronization included, with no reference measurement. It gets the fall with energy and is 2 points low
  at 22 GeV. The generator's tune was fitted to LEP data at the Z, so the 91 GeV points are in-sample for
  the library; 22 to 44 GeV are an extrapolation. Its JADE variant adds four-momenta (E scheme); the eval
  describes the E0 scheme. The stated error is the binomial error of 5000 events (0.6 points).
- **Muon asymmetry.** Event generation with photon radiation reproduces the status quo's tree-level
  numbers to 0.01 or better (the Monte Carlo error is 0.004 per point). Two codes, one electroweak theory.
- **R ratio.** At 50 to 64 GeV (TRISTAN, where the Z begins to interfere) Pythia's ratio is 0.1 to 0.35 %
  below the status quo's. At 12 to 47 GeV it is equal at the top of the window and 1.9 % lower at the
  bottom (its bottom-quark mass threshold; our reading, not checked). Below 10 GeV the generator does not initialize for electron-positron beams, so
  the two low windows are out of scope and the cell is partial.
- **Total cross section.** The default parametrization (Donnachie-Landshoff form with Schuler and
  Sjostrand's parameters, from the early 1990s) passes overall and is low at the LHC: 90.8 mb at 7 TeV
  where the eval has 98.6 +- 2.3 and 95.4 +- 1.4, and 100.3 mb at 13 TeV against 110.6 +- 3.4. The
  generator's users know this and switch the mode; the row shows the default.
- **The strong coupling is where the library is plainly "wrong", and it is instructive.** Pythia's
  hard-process coupling is 0.130 at the Z mass with first-order running, and its shower uses 0.1365. These are
  tuned effective values: a leading-order shower absorbs missing higher orders into a larger coupling. The generator
  describes jets well *because* its coupling is not the measured one. A number inside a
  well-tested engineering code is not thereby a measurement.
- **Z-pole asymmetry.** The library's effective mixing angle (0.2315) put through the lowest-order
  formula; one value for every lepton. It is a setting, declared `lookup`.

**What was not tried, and would be possible.** The three-jet energy sharing (the eval is not counted; its
definition of the corrected level is unclear), the proton's parton momentum sums (Pythia ships one
parton-distribution fit, NNPDF2.3 LO; LHAPDF itself has no wheel), lepton-universality ratios and hadron
masses (the library would answer from its particle-data table: a lookup of the PDG).

**Cost.** About 25 s for the two counting evals and 45 s for the R ratio (two generator instances per
energy) on one core.

**Reproduce.** `uv pip install --python .venv-eng/bin/python --only-binary :all: pythia8mc`, then
`./pe run -t eng-pythia8 -e 'particle/*' --no-probes --no-board -q`.
