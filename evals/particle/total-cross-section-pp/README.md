# particle/total-cross-section-pp

**Question.** How likely are two protons, or a proton and an antiproton, to
interact at all at centre-of-mass energy √s? The theory is told the pair and
the energies and returns the total cross section in millibarn.

**Why this eval.** It is the most basic number about the strong interaction at
high energy, and the Standard Model cannot calculate it: the consensus is a
parametrization. That makes it a fair fight. Any theory with a picture of what a
proton is — a size, an opacity, a way the size grows with energy — can enter,
and the status quo has to declare its six fitted numbers like everyone else.

**Data.** The PDG 2022 compilation ([provenance](../../../data/pdg-hadronic-2022/PROVENANCE.md)):
289 pp and 444 p̄p points from 1954 to 2019. Used: √s ≥ 5 GeV, one value per
group and energy, 169 points in eleven cases.

| case | √s | points | split |
|---|---|---|---|
| `pp-5-10gev`, `pp-10-20gev`, `pp-20-63gev` | 5–63 GeV | 37 + 21 + 37 | dev |
| `pp-cosmic-argo` | 86–386 GeV | 5 | dev |
| `pbarp-5-10gev`, `pbarp-10-23gev`, `pbarp-isr` | 5–63 GeV | 28 + 11 + 6 | dev |
| `pbarp-spps` | 540–900 GeV | 6 | dev |
| `pbarp-tevatron` | 1.8 TeV | 3 (E710, CDF, E811) | **holdout** |
| `pp-lhc` | 2.76, 7, 8, 13 TeV | 6 (TOTEM ×4, ATLAS-ALFA ×2) | **holdout** |
| `pp-cosmic-above-1tev` | 6–95 TeV | 9 | **holdout** |

**The holdout is by energy, not by hash.** A parametrization fitted below 1 TeV
is judged on what it says at the Tevatron, the LHC and beyond: an extrapolation
over a factor of fourteen in √s. This is close to the historical situation: the
COMPETE fits from which the PDG form descends were made before the LHC ran
(they did use the Tevatron points, which are held out here).

**What was left out.**

- √s < 5 GeV (350 points): resonance structure; also the lower limit of the PDG fits.
- 18 repeated entries (13 pp, 5 p̄p): where a first author or collaboration
  appears more than once at one energy, only the entry with the smallest relative
  error is kept. This removes the 1973 and 1976 CERN–Rome ISR values in favour
  of 1978, Carroll 1974 in favour of 1976 and 1979, two of the three TOTEM
  values at 7 TeV, one of two at 8 TeV, and the second of two TOTEM values at
  13 TeV (110.6 mb is kept, 109.5 mb dropped; same paper, same error).

**Cross-check against a primary source.** TOTEM's own HEPData record for 7 TeV
(INSPIRE 1220862, Table 5, in the owner's upload `26_hepdata-extra-2/`, not
vendored) gives σ_tot = 98.58 mb with systematic components 0.84, 0.59, 1.98 and
0.10 mb, 2.23 mb in quadrature. The PDG row kept here reads 98.58 mb ± 2.3%.
They agree. No other row was checked against its paper.

**Scoring.** χ² in log₁₀ σ with statistical and systematic errors in quadrature
and no correlations, which is the convention of the PDG's own fits and is only
indicative: the verdict is a band (PASS χ²/point ≤ 2, TENSION ≤ 4).

**Results (2026-12-15).**

| theory | free numbers | verdict (all) | dev χ²/151 | holdout χ²/18 | of which LHC χ²/6 | σ_pp at 13 TeV |
|---|---|---|---|---|---|---|
| status-quo: log² s + constant + two Regge powers | 6 fitted | PASS | 134 | 22.7 | 13.8 | 106.1 mb |
| regge-simple-pole: X s^ε + Y s^−η (Donnachie–Landshoff form) | 5 fitted | TENSION (holdout: FAIL) | 178 | 348 | 317 | 93.4 mb |
| asymmetric-tensor, newton | | ABSTAIN | | | | |

TOTEM measured 110.6 ± 3.4 mb at 13 TeV.

**What the eval can and cannot tell apart** ([`checks/alternative_forms.py`](checks/alternative_forms.py);
every form refitted on the dev split):

| form | free | dev χ²/151 | holdout χ²/18 | σ_pp(13 TeV) |
|---|---|---|---|---|
| log² s + const + two Regge powers (PDG form) | 6 | 134.0 | 22.7 | 106.1 mb |
| log² s + const + one Regge exponent | 5 | 134.8 | 26.7 | 104.7 mb |
| power s^ε + two Regge powers | 6 | 134.3 | 23.3 | 107.3 mb |
| power s^ε + one Regge exponent (Donnachie–Landshoff) | 5 | 177.8 | 348.1 | 93.4 mb |
| constant + two Regge powers (pomeron intercept exactly 1) | 5 | 2973 | 17715 | 41.1 mb |

Read plainly: a cross section that tends to a constant is dead already below
1 TeV. Between "squared logarithm" and "small power" **this eval does not
decide**: with two free subleading exponents the power law extrapolates to the
LHC as well as the logarithm does. What fails is the economical five-parameter
Donnachie–Landshoff form, whose single meson exponent drags the pomeron power
down to 0.073; the five-parameter logarithmic form does not have that problem.
The scoreboard entry for `regge-simple-pole` is that specific form.

**Known weaknesses.**

- Collider values rest on the optical theorem and on ρ; cosmic-ray values on
  Glauber theory and shower Monte Carlo (`theory_laden`).
- The holdout is internally inconsistent at the 2–3σ level: CDF against E710 and
  E811 at 1.8 TeV (80.0 ± 2.2 against 72.8 ± 3.1 and 71.4 ± 2.4 mb), TOTEM
  against ATLAS-ALFA at 8 TeV (102.9 ± 2.3 against 96.1 ± 0.9 mb). No
  single-valued curve can get χ² below 17 on the seven points at 1.8, 7 and
  8 TeV (7.7 + 1.5 + 7.9 from the three disagreements alone); the reference
  fit's 22.7 for all 18 holdout points is close to that floor.
- The PDG file is the 2022 edition: the ATLAS-ALFA measurement at 13 TeV is not
  in it.
- Uncorrelated errors overstate the weight of the precise fixed-target series,
  whose points share a normalization.
- The dedup rule is ours; the PDG fits keep every row.
- The meaning of the file's `W` flag could not be established from the files on
  this machine.

**Selftest (2026-12-15).** noise: FAIL, closeness 1%, χ²/dof ≈ 9 × 10⁴. oracle:
PASS at 100% and flagged `lookup-like`. Mutation detected (χ²/dof 7.1).
