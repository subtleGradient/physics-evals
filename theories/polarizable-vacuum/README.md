# polarizable-vacuum — gravity as a refractive index of the vacuum

The Dicke (1957) / Puthoff (2002) picture, and before them Wilson (1921): the vacuum is a polarizable
medium, a mass changes its permittivity and permeability, and what general relativity calls curved
space-time is the behaviour of light, rods and clocks in a medium of variable index. It is the oldest
"the vacuum is a dielectric" model that gets the classical tests right, and it has no adjustable number.

**None of the source papers is on this machine.** The postulates below are written from memory of
Puthoff's paper and need checking against it; no number is taken from it (the theory has none).

## Postulates

**P1 — one scalar.** The state of the vacuum at a point is one number K ≥ 1, its index. Permittivity and
permeability are both K times their free-space values: light travels at c/K, and the impedance of the
vacuum (hence the fine-structure constant and charge) is unchanged.

**P2 — matter follows.** Rods shrink as 1/√K, clocks slow as 1/√K, masses grow as K^{3/2}; all bodies
alike. A test particle has the Lagrangian −(mc²/√K) √(1 − K²v²/c²).

**P3 — the field of a mass.** The field equation for K (a non-linear wave equation with the local light
speed c/K, sourced by matter and by the energy of the K field itself) has, around a static spherical
mass, the solution **K = exp(2GM/rc²)**.

## What follows

P1 and P2 together say that measurements made with real rods and clocks see the line element

    ds² = −(1/K) c² dt² + K (dx² + dy² + dz²)  =  −e^{−2U} c² dt² + e^{+2U} dx²,      U = GM/rc²,

the "exponential metric": light moves on its null curves and the Lagrangian of P2 is its geodesic
Lagrangian. So the theory hands one function to `sdk/python/pe_geodesics.py` (A = 1/K, B = K, C = r²K
in the isotropic radius r) and every classical test is computed from it numerically, with no
post-Newtonian expansion.

| observable | status | result |
|---|---|---|
| `orbit.perihelion_advance`, `light.deflection`, `light.shapiro_delay`, `clock.gravitational_redshift` | derived (P1–P3) | as general relativity to first post-Newtonian order (γ = β = 1); the two metrics differ at order U³ in g_tt and U² in g_rr, which is a relative 10⁻⁶ of the effects or less in the solar system |
| `gyro.precession`, geodetic | postulated | parallel transport in the exponential metric (assumes the spin of a body built from such particles is carried that way) |
| `gyro.precession`, frame dragging | abstains | a static scalar has no gravitomagnetic part, and the sources do not treat a rotating mass |
| `bh.shadow_diameter` | derived (P1–P3, continued to r ~ GM/c²) | no horizon (1/K > 0 everywhere); circular light orbit at r = 2GM/c², critical impact parameter 2e GM/c² = 5.437 against √27 = 5.196: a shadow 4.6% larger than Schwarzschild's |
| `orbit.anomalous_acceleration` | derived | 0: the Newtonian limit is GM/r² exactly, the model has no second scale |
| `gw.speed`, `gw.potential_delay` | derived (P3) | waves of K travel at the local light speed c/K, in vacuum and in a potential alike: 0 and 0 |
| `gw.polarization_content` | derived (P1) | **scalar only.** The single gravitational degree of freedom is K; a wave of K has no transverse-traceless part |
| `binary.orbital_decay`, `binary.post_keplerian` | abstains | the sources give the field of one static mass; the two-body problem with strongly self-gravitating bodies and the power radiated in K-waves are not worked out. (A scalar theory generically radiates at monopole and dipole order and at a different quadrupole rate; see `theories/nordstrom` for a scalar theory where that was computed) |
| `freefall.self_gravity`, `gravity.constant_drift`, `gravity.preferred_frame` | abstains | each needs something the sources do not give: the post-Newtonian field of a moving self-gravitating body, the cosmic value of K, the field of a mass moving through the vacuum's rest frame. The last is a real question for the model: the metric is K η + (K − 1/K) u u with u the time direction of the frame in which the vacuum rests, so a preferred frame is built in, and only its gravitational effects (α₁, α₂) could reveal it |
| `lorentz.*` null tests | postulated, calculation **borrowed** from `ether-lorentz` | the model is an ether of Lorentz's kind: light at one speed in the medium's frame, and matter (P2) whose internal forces propagate at that speed, so a moving laboratory finds nothing. Dispersionless by assumption: a real dielectric has structure and a resonance, this one is given none |
| `freefall.eotvos_parameter` | postulated | 0: all masses scale with the same power of K (P2). Asserted; the scoreboard flags it as a null that does not respond to the eval's handle |
| cosmology, galaxies | not implemented | the model makes no statement |

