# particle/three-jet-rate-energy

**What is asked.** With the JADE rule for counting jets at resolution y_cut = 0.08, 22.0 % of the
hadronic events at 34.6 GeV have three jets. What is the percentage at 22, 30, 38 and 44 GeV (JADE at
PETRA) and at the Z resonance (OPAL 1991, L3 1990)? The theory is handed the 34.6 GeV measurement and
no coupling constant.

**Why these data.** A three-jet event is a quark pair plus one radiated quantum, so at a fixed
resolution the fraction of such events follows the strength of the coupling at the collision energy.
The measured fraction falls from 27 % at 22 GeV to 18 % at 91 GeV. A coupling that does not change with
energy predicts a constant; a coupling carried by a neutral quantum (an abelian theory) predicts a
rise. The experiments made the measurement to tell these apart.

| energy, GeV | three-jet fraction, % | source |
|---|---|---|
| 22.0 | 27.1 ± 1.2 | JADE 1988, Table 2 |
| 30.0 | 23.1 ± 1.5 | JADE 1988 |
| 34.6 | 22.0 ± 0.4 | JADE 1988: the reference, an input |
| 38.0 | 22.7 ± 0.9 | JADE 1988 |
| 44.0 | 20.1 ± 0.5 | JADE 1988 |
| 91.2 | 18.27 ± 0.33 | OPAL 1991, Table 1 (E0 scheme) |
| 91.22 | 18.4 ± 0.9 | L3 1990, Table 1 |

(OPAL 1990, a subset of the OPAL 1991 events: 17.5 ± 0.7; shown, not scored.)

**Error model, fixed before any theory was run.** The published error of each point, uncorrelated,
plus the 1.8 % error of the reference point as a fully correlated fractional error on all six numbers.
Nothing is added for hadronisation or for differences between detectors. The verdict is PASS for
p ≥ 0.0027.

**What is theory-laden.** The jet rule was chosen because QCD can be computed for it. The data are
hadron-level: the conversion of quarks and gluons to hadrons changes the jet count by an amount that
falls with energy and is largest at 22 GeV; this is not in the error model and is left to the theory.
The choice of y_cut = 0.08 among the eight published values is ours and was made in advance (reasons in
`eval.yaml`). The Z-pole points have a different mix of quark flavours from the points below.

**Who answers.** The status quo, to lowest order: reference × α_s(E)/α_s(34.6 GeV). The historical
row `fixed-coupling-gluons`: a constant. The historical row `abelian-gluon-model`: a coupling that
grows with energy. All three answers were known in kind to the author (the abstracts state the
outcome); `selected_for` names the rows other than the status quo whose pass was foreseeable.

**Known weaknesses.** Six numbers from three detectors. One value of y_cut. The nature of the JADE
errors is not stated in the record. The test is of the change with energy only; the size of the
three-jet rate itself (which needs the next order of perturbation theory and a hadronisation model to
better than 30 %) is not asked.
