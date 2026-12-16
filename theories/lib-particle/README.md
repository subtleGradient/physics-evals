# lib-particle: the Particle Data Group's table as collider analyses import it

**What the code is.** [particle](https://github.com/scikit-hep/particle) 1.1.0 (Scikit-HEP; Rodrigues and
Schreiner): the PDG's machine-readable table of masses, widths and identifiers as a Python package.
Installed from PyPI with hepunits and attrs. The installed version carries the 2026 table.

**Who uses it.** LHC analyses and the Scikit-HEP tool chain: wherever a script needs the mass of a particle
by name or by its Monte Carlo number.

**What it is asked.** Every mass the board asks for by name (modules/table.py: a lookup, status 'lookup'):
the Higgs boson, the W, the top quark, the tau, and the Lambda, Omega-minus and eta of
particle/hadron-mass-relations (the other members of the multiplet, which the question gives, are not used).

**Last run (no probes, 2026-12-15).** PASS on all six evals it answers, all near-identities: the targets are
the PDG's 2025 values and the package has the 2026 edition (Higgs 125.13 against 125.20 +- 0.11 GeV; W
80.362 against 80.3692 +- 0.0133; top 172.6; tau 1.77693; the three hadron masses identical). It abstains
on particle/exotic-hadrons, where the question describes a state by its quark content and gives no name.

**What the row shows.** What the table scores, next to the theories that try to compute the same masses:
the W mass is a prediction for the Standard Model row and a lookup here. Like lib-scipy-constants it is a
calibration: evals such as particle/higgs-mass refuse a theory that declares the mass as an input, and this
row reads it from a library instead, which only a row of kind 'engineering' may do, flagged and charged.

**What it cannot do.** Predict anything.

**What it costs.** libraries: [particle]: 1.6 million bits (the tables are charged as opaque data).

**Who is favoured.** Nobody; the cells are identities and are marked as lookups.
