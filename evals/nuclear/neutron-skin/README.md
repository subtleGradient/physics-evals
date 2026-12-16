# nuclear/neutron-skin

**Question.** Given Z and N, by how much does the rms radius of the neutrons exceed that of the protons?

**Data.** Two numbers from parity-violating electron scattering at Jefferson Lab, typed in
`data/neutron-skins/prex_crex.yaml` with their places in the PDFs:

| nucleus | R_n − R_p | error used | source |
|---|---|---|---|
| 208Pb | 0.283 fm | 0.071 fm (as printed) | PREX-1 and PREX-2 combined, arXiv:2102.10767v2, abstract and Table III |
| 48Ca | 0.121 fm | 0.035 fm (0.026 exp and 0.024 model in quadrature) | CREX, arXiv:2205.11593v2, abstract and Table III |

## Error model (stated before any theory was run)

The published errors, independent between the two experiments. For 48Ca the experimental and model errors
are added in quadrature. The verdict is the usual one: PASS if the two answers together have p > 0.0027.
The prior is uniform from −0.5 to 1.0 fm.

## What is theory-laden

See `theory_laden` in `eval.yaml`. In short: each experiment measures one asymmetry at one momentum
transfer; the weak form factor at that point follows with Standard-Model electroweak theory; the step from
there to a radius uses a family of nuclear density functionals and carries a model error. The skin is a
quantity defined for point nucleons, which no probe sees directly.

## What the status quo scores, and why

Out of scope. The status-quo nuclear module has a formula for the charge radius and nothing for the
neutron distribution, so it does not declare `nucleus.neutron_skin`. Existing observables were checked
(`evals/nuclear/OBSERVABLES.md`): `nucleus.charge_radius` is a different quantity, so a new observable
was needed.

The `liquid-drop` theory answers: its drop is one uniform mixture of protons and neutrons with one radius
R = r0 A^(1/3), so R_n − R_p = 0 for every nucleus. That follows from its postulate without a new number.
The droplet model of Myers and Swiatecki, which does give a skin, needs two further coefficients (the
symmetry energy and the surface stiffness) that the liquid-drop theory on this board does not have; it was
not added.

## Known weaknesses

- Two numbers, no holdout, and they are the only two nuclei measured this way.
- **The eval cannot be probed.** The inputs are integers; eight off-grid nuclides are asked and not
  scored. A two-number table in a theory's source is detected only by the answer scan (`./pe scan`) and by
  reading the source.
- **What the scan said (2026-12-15, after the first runs).** Nothing for this eval, not even the lookup
  fixture: the scan compares only literals and parameter values of four or more significant digits, and both
  targets (0.283 and 0.121) have three. The scan is blind here. Reading the source is the only guard.
- A constant answer (zero, or 0.2 fm) is a legitimate physical claim here and also the cheapest guess. With
  two nuclei the eval can reject a constant only weakly: the two measured skins differ by 0.162 ± 0.079 fm.
- The builder knew both measured values and that a one-radius drop gives zero.
- **A blind guess passes about one time in 24.** With two numbers and errors of 0.071 and 0.035 fm, the region
  of answers with p > 0.0027 is an ellipse of area 0.093 fm²; the prior is a square of 2.25 fm². So a pair of
  random draws from the prior passes with probability 4.2 percent, and the selftest's check "noise is red"
  fails that often: it failed once in 17 runs on 2026-12-15 and passed in the other 16. The prior was not
  widened to hide this. A PASS on this eval alone is weak evidence.
- The errors are large (25 to 30 percent). The eval separates "no skin" from "a skin of a few tenths of a
  fermi"; it does not discriminate among modern density functionals.
