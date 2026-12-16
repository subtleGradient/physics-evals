# scalar-gluon-model (historical, known wrong)

**What it is.** The quantum that quarks radiate has spin 0 and a Yukawa coupling. This was the live
alternative when three-jet events were discovered; the experiments compared the sharing of energy
among the three jets with both hypotheses and excluded it.

**Postulated.** The spin and the coupling of the quantum; quarks couple to the Z as in the Standard
Model.

**Derived here.** `collider.three_jet_energy_sharing`: the two tree diagrams are evaluated with
explicit Dirac matrices. For the vector part of the decaying current the result is the classic
formula x_g²/((1 − x_q)(1 − x_q̄)). For the axial part, which carries about three quarters of the Z's
coupling to quarks, the traces give x_g²/((1 − x_q)(1 − x_q̄)) − 2 − 2x_g. This second form was found
here and is verified against the traces at every call; it has not been compared with the LEP papers,
which are not on this machine, so the observable is marked `stated: false`.

**What fails.** The one eval it answers (numbers in the commit message and on the board).

**Out of scope.** Everything else. The running of a Yukawa coupling, which would let it answer
`particle/three-jet-rate-energy`, is not worked out.

**Borrowed.** Nothing; the Dirac-trace code is the same as in `theories/status-quo/modules/qcd_three_jet.py`
(written by the same hand on the same evening) with a different vertex.
