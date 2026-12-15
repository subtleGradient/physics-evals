# dynamics/gw170817-speed

**Question.** Two neutron stars merged in NGC 4993 on 17 August 2017. The last
orbits were recorded as a gravitational wave and, 1.74 s after the end of that
signal, a gamma-ray burst arrived from the same part of the sky. *By what
fraction does the travel time of a gravitational wave per unit distance exceed
that of light?* The theory answers `c_over_vgw_minus_1`.

**Why it is in the suite.** It is the only direct comparison of the speed of
gravity with the speed of light, and it is sharp to fifteen digits because the
race was run over 10^15 light-seconds. A theory in which gravity acts at once
answers −1. A theory in which gravitational disturbances are waves of a medium
whose stiffness is not tied to the light cone answers some number of order one,
or of the order of its coupling constants. Only a theory in which both signals
follow one causal structure answers zero without adjusting anything.

**Data.** One event, one number, typed by the gravity pack from the discovery
paper (arXiv:1710.05834, pages in `data/gravity-tests/gw170817.yaml`):

| quantity | value | where |
|---|---|---|
| arrival delay of the gamma rays | +1.74 ± 0.05 s | abstract, Sec. 4.1 |
| distance used | 26 Mpc (lower end of the 90% interval from the wave amplitude) | Sec. 4.1 |
| assumed emission lag of the gamma rays | 0 to 10 s | Sec. 4.1 |
| published bound | −3×10⁻¹⁵ ≤ (v_gw − c)/c ≤ +7×10⁻¹⁶ | Eq. (1) |
| "exotic" emission window | −100 s to +1000 s | Sec. 4.1 |

**Reduction** (`../_shared.py`, `slowness_window`, `box_as_gaussian`). If the
light left `lag` seconds after the wave and arrived 1.74 s after it, the wave
took `lag − 1.74` s longer over D = 26 Mpc (2.68×10¹⁵ light-seconds):

    c/v_gw − 1 = (lag − 1.74 s) · c / D    ∈  (−0.65, +3.09)×10⁻¹⁵   for lag ∈ (0, 10) s,

which is the published interval with the sign turned (build.py keeps both in
`meta`; a unit test compares them). The scorer needs a Gaussian. We use the mean
and standard deviation of a flat distribution over the window, with the 0.05 s
timing error added: **(+1.22 ± 1.08)×10⁻¹⁵**.

| answer | z | verdict |
|---|---|---|
| 0 (equal speeds) | −1.1 | PASS |
| edge of the published window, −0.65×10⁻¹⁵ or +3.09×10⁻¹⁵ | ∓1.7 | PASS |
| ±1×10⁻¹⁴ | −10, +8 | FAIL |
| −1 (instantaneous) | −9×10¹⁴ | FAIL |

The 1.1 σ that equal speeds pays is an artefact of putting a Gaussian on a box
whose centre is not zero; it is stated in `eval.yaml` and is the same for every
theory that answers zero.

**What it does not test.** The emission window is astrophysics. With the
paper's "exotic" window the allowed range is (−3.8×10⁻¹⁴, +3.7×10⁻¹³); no theory
on the board sits between the two windows. One frequency (100 Hz) and one
distance are asked, so a frequency-dependent speed is sampled at one point.

**Scores** (`python3 evals/dynamics/score_table.py --answers`; full table in [../README.md](../README.md)).
General relativity answers 0 and passes at −1.1 σ (the box-to-Gaussian artefact described above), as do
Nordström's scalar theory, Brans–Dicke, the manuscripts of the asymmetric-tensor model (which state one
wave operator with speed c for gravity and light) and Einstein-aether at c₁₃ = 0. Newton answers −1
(9×10¹⁴ σ). Einstein-aether at its 2008 couplings answers −0.0050 (5×10¹² σ): this eval alone removes it.

**Known weaknesses.** One datum. The target's centre depends on the assumed
window; a hostile reader should replace it by any window they prefer and will
find that only answers between 10⁻¹⁵ and 10⁻¹² change verdict. A null answer is
the cheapest guess here and there is no symmetry-breaking handle: theories that
answer a constant are flagged `insensitive`, which for general relativity is an
accurate description of a wave equation with no scale in it.
