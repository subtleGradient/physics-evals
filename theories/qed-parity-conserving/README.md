# qed-parity-conserving

Quantum electrodynamics as the whole theory of e⁺e⁻ → lepton pairs: one photon, a vector coupling, parity
conserved, no Z. It has no parameter and answers two observables on the board: the polarisation of taus
produced in e⁺e⁻ annihilation (zero in every angular bin) and the production of muon and tau pairs (the
point cross section 4πα²/3s, no forward-backward asymmetry).

**What is claimed.** Nothing: it is a known-wrong comparator, the theory of lepton-pair production before
neutral currents (1973) and before the interference of the photon with the Z was seen. It calibrates
[`particle/tau-polarisation`](../../evals/particle/tau-polarisation/README.md): the measured forward
hemisphere polarisation is −0.25 ± 0.01 where this row says 0.

**What fails.** `particle/tau-polarisation`, by 46 standard deviations, and
[`particle/lepton-pairs-above-z`](../../evals/particle/lepton-pairs-above-z/README.md), by 51: the measured
cross sections above the Z are 23 to 40% larger and the asymmetry is 0.55 where this row says 0. The zero is a
symmetry statement, so the answer does not respond to the energy or to the bin edges; the harness flags it
`insensitive`, which here is the honest description.

**What is borrowed.** Nothing.
