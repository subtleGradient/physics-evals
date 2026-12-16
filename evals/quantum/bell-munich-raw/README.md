# quantum/bell-munich-raw — the Munich 2016 Bell test recomputed from its event files (shown, not counted)

**What is asked.** The question of [bell-chsh](../bell-chsh/README.md), put separately to the events of each run
heralded as each of the two Bell states: two rubidium atoms 398 m apart, every heralded event has an outcome at
both laboratories, the settings come from quantum random number generators.

**Data.** The Zenodo record of the experiment (in the owner's uploads) holds one line per valid atom-atom event
for the runs started on 15 April and 14 June 2016: heralded state, setting and result at each laboratory.
`build.py` reads the two files directly and counts. The paper fixed 5000 events per heralded state per run in
advance; the files hold 5054 to 5147, and the first 5000 of each state, in file order, reproduce the paper's
tables:

| run, state | events per setting pair (this count) | S (this count) | S (paper, Tables S8 and S10) |
|---|---|---|---|
| 15 April, Ψ− | 1296, 1241, 1239, 1224 | 2.240 ± 0.047 | 2.240 ± 0.047 |
| 15 April, Ψ+ | 1243, 1220, 1263, 1274 | 2.204 ± 0.047 | 2.204 ± 0.047 |
| 14 June, Ψ− | 1308, 1245, 1204, 1243 | 2.134 ± 0.048 | 2.134 ± 0.048 |
| 14 June, Ψ+ | 1257, 1261, 1202, 1280 | 2.057 ± 0.048 | 2.057 ± 0.048 |

So the printed numbers of the paper follow from the public event files; nothing else is claimed by this eval.

**Error model.** Binomial errors of the four correlations, in quadrature with the error of the preceding run's S,
from which the contrast given to the theory is taken (the rule of `bell-chsh`, fixed there before any theory
was run).

**What the theories score.** Quantum mechanics with the preceding run's contrast: PASS, χ²/dof 2.7 (2.2σ); the
June run is lower than April promised, in both states. `local-hidden-variables` answers 2: TENSION, 4.1σ over the
four cases with these errors (with the counting errors alone the four values are 5.1, 4.3, 2.8 and 1.2σ above 2,
as the paper says).

**Why it is not counted.** These are the events behind two cases of `bell-chsh`. One experiment is counted once.

**Known weaknesses.** The four cases are not independent (June's contrast is April's result). Which setting bit
means which direction is inferred from the sign pattern of the paper's tables; S does not depend on it.
