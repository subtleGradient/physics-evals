# superfluid-dark-matter — Berezhiani & Khoury's dark-matter superfluid

Dark matter that is a medium: a light boson that Bose-condenses inside galaxies. Where it is
superfluid its phonons couple to ordinary matter and add a MOND-like force; where it is not (clusters,
the early universe, the neighbourhood of a star) it is ordinary cold dark matter. Gravity itself is
general relativity.

**The paper (L. Berezhiani and J. Khoury, Phys. Rev. D 92, 103510, 2015) is not on this machine.**
Everything attributed to it below, the form of the Lagrangian and the three numbers, is written from
memory and is marked. What can be computed from the recalled Lagrangian is computed in this
repository and agrees with one recalled formula and disagrees with another (see "Checks of memory").

## Postulates (from memory of the paper)

**S1 — a condensate.** Dark matter is a boson of mass m ~ eV. In galaxies it is a superfluid whose
phonons θ have, in units ħ = c = 1, the Lagrangian P(X) = (2Λ(2m)^{3/2}/3) X√|X|, with X the chemical
potential less m times the Newtonian potential and the kinetic energy of the flow.

**S2 — phonons pull on baryons.** Coupling −α (Λ/M_Pl) θ ρ_b. Around baryons the phonon equation is
∇·(2Λ|∇θ|∇θ) = αΛρ_b/M_Pl, and the force on a baryon is **√(a0 g_N)** in spherical symmetry, with
a0 = α³Λ²/M_Pl. It *adds* to the Newtonian pull of the baryons and of the condensate.

**S3 — not on light.** Photons do not couple to the phonons. A lens is made of mass only.

**S4 — elsewhere.** General relativity; cold dark matter on cosmological scales; no coherent condensate,
hence no phonon force, close to a star.

## What is computed here

- From S1 at rest: n = dP/dX, ρ = mn, so **P = ρ³/(12Λ²m⁶)**, a polytrope of index 1/2. A static halo
  is the Lane–Emden sphere of that index (integrated numerically in `modules/medium.py`): finite
  radius R = 2.75 × its scale length, central density 1.84 × the mean, a nearly flat core.
- From S2: g = g_N + √(a0 g_N) inside the condensate (r < R), applied point by point to the Newtonian
  field of the visible matter, as `mond` applies its law.
- A galaxy: baryons + phonon force + G M_condensate(<r)/r².
- A lens: baryonic point mass + condensate, projected (thin lens, general-relativistic deflection).

| observable | status | what enters |
|---|---|---|
| `galaxy.rotation_curve`, `galaxy.tully_fisher` | postulated | S1, S2 and a halo mass (below) |
| `galaxy.radial_acceleration` | postulated | S2 only: g_bar + √(a0 g_bar); the condensate's gravity depends on the galaxy, not on g_bar, and is 3% of V² at the last measured point of the median SPARC galaxy |
| `lensing.galaxy_acceleration` | postulated | S3: baryons + condensate mass, no phonon term |
| `lensing.mass_ratio` | abstains | see below |
| `orbit.anomalous_acceleration` | postulated | S4: the paper's argument that the phonon force is absent in the solar system; then general relativity with Λ (borrowed) |
| cosmology (8 observables), Lorentz pack (6), gravity pack (6), the rest of the dynamics pack (`gw.speed`, binary pulsars, self-gravity, constancy of G, preferred frames) | **borrowed from `status-quo`** | S4: the model is general relativity plus cold dark matter there. These rows are status-quo's rows; they are on the board to show coverage, not as successes of this model |

**Choices the source does not make, or that had to be made for want of the source:**

1. *The halo mass of a galaxy.* Taken from the abundance matching that `status-quo` uses (Genzel et al.
   2020, Eq. A13), on the ground that the model's dark matter clusters as cold dark matter. All of it
   is put in the zero-temperature condensate; there is no normal-phase envelope outside R. The eight
   numbers of that relation are re-declared in this theory's manifest (a borrowed module runs with the
   borrower's parameters) and checked against status-quo's by `derivations/check_borrowed_numbers.py`.
2. *No finite-temperature correction* to the phonon Lagrangian (the later papers add one; not on this machine).
3. *The condensate is not deformed* by the baryons inside it.
4. *Strong lenses.* In an elliptical the stars feel the phonon force and light does not, so the
   lensing-to-dynamical mass ratio is below 1 by roughly 1/(1 + √(a0/g_N)) at the Einstein radius: tens
   of per cent if the condensate survives there, nothing if it does not. The eval gives σ* and the
   redshift only; the theory abstains rather than pick a radius and a survival criterion.

## Numbers

| name | value | status | source |
|---|---|---|---|
| `m_eV` | 0.6 | postulated | fiducial value of the paper, **from memory, to be checked** |
| `Lambda_meV` | 0.2 | postulated | fiducial value of the paper, **from memory, to be checked** |
| `a0_m_s2` | 1.2e-10 | postulated | the canonical MOND value (Brouwer et al. 2021, Sect. 2.3, on this machine), to which the paper sets α³Λ²/M_Pl (**that it does so is from memory**); implies α = 2.52 |
| `upsilon_scatter_dex` | 0.1 | measured | SPARC paper; prior of the one stellar scale fitted per galaxy when calibration data are offered |
| `Omega_m`, `H0_km_s_mpc`, `N_eff`, `n_s`, eight `smhm_*` | as status-quo | fitted there | copied; they serve the borrowed modules |

