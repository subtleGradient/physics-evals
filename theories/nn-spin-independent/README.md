# nn-spin-independent

The first quantitative theory of neutron–proton scattering, kept here as a famous failure.

**Postulates.**

1. The force between a neutron and a proton has a range much shorter than their
   de Broglie wavelength at the energies considered.
2. It does not depend on the relative orientation of their spins.
3. It has one bound state, the deuteron, at the measured binding energy B_d.

**Consequence.** k cot δ = −γ with ħ²γ²/2μ = B_d, so σ = 4π/(k² + γ²) for every spin
state. One measured input (B_d = 2.224566 MeV, AME2020), no fitted number.

**What happens.** At 1 MeV it gives 1.91 b; the value in `nuclear/np-total-cross-section`
is 4.27 b. Extrapolated to zero energy it gives 4π/γ² = 2.3 b, against 19.6 b from the
effective-range fit to the same data (π(a_s² + 3a_t²) with the fitted a_s, a_t of
`theories/status-quo`). The resolution (Wigner, 1935) was that postulate 2 is false: in the
spin-singlet state the pair has no bound state but a nearly bound one, with a scattering
length four times larger and of opposite sign (fitted here: −23.1 fm against +5.4 fm),
and one collision in four is singlet. The effective-range description in
`theories/status-quo` is that repair, with four fitted numbers.

**Score (2026-12-15).** `nuclear/np-total-cross-section`: FAIL, χ²/dof 3417, closeness 42%
over all 24 energies. On the 11 energies up to 20 MeV: FAIL with closeness 31%, where the
effective-range theory PASSes with closeness 100%. The ratio to the data runs from 0.45
at 1 MeV through 1.0 near 30 MeV to 1.34 at 100–120 MeV and back to 0.88 at 350 MeV: the
agreement near 30 and 300 MeV is a crossing, not a success.

**Scope.** Answers `nn.np_total_cross_section` at every energy asked; above a few tens
of MeV postulate 1 fails as well.

References are cited from memory of the literature (Wigner, Z. Phys. 83, 253 (1933);
Bethe & Peierls, Proc. R. Soc. A 149, 176 (1935)); the papers are not on this machine.
