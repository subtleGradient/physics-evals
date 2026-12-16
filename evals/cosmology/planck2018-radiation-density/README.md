# cosmology/planck2018-radiation-density

**Question.**  At last scattering, how much energy was in radiation-like components other than
photons, counted in standard neutrino species?

**Why this eval.**  The cosmology pack tests the expansion history through distances and one
acoustic angle.  Such tests cannot tell a universe with extra early radiation and a higher Hubble
constant from the standard one: the sound horizon shrinks and everything rescales.  A row can
therefore improve its fit to the distance ladder by carrying early radiation-like energy
(`theories/strained-spacetime` does, by Delta chi2 = 23.6).  The CMB power spectrum constrains
exactly that energy, through the damping tail.  This eval is the cell where such a gain is checked.

**Target.**  N_eff = 2.99 +- 0.17 (68%), Planck 2018 VI, abstract (p.1) and conclusions (p.62),
Planck + BAO.  Typed in `data/planck-2018-neff/` with PROVENANCE.md.

**Error model.**  The published 68% interval, taken as Gaussian.  Fixed before any theory was run.

**What is theory-laden.**  See eval.yaml.  The main point: the number assumes neutrino-like
radiation; for a smooth or fluid component the constraint differs in detail.

**Who is favoured.**  The status quo: the measurement is made inside its model and it answers with
the value that model assumes.  Against: any row with early dark radiation.  `strained-spacetime` is
named under `selected_for`: its failure was computed before the eval was written.

**Not counted** (`counts: false`): a further number from the Planck 2018 likelihood.

**Holdout, probes.**  One number: none.

**Selftest.**  `./pe selftest -e cosmology/planck2018-radiation-density` green when committed.

**Results (run of 2026-12-15 PST).**

| row | answer | verdict |
|---|---|---|
| status-quo | 3.046 (a postulated parameter, the Standard-Model value as the Planck paper states it) | PASS, 0.3 sigma |
| strained-spacetime | 4.23 (3.046 + 1.18 from the early elastic energy at its fitted a0 = 15.4) | FAIL, 7.3 sigma, out of sample |

Other rows with their own expansion history (chaplygin-gas, w0wa-cdm, the rows that borrow Lambda-CDM)
are not answered by their owners yet; those with no early component beyond N_eff would answer 3.046.