None of the three numbers of the medium is fitted to anything in this repository.

## Checks of memory ([derivations/condensate_and_terms.py](derivations/condensate_and_terms.py), output alongside)

- Recalled: "α ≈ 0.86 (Λ/meV)^{−2/3}". Computed from a0 = α³Λ²/M_Pl with the reduced Planck mass: 0.863. Agrees.
- Recalled: "R ≈ 45 kpc (M/10¹² M☉)^{1/5} (m/eV)^{−6/5} (Λ/meV)^{−2/5}", i.e. 158 kpc for the fiducial values.
  Computed from P = ρ³/(12Λ²m⁶) and the Lane–Emden sphere: 35.8 kpc and **125.8 kpc**. The exponents
  agree; the prefactor differs by 1.2574 = π^{1/5} to four digits, i.e. by a factor π somewhere in the
  mass–radius relation, in the paper or in my memory of it. The implementation uses what it computes.
  **This needs the paper.**

## Scores (2026-12-15, `./pe run -t superfluid-dark-matter`, probes on)

| eval | verdict | closeness | χ²/dof | median case χ²/n | holdout χ²/dof |
|---|---|---|---|---|---|
| galaxies/sparc-rotation-curves | TENSION | 90.3% | 5.76 | 2.26 | 4.28 |
| galaxies/kids-lensing-rar | **FAIL (16.8σ)** | 69.4% | 13.2 | | |
| galaxies/slacs-light-vs-matter | abstain | | | | |
| galaxies/sparc-outer-from-inner (uncounted) | TENSION | 79.4% | 10.2 | 2.79 | 9.75 |
| galaxies/sparc-rar-binned (uncounted) | PASS (0.9σ) | 91.5% | 1.10 | | |
| galaxies/sparc-btfr (uncounted) | TENSION | 85.7% | 2.80 | 1.42 | 2.89 |
| dynamics/solar-system-extra-acceleration | PASS (postulated; borrowed value) | 100% | 0 | | |
| cosmology/* (borrowed) | as status-quo: all PASS except shoes-distance-ladder, TENSION 3.9σ | | | | |
| gravity/* (6), lorentz/* (6), dynamics/gw170817-speed, binary pulsars, llr-nordtvedt, g-dot, preferred-frame-gravity (borrowed) | as status-quo: PASS | | | | |

Fitted degrees of freedom on outer-from-inner: declared 1 per galaxy, measured 0.88.

## Known failures

- **Weak lensing: excluded as implemented.** Photons see only mass, and the condensate's mass has a flat
  core. Inside the condensate (36–80 kpc) the predicted 4GΔΣ is 0.25–0.35 of the measured one; near its
  edge (100–160 kpc) it overshoots for the heavier samples; beyond it there is nothing but a point
  mass, where the data keep the slope of an isothermal sphere. The measured lensing relation looks
  like the kinematic one, which is what a force that does not act on light cannot give. This
  depends on choice 1 (no envelope). Mistele, McGaugh & Hossenfelder (2023), "Superfluid dark matter in
  tension with weak gravitational lensing data", treat the halo more freely and reach the conclusion
  in their title (cited in arXiv:2310.15248, which is on this machine; their paper is not).
- **Rotation curves: tension, caused by the halo it must also carry.** On the dev split the pooled χ²/n
  is 6.4 (median galaxy 2.26) with all three terms and 4.9 (median 2.22) with baryons and phonon force
  only; the abundance-matching halo of a massive spiral is 10¹³ M☉ and its condensate adds up to a fifth
  of V² at the last point. The same shows in Tully–Fisher (2.8 against 1.6 for the phonon law alone,
  as `verlinde-emergent` evaluates it with a slightly smaller a0). A lighter halo would help
  rotation curves and hurt lensing.
- **The additive form.** g = g_N + √(a0 g_N) does not switch off at high acceleration: at Saturn it
  would be 9 × 10⁻⁸ m/s². The model passes `dynamics/solar-system-extra-acceleration` only by S4, the
  argument that the condensate is destroyed near a star, which is recalled, not derived, here. Whether
  the same argument removes the force inside the Einstein radius of an elliptical decides the SLACS eval.
- Every pass outside the galaxies pack is borrowed, and the borrowing is charged: the scoreboard adds status-quo's 581 literal bits to this theory's knob bits (761 in all).

## References

- L. Berezhiani and J. Khoury, "Theory of dark matter superfluidity", Phys. Rev. D 92, 103510 (2015), arXiv:1507.01019 — not on this machine.
- L. Berezhiani, B. Famaey and J. Khoury, JCAP 09 (2018) 021, arXiv:1711.05748 — not on this machine; not implemented.
- T. Mistele, S. McGaugh and S. Hossenfelder, JCAP 2023, 004, arXiv:2303.08560 — reference [35] of arXiv:2310.15248 (on this machine).
- M. M. Brouwer et al., arXiv:2106.11677 (on this machine); R. Genzel et al., arXiv:2006.03046 (on this machine), through `theories/status-quo`.
