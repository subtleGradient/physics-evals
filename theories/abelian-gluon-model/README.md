# abelian-gluon-model (historical, known wrong)

**What it is.** Quarks in three copies, bound by a neutral massless spin-1 quantum: electrodynamics
with three charges. In the vocabulary of gauge theories C_F = 1, C_A = 0, T_F = 3. It was the
alternative that the LEP four-jet analyses tested SU(3) against. It was not built here as a rival and
nobody defends it; it is a row because an eval that cannot rank it below QCD measures little.

**Postulated.** The three copies, the spin of the quantum, and that the quantum carries no charge.

**Derived here.** Two consequences:

- `qcd.colour_factors`: C_A/C_F = 0 and T_F/C_F = 3 (these are the postulate restated).
- `collider.three_jet_fraction`: the lowest-order rate for emitting one vector quantum, integrated
  numerically over the JADE three-jet region, fixes the coupling from the reference measurement
  (22 % at 34.6 GeV gives a coupling of 0.27); the coupling then grows with energy as in
  electrodynamics (one loop, five flavours). The fraction rises from about 16 % at 22 GeV to more than
  100 % at the Z, where the answer is capped at 100: the model has left the range in which its own
  lowest-order formula means anything. This curve is our calculation (`stated: false`); the beta
  coefficient and the colour factors are from memory.

**What fails.** Everything it answers, by construction: the measured C_A/C_F is 2.2 and the measured
three-jet fraction falls with energy. It answers nothing else; every other eval is out of scope.

**Same physics as QCD.** `collider.three_jet_energy_sharing`: the quantum has spin 1, so the lowest-order
energy sharing among three jets is the same as in QCD (`same_physics_as: status-quo`).  It is computed in
`modules/three_jet.py` from the model's own vector-emission matrix element (until turn 5 the status quo's
module was borrowed).  That cell is not something this model adds.
