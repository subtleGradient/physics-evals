# sm-hvp-lattice-2025

The Standard Model value of the muon anomaly with the hadronic vacuum polarization taken from
lattice QCD (2025 White Paper, as printed in the PDG 2026 review). It is `standard-model`'s calculation
(`theories/standard-model/modules/muon.py`; this row `extends: standard-model`), borrowed unchanged, shown as a row of its own so that it
can stand next to [`sm-hvp-dispersive-2020`](../sm-hvp-dispersive-2020/), which differs in that one
input.

**Computed here:** α/2π; the one-loop weak term. **Quoted:** the QED coefficients of orders 2 to 5,
the two-loop weak term, the hadronic vacuum polarization (lattice) and light-by-light terms, and the
uncertainty. The sum reproduces the review's total, 116 592 033 × 10⁻¹¹, to 1 × 10⁻¹¹.

**What it is not.** It is not a calculation of the hadronic contribution. A pass on
`particle/muon-anomaly` says that the quoted lattice number, added to QED and the weak loops, agrees
with the measurement within the lattice error, which is four times the experimental one.

Out of scope for everything else.
