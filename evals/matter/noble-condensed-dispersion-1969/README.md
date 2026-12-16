# matter/noble-condensed-dispersion-1969 (shown, not counted)

**Question.** Given the dispersion of the gas, and the index of the liquid or solid at one wavelength (0.5461 µm),
what is the index of the liquid or solid at the other wavelengths? No density is used.

**Why it is here.** It isolates one assumption of the Lorentz–Lorenz transfer from gas to condensed matter: that the
atom keeps its gas-phase resonances. If it does, (n² − 1)/(n² + 2) of the condensed phase has the wavelength
dependence of the gas refractivity. It also reaches the **solids** (20 to 161 K), for which no density is on this
machine. A medium without dispersion fails it outright.

**Why it is not counted.** Its liquid rows are the printed numbers of
[noble-liquids-clausius-mossotti-1969](../noble-liquids-clausius-mossotti-1969/README.md) and its solid rows come
from the same paper and instrument: one survey is counted once.

## Data, cases, errors

Six cases (three substances, two phases), 291 indices from the 36 files of Sinnock and Smith (1969) in the
refractiveindex.info database; the gas tables as in the liquid eval. Each printed index ±0.0001 (one unit of the
last digit); the reference index of a row carries the same error, common to that row.

## Weaknesses

- The rows of a phase differ by nearly constant steps: the tables look smoothed, so the rows are not independent
  and χ² of a wrong answer is inflated by up to the number of rows. Read the closeness and the order, not a
  verdict that hangs on a factor of a few.
- Known before the commit (eval.yaml, known_when_added): the unchanged-atom transfer overshoots the dispersion of
  solid argon by about 15 %, far outside the table's precision.

## Who answers (run of 2026-12-16, with probes): a ranking by closeness

| row | rule | closeness | χ²/dof | closest in |
|---|---|---|---|---|
| gladstone-dale-1863 | n − 1 keeps the gas's wavelength dependence | 88.2 % | 26.6 | solid argon (χ² per point 1.4), liquid and solid krypton, solid xenon |
| status-quo | (n² − 1)/(n² + 2) keeps it (atom unchanged) | 86.5 % | 55.8 | liquid argon (2.6), liquid xenon |
| newton-emission-refraction | n² − 1 keeps it | 78.0 % | 196 | – |
| non-dispersive-ether | no dispersion | 54.2 % | 4445 | – |

The unchanged-atom transfer overshoots the index at the blue end by 0.4 to 0.8 % of n − 1 in five of the six
cases: the condensed phases disperse less than the gas's resonances, moved bodily into the local-field formula,
would make them. That is what a shift of the resonances to higher energy on condensation does. No row here computes
that shift.
