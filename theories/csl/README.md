# csl

Continuous spontaneous localization (CSL) with white noise and its standard parameters. Source on this machine:
the review by Bassi, Lochan, Satin, Singh and Ulbricht, arXiv:1204.4325
(`~/Uploads/01b_arxiv-outsider-toes/diosi-penrose-collapse/rev__1204.4325.pdf`; page numbers are of that PDF). The
original papers (Ghirardi, Pearle and Rimini 1990; Fu 1997; Adler 2007) are not on this machine. Built by the
helper pk-limits in session 3, to give the eval `quantum/collapse-radiation-gran-sasso` more than one collapse
model to rank. The row `csl-adler` is the same code with a different collapse rate.

## What is claimed

- A noise field coupled to the mass density makes wave functions collapse, at a rate λ per nucleon over a
  correlation length r_C; for n nucleons within r_C the rate grows as n² (pp.46-48).
- Parameters of this row: λ = 2.2 × 10⁻¹⁷ s⁻¹ (Eq. 79, p.48), r_C = 10⁻⁷ m (Eq. 19, p.31). Both are postulated
  by the model's authors; neither is fitted here.
- The noise shakes charged particles, which radiate: dΓ/dk = e²λħ/(2π²ε₀m₀²c³ r_C² k) for a free charge
  (Eq. 225, p.112).

## What the row does

- **Own cell**, `quantum/collapse-radiation-gran-sasso`: counts = [e²λħ/(2π²ε₀m₀²c³r_C²)] × the eval's sensitivity
  = **0.009 counts**, against 70 ± 33 beyond the simulated background. **PASS at 2.1 σ, the same as an answer of zero** (run of 2026-12-16, no probes).
- The five Bell, GHZ and delayed-choice cells are quantum theory's, borrowed from `quantum-theory` (the row it extends) and drawn as
  borrowed: in those experiments the branches do not differ in where mass is, so the noise does nothing.
- Everything else is out of scope.

## What is borrowed, corrected or ours

- The emission formula is adopted from the review (status `postulated`), not derived here.
- The review prints Eq. 225 without r_C². As printed it is not a rate per unit momentum; one factor of
  1/length² is missing and r_C is the model's only length. The factor is put in: our correction. From memory the
  original papers have 4π² where the review prints 2π²; the printed coefficient is used. A factor of two changes
  no verdict here.
- Applying the free-charge formula to a nucleus as one charge Ze at MeV photon energies, and leaving out the
  electrons, is ours (those are the assumptions inside the eval's input). The cell is declared `stated: false`
  and flagged `implied`.

## What is honest to claim, and what is not

- The pass says only that the standard model's radiation is far too faint for this experiment. An answer of
  0.01 counts and an answer of zero are the same to the eval; the cell is not evidence for collapse.
- The zero-like answer sits 2.1 σ below the target for the same reason quantum theory's does: the simulated
  background is a lower bound (the eval's `theory_laden`).
- The review's Table I (p.131) gives earlier bounds on λ from X-ray emission, six orders of magnitude above
  this row's value for white noise.
