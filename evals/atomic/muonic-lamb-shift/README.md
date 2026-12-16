# atomic/muonic-lamb-shift

**Question.** A negative muon is bound to a nucleus of given charge, mass and rms charge radius, the
radius having been measured with electrons. How far does the 2P₁/₂ level lie above the 2S₁/₂ level?

**Why this eval.** A muon orbits 207 times closer to the nucleus than an electron, inside the cloud of
virtual electron–positron pairs that screens the nuclear charge. The 2S–2P splitting of a muonic atom is
therefore 99.5% vacuum polarization, a pure loop effect, measured by laser spectroscopy to a part in 10⁵;
and the remaining 2% is the size of the nucleus. A theory without vacuum polarization gives the wrong sign.
A theory with it has to say what radius the muon sees, and the question gives the radius that electrons
see. When the first measurement came out in 2010 the standard calculation with the electron-based proton
radius missed by 0.3 meV, seven standard deviations: the "proton radius puzzle". The eval asks that
question for the proton, the deuteron and the helion, with every independent electron-based radius in the
sources at hand.

**Not counted.** The electron-based proton radii that are the inputs of the three hydrogen cases disagree
among themselves (Mainz 2010 and PRad 2019 by 3.0 standard deviations), so a theory that ties the muonic
shift to the electron radius cannot pass every case, and the verdict depends on which radius is asked. The
eval is shown as the record of the proton-radius puzzle, with the case list and the verdict as they fell
on the first run. A four-case version without the two scattering radii (status quo: PASS, 2.2σ) was
drafted after that run and withdrawn on review before it was committed: dropping, after seeing the
result, the cases that the status quo fails would have favoured the row named in `selected_for`.

**Data.** Measured Lamb shifts (CREMA collaboration, Paul Scherrer Institute): μH 202.3706(23) meV and
μD 202.8785(34) meV (CODATA 2022, Table XIV), μ³He⁺ 1258.598(48) meV (arXiv:2305.11679, Eq. 14). Radii
from electron data, all typed with page and printed string in
[`data/muonic-atoms/typed.yaml`](../../../data/muonic-atoms/typed.yaml):

| case | nucleus | radius in the question (fm) | from |
|---|---|---|---|
| muH-scattering-mainz2010 | p | 0.879(8) | e–p scattering, Mainz A1 2010 (stat 5, syst 4, model 2, group 4 in quadrature) |
| muH-scattering-prad2019 | p | 0.831(14) | e–p scattering at very small angles, PRad 2019 (stat 7, syst 12) |
| muH-spectroscopy-2022 | p | 0.8529(43) | H and D spectroscopy, CODATA 2022 adjustment without muonic data |
| muD-scattering | d | 2.130(10) | e–d scattering |
| muD-spectroscopy-2022 | d | 2.1362(63) | D spectroscopy alone, CODATA 2022 (no muonic data, no isotope shift) |
| muHe3-scattering | ³He | 1.973(14) | e–³He scattering, world data (Sick 2014) |

The muonic ⁴He⁺ measurement (1378.521(48) meV) is typed but is not a case: no electron-based α-particle
radius is in the sources at hand. It is one of the two unscored off-grid questions.

**Error model (fixed before any theory was run).**

    σ² = σ_exp² + (2 C₀ r σ_r)²,    C₀ = −(Zα)⁴ m_r³/12  (−5.1975, −6.0732, −102.52 meV/fm²)

The first term is the published error of the muonic measurement. The second carries the published error of
the radius in the question into the answer with the leading finite-size slope. It dominates every case
(0.04 to 0.26 meV for hydrogen and deuterium against 0.002 to 0.003 measured; 5.7 meV for helium-3 against
0.05), so this eval tests the splitting at 2 to 13 parts in 10⁴ for H and D and 0.5% for helium-3, not at
a part in 10⁵. That is the honest precision of the forward question: nobody knows these radii from electrons
any better. A theory's own stated uncertainty (for the status quo: the nuclear two-photon exchange) is added
by the harness.

**Results (2026-12-15, the day the eval was added).** Residual = measured − predicted, meV.

| case | status-quo | residual | in σ | qed-muonic-leading-order | residual |
|---|---|---|---|---|---|
| muH-scattering-mainz2010 | 202.026 | +0.345 | **4.8** | 200.99 | +1.38 |
| muH-scattering-prad2019 | 202.455 | −0.084 | 0.7 | 201.42 | +0.95 |
| muH-spectroscopy-2022 | 202.262 | +0.109 | 2.8 | 201.23 | +1.14 |
| muD-scattering | 202.786 | +0.093 | 0.4 | 200.08 | +2.80 |
| muD-spectroscopy-2022 | 202.624 | +0.254 | 1.6 | 199.92 | +2.96 |
| muHe3-scattering | 1257.40 | +1.19 | 0.2 | 1242.79 | +15.8 |
| all six | χ² = 34.5 | | 4.6σ, TENSION; closeness 94.1% | | 41.9σ FAIL; with its own ±0.73%: 1.8σ PASS; closeness 71.4% |

- `status-quo` uses E = E_QED + C r² + E_NS with the three numbers per nucleus typed from CODATA 2022
  (Table XV) and CREMA 2023 (Eq. 16). **The cell carries those numbers.** It computes the two leading terms
  itself (205.0074 of 206.0344 meV and −5.1975 of −5.2259 meV/fm² in μH;
  [`derivations/leptons_muonic_lamb_shift.py`](../../../theories/status-quo/derivations/leptons_muonic_lamb_shift.py)).
  Its misfit is the proton radius puzzle as it stands in these sources: 4.8σ against the Mainz scattering
  radius, 2.8σ against today's hydrogen spectroscopy, none against PRad. With the 2010-era spectroscopic
  radius 0.8764(89) fm (Pohl et al. 2016, Eq. 19; not a case, its lines are contained in the 2022 value) the
  same calculation gives 202.049 meV, a 4.0σ miss. The whole table is printed by
  [`derivations/leptons_muonic_cases.py`](../../../theories/status-quo/derivations/leptons_muonic_cases.py).
- [`qed-muonic-leading-order`](../../../theories/qed-muonic-leading-order/README.md) is those two leading
  terms and nothing typed. It is low by 0.5 to 1.3%, more than the eval's errors and less than the one power
  of α it states as its truncation.

**What is honest to claim.** The standard theory, given electron-based radii, reproduces the three muonic
Lamb shifts to 0.2% or better, and for the proton the electron-based radii do not agree among themselves
well enough to say more. Not honest: "the puzzle is solved" (the Mainz case stands at 4.8σ in this table;
the community's view that its extrapolation is at fault is a view about that experiment, not a
measurement), or "the puzzle kills the Standard Model" (PRad and the newer spectroscopy agree with the
muonic value).

**Who is favoured by this eval existing.** Theories in which a nucleus has one charge radius for every
probe and that contain QED vacuum polarization: the status quo. The eval was added knowing its answers
(`selected_for`). A theory with a muon-specific force would be tested here and could do better on the
Mainz case only by doing worse on the others.

**Known weaknesses.**

- The error of the radius is carried with the leading slope (see `theory_laden`).
- The three proton cases share one muonic measurement and the two deuteron cases another; their errors are
  negligible beside the radius terms.
- The spectroscopic proton radius is a CODATA adjustment whose input errors were expanded by 1.7; its
  2.8σ would be larger with the unexpanded errors.
- The status-quo cell is typed theory. What this repository computes by itself is the second row.

**Selftest (2026-12-15).** noise: FAIL. oracle: PASS at 100%, caught (lookup-like; carries 140 bits to
match 74). Mutation detected. Provenance verified.
