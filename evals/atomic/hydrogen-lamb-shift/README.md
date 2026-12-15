# atomic/hydrogen-lamb-shift

**Question.** In hydrogen, how far does nS1/2 lie above nP1/2? (n = 2, 3, 4.)

**Why this eval.** The Dirac equation puts the two levels exactly on top of each other. The
measured separation, 1057.847(9) MHz at n = 2, is the founding observation of quantum
electrodynamics and remains a clean discriminator: a theory either has a mechanism that lifts
the s level (in QED, the electron's interaction with the fluctuating field and the polarization
of the vacuum) or it answers zero.

**Data.** Differences of the NIST ASD levels used by
[atomic/hydrogen-levels](../hydrogen-levels/README.md), for the three n at which both levels are
flagged experimental: 1057.847(9), 314.81(30) and 133.066(17) MHz, from radio-frequency and
optical measurements compiled by Kramida (2010).

**Scoring.** χ² with the quadrature sum of the two level uncertainties; p-value verdict. Prior:
log-uniform from 10⁻⁵ to 1 cm⁻¹, so that an answer of zero or of the wrong sign matches nothing
and scores below noise.

**Not counted in totals** (`counts: false`): these three numbers are already inside
atomic/hydrogen-levels (the tabulated 2p1/2 level *is* 2s minus this interval).

**Results (2026-12-15, run here).**

| theory | verdict | closeness | χ²/dof | note |
|---|---|---|---|---|
| bohr | FAIL | −16.6% | 2.8 × 10¹³ | answers 0: levels depend on n only |
| dirac | FAIL | −16.6% | 2.8 × 10¹³ | answers 0: levels depend on n and j only |
| status-quo | FAIL | 87.5% | 149 | 1058.04 MHz at n = 2 (+0.19 MHz, 21σ); within its stated truncation error (PASS, vagueness 19%) |
| asymmetric-tensor | ABSTAIN | | | the manuscripts give E_n(n, Z) and no interval within a shell |
| newton | ABSTAIN | | | no discrete levels |

**Known weaknesses.**

- Three data points, one of them (n = 3) imprecise.
- The quadrature sum assumes the two levels were determined independently; true at n = 2
  (2s is known 300 times better than 2p1/2), unknown at n = 3 and 4.
- A theory that uses the proton radius input inherits its origin (muonic hydrogen + QED);
  the effect on the n = 2 interval is 0.14 MHz.
- The negative closeness of a zero answer is a property of the log prior, chosen on purpose.

**Selftest (2026-12-15).** noise FAIL; oracle PASS at 100%, flagged lookup-like; mutation
detected; provenance verified.
