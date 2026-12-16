# 0007 — forking the asymmetric-tensor model
 The owner asked for a fork of Binyamin's model that passes more evals without throwing out its core ideas, every change recorded. The frozen extraction stays on the board; the fork is [theories/asymmetric-tensor-fork](../theories/asymmetric-tensor-fork/) and its README has the table of changes (original verdict, fork verdict, what changed, why it keeps the core, cost). What was tried, in the owner's order:

**Galaxies — what worked.** The text has two zones (Newtonian, then the plug flow v⁴ = a₀GM) and an abrupt switch; every
reading of that switch fails the rotation curves (median χ²/n 5 to 7.5). Replacing the switch by one smooth relation, g⁴
= g_N²(g² + a₀²), with the model's own a₀ = c²/(2πR_h0) = 1.10e-10 m/s² and no new number, takes the rotation curves to
PASS (median 1.85, marginal like mond's, holdout TENSION), the KiDS lensing relation to PASS (one index, that of the
potential that moves matter, instead of the cylindrical index and its shear ring) and the Tully–Fisher relation to a
firm PASS. Four parameter-free forms were compared on the dev split (2 bits charged); the one with the lowest median,
the quadrature form, leaves a constant pull a₀/2 in the solar system and was rejected for the planetary null test. What
did not work: the binned RAR stays failed at the band edge (4.18; the exponential form fitted to those bins by its
authors would pass, and is not adopted), and outer-from-inner with nothing fitted per galaxy.

**Cosmology — what a reading cannot fix.** The CLE Preprint has two distances, r_true = K ln(1+z) and the optical path
r_opt = K[z/2 + ln(2z+1)/4]. With the BAO ruler profiled, what is tested is D_M/D_H; the original's assignment drifts
7–17 % against the measured ratios from z = 0.3 to 2.3 (25σ), the R_h = ct reading (r_true for both) 12 % at the Lyman-α
point (theories/rh-ct), the all-optical reading 40 %. So the fork borrows flat ΛCDM distances from the status quo (code
and Ω_m, flagged on every cell) and keeps one number of his: H₀ = c/R_h0 = 71.4 km/s/Mpc with his fitted K, the radius
that also sets a₀. All twelve cosmology cells pass (the ladder in-sample through K).

**Gravitational waves — a reading that exists.** The author calls the symmetric sector's wave "longitudinal" (scalar
only: excluded at 9σ) but also writes G ≈ Inc(S) for the macroscopic curvature and □S = 0 in vacuum, and his areal
metric is Schwarzschild. The linearized Einstein tensor is the incompatibility operator of the strain, so the vacuum
radiation of that sector is transverse-traceless and the longitudinal part is compatible strain (pure coordinates).
Taking the equation over the word gives tensor modes: PASS, flagged implied (`stated: false`). The same reading gives
the GW170817 potential delay (zero) and, with the status quo's Lense–Thirring module borrowed, the frame-dragging case
of the gyroscope eval (PARTIAL → PASS).

**Particles and atoms — abstain.** α_s = m_ec²/E, a_e = α/2π, the implied Higgs mass v/2 and Bohr's shell formula are
wrong by 18σ to 10¹² and the tensor adds nothing to them; the fork declares those packs out of scope rather than answer.
Coverage falls by six cells; wrong confident answers fall by six.

**Tally** (counted evals the original answered): FAIL → PASS on rotation curves, KiDS lensing, DESI DR2 and DR1, eBOSS,
Pantheon+ nodes, GW polarization; TENSION → PASS on the DES and Union3 nodes; PARTIAL → PASS on the gyroscope; marginal
→ firm on the BTFR; the classical tests unchanged. Every gain in cosmology is borrowed and says so; the gains in
galaxies and waves are the model's own a₀ and tensor, read with one smooth law and one of the author's own equations. A
fork cannot make the optical distance fit BAO, cannot make the rotation-curve pass more than marginal, and cannot derive
the polarization from the tensor; those are the author's to do.
