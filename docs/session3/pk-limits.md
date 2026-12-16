# pk-limits, session 3: exclusion tests (evals whose published datum is a limit)

Helper pk-limits, 2026-12-16 (UTC). Sources: the `test__` papers of `~/Uploads/01b_arxiv-outsider-toes` and
`01c_arxiv-outsider-toes`, the review papers next to them, and one paper of
`12_arxiv-tabletop-classic-experiments/millikan-fractional-charge` that no eval used. Runs: `./pe run -t <row> -e <eval> --no-board -q -j 1`,
with and without probes; no full run, no board.

## What was built

| eval | datum | how the limit is scored | counted | who answers (last run) |
|---|---|---|---|---|
| `particle/proton-decay-superkamiokande` | Super-Kamiokande, 306 kt·yr: 0 events over 0.61 expected background (e⁺π⁰), 2 over 0.87 (μ⁺π⁰); arXiv:1610.03597 Table I | target = observed − background events; sigma = a Gaussian stand-in for the Poisson likelihood of the count, exact at its 90% point; input = efficiency-weighted exposure in proton-years; χ²/dof band of 2 because the error model is ours | yes | `status-quo` and `standard-model` 0 events, PASS (χ²/dof 0.12); `su5-gut` 6 × 10¹⁰ events, FAIL; `susy-gut` 0.05 events on e⁺π⁰, PARTIAL (μ⁺π⁰ unanswered) |
| `quantum/collapse-radiation-gran-sasso` | germanium detector underground, 1-3.8 MeV, 62 days: 576 counts measured, 506 simulated background; arXiv:2111.13490 | target = 576 − 506 = 70; sigma = √(576 + 506) = 32.9 (the paper's Poisson statistics); default 3 σ rule; input = the Z²-weighted sensitivity a/β and the Debye-Waller factor | yes (reviewer's ruling before any theory ran) | `status-quo`, `quantum-theory` 0, PASS at 2.1 σ; `diosi-penrose` 1.38 × 10⁵, FAIL; `csl` 0.009, PASS at 2.1 σ; `csl-adler` 9.2 × 10⁶, FAIL |
| `particle/neutrality-of-matter-sf6` | the charge of an SF₆ molecule by an acoustic method: ε_q = (−0.1 ± 1.1) × 10⁻²¹ per nucleon; arXiv:1102.2766 | a null with a published value and error: target = 146 ε_q, the paper's error, default 3 σ rule; the headline limit is not scored | yes (reviewer agreed) | `status-quo` 0, PASS at 0.1 σ (derived from anomaly cancellation); `lyttleton-bondi-1959` 2.9 × 10⁵ against −15 ± 161, FAIL |
| `quantum/bell-spins-delft-2015` | the first loophole-free Bell test: 245 trials, eight counts printed in Fig. 4a of arXiv:1508.05949 | not a limit: four correlators with binomial errors on the existing observable `bell.correlations` | no (reviewer's ruling: the weakest of four experiments on an observable already counted; counting it would hand every local row a pass from 245 trials) | the quantum rows PASS (χ²/dof 1.45, ideal singlet); `local-hidden-variables` and the rows that use its bound, `fluid4d` and `asymmetric-tensor-fork` among them, PASS (1.58) |

Typed data, each number with its page: `data/superk-proton-decay-2016/table1.yaml` (66 numbers),
`data/gran-sasso-collapse-radiation/donadi2021.yaml` (12), `data/delft-bell-2015/hensen2015.yaml` (8 counts and the
printed totals that check them), `data/bressi-2011-neutrality/bressi2011.yaml` (9). All four were re-read against
the PDFs by audit-evals-a (review/typed_numbers_checked_3.md) and found identical.

Rows and additive files:

- `theories/status-quo`: `modules/proton_decay.py`, `modules/collapse_radiation.py`, `modules/charge_neutrality.py`
  with their fragments. The first two answer zero, with the chain written in the module (baryon number as an
  accidental symmetry and the anomaly's steps of three; unitary evolution and stationary states). The third
  solves the four anomaly conditions of one generation with exact fractions and gets the charges of proton,
  electron and neutron; it states its one assumption (no right-handed neutrino with a Dirac mass only).
  The parts generator knows the first two; `charge_neutrality` still has to be assigned to `standard-model`.
- `theories/su5-gut`: `modules/proton_decay.py`, fragment, `derivations/proton_lifetime_report.py`, a README section.
- `theories/susy-gut`: `modules/proton_decay.py`, fragment, a README section.
- `theories/diosi-penrose`: `modules/collapse_radiation.py`, fragment, a README section.
- New rows `theories/csl` and `theories/csl-adler` (kind alternative) and `theories/lyttleton-bondi-1959` (kind
  historical), with claims blocks. The last one's only parameter, a charge excess of 2 × 10⁻¹⁸ per nucleon, is
  from memory and marked so; the threshold below which the idea cannot work follows from constants.
- In `su5-gut/theory.yaml` and `diosi-penrose/theory.yaml` only the stale phrases "no eval here" were changed.

## The recipe for a limit, and what it costs

A published limit is a statement about a tail of a likelihood, not a number with an error. The harness scores
numbers with Gaussian errors, two-sided. Both exclusion evals therefore go back to what was counted:

1. **The target is the measured excess**: observed counts minus the expected background. It may be negative.
2. **The input is the exposure** (what converts a theory's rate into expected counts), so a theory answers in
   counts and a theory without the effect answers zero.
3. **The error is the count's own.** For 576 and 506 counts, √(sum). For 0 and 2 counts a Gaussian does not
   exist; the stand-in puts the 90% upper point of the flat-prior Poisson posterior at 1.2816 σ above the
   target, adds the published systematics, and is declared as ours with a χ²/dof band instead of a p-value.
4. **The published limit is a check, never a target.** The proton-decay reduction gives 1.72 × 10³⁴ and
   7.8 × 10³³ years where the paper prints 1.6 × 10³⁴ and 7.7 × 10³³; the radiation reduction gives
   R0 > 0.544 × 10⁻¹⁰ m where the paper prints 0.54 × 10⁻¹⁰ m.

What it costs, said in each eval:

- A passed exclusion test is the cheapest pass there is. The status quo's zero is a constant; the cells show
  consistency with a null. The evals earn their place by the rows they fail.
- Two-sided scoring of a one-sided datum. In the radiation eval the simulated background is a lower bound by
  the authors' own statement, so zero reads 2.1 σ low and an answer near 70 counts would score better than
  zero. That is an artefact, flagged in `theory_laden`; no row lands there.
- The Gaussian stand-in for 0 and 2 events is lenient above the limit (2.8 σ where Poisson says 3.2 σ).
- The error-model episode: for the radiation eval I proposed adding a systematic of 12% of the measured counts
  for unsimulated background and asked the reviewer before running any theory. He refused it: the paper's
  "88% agreement" is 506/576, so the floor would have been the excess itself, an error model set by the datum
  in the status quo's favour. The Poisson error stands, the verdicts are the same, and the refusal is recorded
  in the eval.

## What is honest to claim, and what is not

- **Minimal SU(5) fails on proton decay by many orders of magnitude whichever way its scale is fixed.** The row
  uses its own meeting scale of α₁ and α₂ (1.06 × 10¹³ GeV; lifetime 6.4 × 10²³ years). The historical route,
  fixing the scale from α and α_s, gives 1.5 × 10³⁰ years at two loops, which is what the experimenters quote
  for the model (10^(31±1) years) and would be about 26 000 events. The row does not use that route because
  it would carry the measured α_s, which its other cell is scored on. The rate formula is a dimensional
  estimate adopted from the review (status `postulated`), and no sigma is returned.
- **Supersymmetric unification's cell is not a survival.** Its gauge-boson-mediated lifetime (8 × 10³⁵ years by
  the same estimate) is out of reach of the data. Its dangerous mode, K⁺ν̄ through dimension-five operators, is
  not asked: no search for it with counts is on this machine. The cell reads PARTIAL and the README says so.
- **The parameter-free Diosi-Penrose model fails**, by the experiment its own proponents built. The version with
  a free R0 predicts no number and is not a row's answer.
- **CSL with its standard rate is not tested** by these data (0.009 counts); **with Adler's rate and white noise
  it fails**. The review states the escape (a noise with a frequency cut-off), which is not a row. Two liberties
  are declared in the rows: the review prints the emission formula without 1/r_C², which I put in from
  dimensions, and the application to nuclei as single charges at MeV energies is mine (`stated: false`).
- **The Delft eval separates nothing at three sigma and is shown, not counted.** Quantum theory and a local
  model on the CHSH bound both pass. That is the experiment's own significance (p = 0.039). The quantum pass is
  of an idealization (the ideal singlet's S = 2.82 is 2.0 σ above the data; the paper expected 2.30 ± 0.07 from
  its measured state), as the local pass is of a bound. I had counted it; the reviewer ruled otherwise and I
  agree with his reason.
- **The neutrality eval's error rests on a cancellation** the paper assumes: the two bias polarities give
  +9.1 and −9.3 (× 10⁻²¹), each six sigma from zero, and the result is their half-sum. The published error is
  used; the alternative and what would depend on it are in the eval. The status quo's zero is a derivation
  with real content here (anomaly cancellation), not only a constant.
- Nothing here is a two-sector calculation. The radiation eval is filed under [quantum]: its rival needs
  gravity, electromagnetism and collapse in one formula, the status quo's zero does not.

## What a classical continuum model of space would have to say

- **Proton decay.** If particles are defects or vortices of a medium, the model must say whether the proton's
  defect number is conserved exactly. If it is topological, the answer is zero events and the model owes an
  account of why the universe holds matter and no antimatter. If quark-like and lepton-like defects can turn
  into one another, which any single-medium account of all forces invites, there is a rate, and it has to be
  below about one decay per 10³⁴ proton-years: the model must supply the scale that suppresses it, as grand
  unification had to.
- **Spontaneous radiation.** A medium with classical fluctuations (a noisy ether, zero-point motion taken as
  real classical noise) shakes charges, and shaken charges radiate. The model must show that a crystal in its
  ground state emits fewer than about 170 photons in this experiment, i.e. a rate coefficient κ below
  8 × 10⁻³³ per second per Z² per unit of ln E between 1 and 3.8 MeV. A fluctuation spectrum that is Lorentz
  invariant can avoid net emission; one with a preferred frame or a cut-off length generally cannot, and the
  number follows from that length. A model that makes gravity and quantum behaviour two aspects of one
  medium is in the position of the Diosi-Penrose model and should expect this eval to be its first hurdle.
- **Neutrality of matter.** If charge is a property of defects of a medium (a winding number, a circulation),
  equal and opposite charges of proton and electron to 21 decimal places come for free only if both carry the
  same topological unit; the model must say why a composite of three fractionally charged constituents and an
  elementary lepton share it, which in the Standard Model is the content of anomaly cancellation. A medium in
  which charge is a continuous quantity (a density, a strain) predicts no quantization and fails here unless
  it supplies a reason.
- **The Delft correlations.** A local medium with signals at or below c and freely chosen settings obeys the
  CHSH bound. It passes this eval, because 245 trials cannot exclude the bound, and fails the NIST and Munich
  evals. A continuum model escapes only by being non-local (connections faster than light, declared under
  `ftl`) or by denying that the settings are free, and should say which.

## Surveyed and not built, with the reason

- **Tevatron Higgs exclusion at 170 GeV** (arXiv:0808.0534, in 01c next to the spectral Standard Model). Limits
  only, observed and expected, at ten mass points that share the same events; no counts. A Gaussian could be
  rebuilt from each pair of limits, but the ten are strongly correlated and the correlation would be invented;
  taking the one point at 170 GeV would select it by the theory under test. `particle/higgs-mass` already
  fails that row.
- **The BIG Bell Test** (arXiv:1805.04431): thirteen experiments, each with its own state and statistic; a
  theory needs each apparatus's characterization.
- **Tajmar's gyroscope signals** (gr-qc/0610015, 0806.2271): an unreproduced anomaly, set-up dependent; no
  theory row to face it.
- **Lunar laser ranging** (gr-qc/0411113): already behind `dynamics/llr-nordtvedt` and `dynamics/g-dot`.
- **Torsion and Gravity Probe B** (gr-qc/0608121), **everpresent Λ** (1703.06265), **timescape supernova fits**
  (1706.07236, 2412.15143): model papers or model comparisons, no new datum with counts or errors to type.
- **Wide binaries for quantised inertia** (1908.01434): the wide-binary evals of this session cover the data.
- **Other nucleon-decay modes**: the review hep-ph/0601023 tabulates limits without counts.
- **Free fractional charges in silicone oil** (hep-ex/9910064: 1 anomalous drop in 17.4 mg; hep-ex/0204003: 0 in
  70.1 mg). Counts exist, but no row predicts an abundance of free fractional charges per nucleon (a relic
  abundance of unconfined quarks would be a number from memory with orders of magnitude of spread), and the
  printed limit is not reproduced by the printed sample size (0 drops in 4.5 × 10²² nucleons gives 6.7 × 10⁻²³ at
  95%; the paper prints 1.17 × 10⁻²²). Worth an eval once a row has a number to put against it.

## Harness wish (not asked for tonight; the lead ruled against changing the rule after the numbers were seen)

- `scoring.kind: poisson`: a case carries observed counts and expected background, the theory its expected
  signal, and the score is −2 ln of the likelihood ratio against the best non-negative signal. Exact for
  `particle/proton-decay-superkamiokande` (the counts are in each case's `meta`).
- A one-sided option: a residual is charged only when the prediction exceeds the target. Right for
  `quantum/collapse-radiation-gran-sasso`, where the background is a lower bound.
- A word on the page for PARTIAL cells (one case of an eval answered, one not).

## Data that would let these evals say more (identifiers from memory, to be checked)

- Super-Kamiokande's search for p → K⁺ν̄ with counts and backgrounds per method (2014), and the later e⁺π⁰
  analysis with 450 kt·yr (2020): the first is the mode that tests supersymmetric unification.
- Counts-with-background tables of other exclusion experiments: neutrinoless double beta decay (KamLAND-Zen,
  GERDA), μ → eγ (MEG), the neutron electric dipole moment (a fitted value with an error), WIMP searches (LZ,
  XENONnT event counts in the signal region), LHC superpartner searches as HEPData signal-region yields, monopole
  searches (MACRO). Each becomes an eval of the same shape as the two built here.
- For collapse models: the germanium spectrum of Donadi et al. as a table (it is Fig. 3 in the paper); their
  companion analysis for CSL with the dependence on Z and on the electrons; the MAJORANA Demonstrator's
  low-energy search; the LISA Pathfinder and cantilever heating bounds with their measured noise values.
- For the Delft experiment: the public event record and the second run of 2016; for Vienna 2015, the counts.
