# sm-muon-hvp-dispersive

The Standard Model's prediction of the muon anomaly has one piece on which the community is split: the
hadronic vacuum polarization at lowest order.

| evaluation | HVP LO × 10¹¹ | total a_μ × 10¹¹ | experiment − theory |
|---|---|---|---|
| lattice QCD average (white paper 2025, Table 1); row `status-quo` | 7132(61) | 116 592 033(62) | +38(63) |
| e⁺e⁻ → hadrons data and a dispersion relation (white paper 2020, as printed in the 2025 paper's Table 33); **this row** | 6931(40) | 116 591 833(42) | +239(44) |

The second line's total is computed by this row from the 2025 white paper's other pieces; the 2020 white
paper's own total, with its own other pieces, was 116 591 810(43) (Table 33).

**What is claimed.** Nothing about nature that the status quo does not claim. The row exists because
choosing the lattice number for the status quo is choosing the comfortable one: the 2025 white paper made
that choice after the CMD-3 measurement of e⁺e⁻ → π⁺π⁻ made the data-driven evaluations inconsistent with
each other (Table 5: the two-pion contribution is 504.5(5.2) × 10⁻¹⁰ from KLOE and 525.9(4.2) × 10⁻¹⁰ from
CMD-3 in the same analysis), and it declined to give a data-driven number at all. The 2020 number is kept
here as it was, as the last consensus data-driven value.

**What is borrowed.** Everything: the code is `theories/status-quo/modules/leptons_g2.py`, the numbers are
typed from the white paper (`data/muon-g2/typed.yaml`, checked against the PDF by
`data/muon-g2/check_typed_numbers.py`). The cell carries its answer in its parameters and is declared
`postulated` and `same_physics_as: status-quo`; it cannot count as something this row adds.

**What fails.** `particle/muon-anomaly`, by 5.4 standard deviations with its own stated uncertainty.
That was "the muon g−2 anomaly" from 2021 to 2025.

**What would settle it.** New e⁺e⁻ → π⁺π⁻ data (the white paper lists BaBar, KLOE, SND, BESIII, Belle II
analyses in progress) and the MUonE experiment, which measures the same vacuum polarization in the
space-like region.