## Scores (2026-12-15)

| eval | verdict | closeness | χ²/dof |
|---|---|---|---|
| gravity/mercury-perihelion | PASS | 100% | 0.02 |
| gravity/solar-light-deflection | PASS | 99.7% | 0.82 |
| gravity/cassini-shapiro-delay | PASS | 100% | 0.44 |
| gravity/gravitational-redshift | PASS | 99.9% | 0.35 |
| gravity/gyroscope-precession | PARTIAL (2 of 3: abstains on frame dragging) | 84.8% | 0.07 |
| gravity/black-hole-shadows | PASS (0.9σ) | 97.2% | 0.98 |
| dynamics/gw170817-speed, gw170817-shapiro-delay (uncounted) | PASS | 99.6%, 99.2% | 1.28 |
| dynamics/solar-system-extra-acceleration | PASS | 100% | 0 |
| dynamics/binary-pulsar-orbital-decay, double-pulsar-post-keplerian, llr-nordtvedt, g-dot, preferred-frame-gravity | abstain | | |
| **lorentz/gw-polarization** | **FAIL (9.0σ)** | 36.8% | 29.9 |
| lorentz/light-speed-isotropy, electron-isotropy, time-dilation-ives-stilwell, vacuum-dispersion-grb | PASS (calculation borrowed from ether-lorentz) | 99.5–100% | 0.07–0.70 |
| lorentz/free-fall-universality | PASS (asserted) | 100% | 0.22 |

Every number of the gravity pack agrees with general relativity's to the digits shown by
`python3 evals/gravity/show_answers.py -t polarizable-vacuum -t status-quo`.

## Known failures and gaps

- **Gravitational-wave polarization: excluded.** The LIGO–Virgo–KAGRA null-stream analysis disfavours
  purely scalar waves against tensor waves at 9σ. A one-scalar medium cannot pass this eval; a tensor
  (shear) degree of freedom is needed, which is the step from this model to `fluid4d` or to general relativity.
- **Frame dragging.** Gravity Probe B measured it (37 ± 7 mas/yr); the model has no statement.
- **Binary pulsars.** Not computed. Expected to be the second killer once someone derives the radiation of K.
- **Strong field.** The exponential metric is not a vacuum solution of Einstein's equations (it is a
  traversable wormhole with a throat at r = GM/c², Boonserm et al. 2018). Its shadow is 4.6% larger than
  Schwarzschild's; the eval's Event Horizon Telescope sizes carry errors of 11% (Sgr A*) and 33% (M87*) and
  do not exclude it (0.9σ here, against 0.6σ for Schwarzschild; Sgr A* alone: +1.2σ against +0.8σ).
- **A preferred frame in the gravitational sector** is built into the metric and has not been computed
  (see the table); the preferred-frame eval is therefore an open question for the model, not a pass.
- The Lorentz-pack passes are by assumption (P2), not by a microscopic calculation; the kinematics is borrowed.

## References

Not on this machine; cited from memory, to be checked:

- H. A. Wilson, Phys. Rev. 17, 54 (1921).
- R. H. Dicke, "Gravitation without a principle of equivalence", Rev. Mod. Phys. 29, 363 (1957).
- H. E. Puthoff, "Polarizable-vacuum (PV) approach to general relativity", Found. Phys. 32, 927 (2002), arXiv:gr-qc/9909037.
- P. Boonserm, T. Ngampitipan, A. Simpson and M. Visser, "Exponential metric represents a traversable
  wormhole", Phys. Rev. D 98, 084048 (2018), arXiv:1805.03781 (title and reference as listed in the
  bibliography of Barceló, Liberati & Visser, gr-qc/0505065, which is on this machine).
