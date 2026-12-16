# Moments of four parton-distribution sets

`moments.yaml` is the output of `reduce.py` (in this folder), run on 2026-12-15 on the LHAPDF grid files
in the owner's upload `~/Uploads/09_lhapdf-parton-distributions/` (four sets, 266 member files, 320 MB;
too large to vendor). To reproduce: `python3 data/lhapdf-moments/reduce.py > data/lhapdf-moments/moments.yaml`
(45 s). The sha256 of member 0 of every set is written into the file.

| set | members | what it is | reference printed in its .info file |
|---|---|---|---|
| CT18NNLO | 59 | global fit, Hessian errors at 90 % confidence | arXiv:1908.11394 |
| MSHT20nnlo_as118 | 65 | global fit, Hessian errors at 68 % | arXiv:2012.04684 |
| NNPDF40_nnlo_as_01180 | 101 | global fit, 100 Monte Carlo replicas | arXiv:2109.02653 |
| PDF4LHC21_40 | 41 | a combination of three global fits (symmetric Hessian); not independent of them | "arXiv:2203.xxxxxx" (as printed) |

**What is computed** (definitions fixed in `reduce.py` before it was first run):

- the share of the proton's momentum carried by all quarks and antiquarks, and by gluons, at Q = 2 GeV;
- the integral of d̄ − ū over 0.015 < x < 0.35 at Q² = 54 GeV².

**What is measured and what is fitted.** A parton-distribution set is a fit, not a measurement: a few
thousand cross sections (deep inelastic scattering of electrons, muons and neutrinos, Drell-Yan pairs,
jets, W and Z production) are described by parametrised distributions at a low scale, evolved with
next-to-next-to-leading-order QCD. The fits IMPOSE that the momentum shares add up to one and that the
proton holds two up and one down valence quark; so the gluon share is one minus the quark share by
construction (the file records the sum as a check of the integration: 1.0000 to 1.0002 for the three
fits, 1.0023 for the combination), and the valence sum rules cannot be tested with these files. The
dependence on Q inside a grid is the QCD evolution itself, not data.

**Choices that are ours, from memory, and are definitions rather than data.** Q = 2 GeV is the scale at
which momentum fractions are conventionally quoted. The x range and Q² of the sea integral are those of
the Drell-Yan measurement that first mapped d̄/ū (Fermilab E866), recalled from memory; they only define
which integral is asked for.

**Numerical method.** Cubic spline in ln x through the grid knots, 20001-point trapezoid in ln x,
linear interpolation in ln Q between the two bracketing Q knots. No LHAPDF library is used.
