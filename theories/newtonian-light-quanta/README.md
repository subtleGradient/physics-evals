# newtonian-light-quanta

A calibration row built here. It is **not** a published theory. It answers one question: if light
comes in quanta with momentum E/c, as Einstein said, and the struck electron obeys Newton's mechanics
instead of Einstein's, where does a gamma-ray detector show the Compton edge?

**Postulates.** A light quantum has energy E and momentum E/c. An electron has kinetic energy p²/2m
and no rest energy. Energy and momentum are conserved in the collision.

**What follows** (the algebra is in [modules/scattering.py](modules/scattering.py)). The scattered
quantum has E′ = (E cos θ − mc²) + √((E cos θ − mc²)² − E² + 2mc²E). For X-rays this is Compton's
formula to first order in E/mc². For a gamma ray above 2mc² there is no backscatter solution, and
the most the electron can take is 2mc² = 1022 keV whatever the energy of the quantum.

**What fails.** The Compton edge of the 1461 keV line is measured at 1243 ± 6 keV
(`radiation/compton-edge-hpge`); this row says 1022 keV. It has no rest energy, so it is out of scope
on the pair-escape peaks and the annihilation line.

**The 1923 scattering eval** (`electromagnetism/compton-shift-1923`). The builder expected this row
to pass it, because at 17 keV the Newtonian and relativistic shifts differ by 3 %. It does not: that
eval also holds Compton's gamma-ray points (RaC, about 0.5 MeV and up), where the two calculations
part, and the row is at χ²/dof 4.3 against 0.6 for the relativistic formula (first run, no probes).

**Numbers** (first run, 2026-12-16, no probes): `radiation/compton-edge-hpge` FAIL, 36 σ, closeness 21 %;
`radiation/pair-escape-peaks-hpge` out of scope; `electromagnetism/compton-shift-1923` FAIL, χ²/dof 4.3.

With probes the edge cell is flagged `insensitive`: above 2mc² this row's answer is 2mc² whatever the
energy of the line, so it does not respond when the harness varies the input. That is the theory's
answer at this energy, not a table.
