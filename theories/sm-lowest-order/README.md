# sm-lowest-order

The Standard Model with the radiative corrections switched off. Not a rival
theory: a control. Wherever this fails and `status-quo` passes, the difference
is a loop correction that experiment has resolved, and the size of the failure
is the size of that correction.

| observable | what is computed | what is left out (and therefore measured by the eval) |
|---|---|---|
| `collider.r_ratio` | 3 × Σ Q_q² over open flavours | gluon radiation (+α_s/π ≈ 4–10%), Z exchange (+10–50% at 50–64 GeV) |
| `qcd.alpha_s_running` | one-loop running from a fitted α_s(M_Z) | the two-loop term of the β function |
| `particle.mass` (W only) | M_W²(1 − M_W²/M_Z²) = πα/(√2 G_F) with α = α(0) | running of α to M_Z (Δα ≈ 6%), the top-quark loop (Δρ ≈ 1%) |
| `lepton.anomalous_magnetic_moment` | α/2π | two loops and beyond (−0.15% for the electron), mass-dependent and hadronic terms |
| `decay.leptonic_rate` | G_F² m⁵/(192π³) × phase space | the photonic correction (−0.42%) |

**Parameters.** One fitted number, `alpha_s_mz` (its own one-loop fit on the dev
split of `particle/alpha-s-running`; see `derivations/fit_alpha_s.py`). Measured
thresholds as in `status-quo`. `HBAR_GEV_S` in the module is ħ in GeV·s, exact
in the SI; it is a literal and is charged as one.

**Known failures** are the point; see the scoreboard.
