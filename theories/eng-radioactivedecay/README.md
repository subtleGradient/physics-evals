# eng-radioactivedecay: the decay data of radiation protection behind an adapter

**What it is.** [radioactivedecay](https://radioactivedecay.github.io) 0.6.1 (MIT; Malins and Lemoine
2022) computes decay chains and activities. It ships the decay data of ICRP Publication 107 (2008):
half-lives, decay modes and branching fractions of 1252 radionuclides, the data set with which dose
coefficients are calculated. Health physicists and nuclear engineers use such tables daily.

**What this row is.** Not a theory: a table, declared `lookup`. The partial alpha half-life is the
tabulated half-life divided by the tabulated alpha branching fraction. The decay energy in the request,
which is the whole point of the question for a theory, is ignored.

**Result** (run of 2026-12-16 UTC, no probes):

| eval | eng-radioactivedecay |
|---|---|
| radiation/alpha-decay-half-lives | **FAIL**, chi2/dof 29, closeness 60 %; 55 of the 100 nuclides answered, 45 not in the table |

**How to read it.** For 46 of the 55 nuclides the library's number is within 1 % of the eval's target, and
for most it is the same number to nine figures: both tables descend from the same evaluated files
(ENSDF), so this is not an independent confirmation and the harness is right to treat the row as a
lookup. The interest is in where the two differ:

| nuclide | library (ICRP-107) | eval (ENSDF, extracted 2023) | difference | error stated in the eval |
|---|---|---|---|---|
| samarium-146 | 3.25e15 s | 2.146e15 s | +52 % | 10 % |
| platinum-190 | 2.051e19 s | 1.568e19 s | +31 % | 3.2 % |
| gadolinium-148 | 2.354e9 s | 2.244e9 s | +4.9 % | 1.7 % |
| radon-218 | 0.0350 s | 0.03375 s | +3.7 % | 0.4 % |
| uranium-230 | 1.797e6 s | 1.748e6 s | +2.8 % | 0.1 % |

Two evaluations of the same half-life, sixteen years apart, differ by far more than the error either
states. For samarium-146 the difference is a known dispute between measurements (recalled from memory, to
be checked by whoever owns the eval: the shorter value comes from a 2012 measurement that was later
withdrawn by its authors). An eval whose targets are evaluated half-lives inherits such revisions, and a
strict verdict at the level of the stated errors is a verdict on the evaluation as much as on the theory.

**What it cannot do.** Predict anything: a nuclide that is not in the table (45 of the 100 here, the
short-lived ones) has no answer, which is the difference between a table and a barrier-penetration
formula.

**Reproduce.** `uv pip install --python .venv-eng/bin/python --only-binary :all: radioactivedecay`, then
`./pe run -t eng-radioactivedecay -e 'radiation/alpha*' --no-probes --no-board`.
