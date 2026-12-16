# atomic/proton-radius

**Question.** The rms charge radius of the proton deduced from the Lamb shift of muonic hydrogen is given.
What radius does electron–proton scattering measure, and what radius does the spectroscopy of ordinary
hydrogen give?

**Why this eval.** It is the "proton radius puzzle" in the language in which it was posed: one proton,
several rulers. A theory in which the proton has one radius answers every case with the radius in the
question, and then has to live with the scatter of the electron-based measurements.

**Not counted.** The electron-based measurements of this one quantity disagree among themselves beyond
their stated errors (Mainz 2010 and PRad 2019 by 3.0 standard deviations; χ² = 12.3 for 2 degrees of
freedom about their own weighted mean), so no theory with one proton radius can pass, and the FAIL is a
statement about the experiments. The eval stays on the board as the record of the puzzle.
[`atomic/muonic-lamb-shift`](../muonic-lamb-shift/README.md) asks the same comparison forwards (radius in,
splitting out), where a theory has something to compute; it is not counted either, for the same reason.
This eval cannot rank theories that share the one-radius property: they all give the same answer.

**Data** ([`data/muonic-atoms/typed.yaml`](../../../data/muonic-atoms/typed.yaml), pages and printed strings
inside). Given: r_p(μH) = 0.84060(66) fm (CODATA 2022 adjustment of the muonic data alone).

| case | measured (fm) | minus muonic | in σ |
|---|---|---|---|
| scattering-mainz2010 (Q² from 0.004 to 1 GeV²) | 0.879(8) | +0.038 | **5.0** |
| scattering-prad2019 (Q² from 2.1 × 10⁻⁴ to 0.06 GeV²) | 0.831(14) | −0.010 | 0.7 |
| spectroscopy-2022 (H and D lines, CODATA 2022 without muonic data) | 0.8529(43) | +0.012 | 2.8 |
| all three | | | 5.2σ: FAIL for every one-radius theory |

For the record, not cases (their data are contained in the 2022 adjustment or overlap with Mainz):
hydrogen spectroscopy as of 2011, 0.8764(89) fm (Pohl et al. 2016, Eq. 19: +4.0σ), and the CODATA-2010
recommended value 0.8775(51) fm (+7.2σ), which is the number the puzzle was named for.

**Error model (fixed before any theory was run).** σ² = (published error of the electron-based radius,
its parts in quadrature)² + (error of the muonic radius)². The two scattering cases have the same
`method`; they are told apart by the range of momentum transfer of the measured cross sections, which is
a property of the experiments and the reason the extrapolations to Q² = 0 can differ.

**Result (2026-12-15).** `status-quo` answers with the radius in the question: FAIL at 5.2σ, closeness
80.5%. No other row answers.

**Who is favoured by this eval existing.** Nobody: every theory with one proton radius gets the same
failing mark, and the mark measures the consistency of the electron data, not the theory. A theory in
which the muon and the electron see different radii would be favoured on the Mainz case and disfavoured
on the PRad case.

**What is honest to claim.** The electron-based measurements in these sources disagree with each other
(Mainz and PRad by 3.0 of their combined standard deviations), and the more recent ones agree with the
muonic value. That the 2010 discrepancy was an experimental problem is the likeliest reading and is not
established by this table.

**Selftest (2026-12-15).** noise: FAIL. oracle: PASS at 100%, caught. Mutation detected. Provenance verified.
