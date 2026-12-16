# atomic/deuteron-radius

**Question.** The rms charge radius of the deuteron deduced from the Lamb shift of muonic deuterium is
given. What radius does electron–deuteron scattering measure, what radius does the spectroscopy of
ordinary deuterium give, and what radius follows from the hydrogen–deuterium isotope shift?

**Why this eval.** The deuteron's side of the proton radius puzzle. In 2016 muonic deuterium gave a
radius 3.5σ below deuterium spectroscopy (Pohl et al., arXiv:1607.03165, Eq. 20: 2.1415(45) fm against
2.1256(8) fm), independent of the proton measurements. The isotope shift ties the two puzzles together:
r_d² − r_p² = 3.82007(65) fm² from the 1S–2S lines of electronic H and D, so a muonic proton radius
implies a deuteron radius.

**Not counted.** Every theory in which a nucleus has one charge radius gives the same answer, so the eval
cannot rank theories; and it is the deuteron's half of the proton-radius record
([`atomic/proton-radius`](../proton-radius/README.md),
[`atomic/muonic-lamb-shift`](../muonic-lamb-shift/README.md)), which is not counted because the
electron-based proton radii disagree among themselves. Counting the half that happens to agree would be
choosing.

**Data** ([`data/muonic-atoms/typed.yaml`](../../../data/muonic-atoms/typed.yaml)). Given: r_d(μD) =
2.12643(133) fm (CODATA 2022 adjustment of the muonic data alone; its error is the calculated nuclear
polarizability).

| case | measured (fm) | minus muonic | in σ |
|---|---|---|---|
| scattering (e–d) | 2.130(10) | +0.004 | 0.4 |
| spectroscopy-2022 (D lines alone, CODATA 2022, no isotope shift) | 2.1362(63) | +0.010 | 1.5 |
| isotope-shift (√(r_p(μH)² + 3.82007(65) fm²), built here) | 2.12760(30) | +0.0012 | 0.9 |
| all three | | | 0.9σ: PASS for every one-radius theory |

The 2016 discrepancy is not in this table because both sides moved: the spectroscopic value is now
2.1362(63) (it was 2.1415(45)), and the muonic value is 2.12643(133) with the 2024 theory of the nuclear
polarizability (it was 2.1256(8)).

**Error model (fixed before any theory was run).** As in atomic/proton-radius. The isotope-shift target is
computed in `build.py` from two published numbers, with the error of the muonic proton radius and of the
isotope shift propagated; the correlation between the muonic proton and deuteron radii (they share QED
theory) is ignored.

**Result (2026-12-15).** `status-quo` answers with the radius in the question: PASS, 0.9σ, closeness 97.7%.

**Who is favoured by this eval existing.** Every theory with one radius per nucleus, equally.

**Selftest (2026-12-15).** noise: FAIL. oracle: PASS at 100%, caught. Mutation detected. Provenance verified.
