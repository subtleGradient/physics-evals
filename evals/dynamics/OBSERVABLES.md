# Observables of the dynamics pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `gw.speed` | `frequency_hz`, `distance_mpc` | `c_over_vgw_minus_1` = c/v_gw − 1 (0: equal speeds; −1: instantaneous action) | dynamics/gw170817-speed |
| `gw.potential_delay` | `gm_m3_s2` (dynamical mass of a galaxy as a point mass), `inner_radius_kpc`, `distance_mpc` (radial path from the distance in to the inner radius) | `gw_minus_light_delay_s` = delay of a gravitational wave by that potential minus delay of light by it, seconds | dynamics/gw170817-shapiro-delay (not counted) |
| `gw.dispersion_amplitude` | `momentum_power` = α in E² = p²c² + A_α p^α c^α for gravitational waves in vacuum | `dispersion_amplitude` = A_α in eV^(2−α) (α = 0: the square of the graviton's rest energy; 0: no dispersion) | dynamics/gw-graviton-mass |
| `gw.ringdown_fundamental_mode` | `detector_frame_total_mass_msun`, `mass_ratio` (secondary/primary), `chi_eff`, `chi_p` (spins from the inspiral) | `f220_hz`, `tau220_ms`: frequency and amplitude e-folding time of the dominant (2,2,0) post-merger mode, detector frame | dynamics/gw250114-ringdown |
| `orbit.anomalous_acceleration` | `gm_m3_s2`, `orbit_radius_m` | `extra_acceleration_m_s2` = acceleration toward the mass minus GM/r², in the theory's Newtonian limit (c → ∞), for a test body at rest near an isolated point mass; positive for an extra pull | dynamics/solar-system-extra-acceleration |
| `binary.orbital_decay` | `orbital_period_d`, `eccentricity`, `projected_semi_major_axis_s`, `periastron_advance_deg_per_yr`, and `einstein_delay_s` (B1913+16) or `shapiro_shape` and `mass_ratio` (J0737−3039A) | `orbital_period_derivative` = dP_b/dt of the orbit in its own frame, from gravity alone (dimensionless) | dynamics/binary-pulsar-orbital-decay |
| `binary.orbital_decay_from_masses` | `pulsar_mass_msun`, `companion_mass_msun` (Kepler masses from optical spectroscopy of the companion and the mass ratio, nominal solar masses), `orbital_period_d`, `companion` ("white dwarf"); circular orbit | `orbital_period_derivative` = dP_b/dt of the orbit in its own frame, from gravity alone (dimensionless) | dynamics/pulsar-white-dwarf-orbital-decay |
| `binary.post_keplerian` | `orbital_period_d`, `eccentricity`, `projected_semi_major_axis_s`, `mass_ratio`, `shapiro_shape` (= sin i) | one per case: `periastron_advance_deg_per_yr`, `einstein_delay_s`, `shapiro_range_s` | dynamics/double-pulsar-post-keplerian |
| `freefall.self_gravity` | `self_energy_fraction_difference` = (U/Mc²)_A − (U/Mc²)_B, `self_energy_weight_ratio` (null handle, 1) | `acceleration_difference` = (a_A − a_B)/a toward a third body, from gravitational self-energy alone = (handle − 1 + η)·(first input) | dynamics/llr-nordtvedt |
| `gravity.constant_drift` | `system` ("earth-moon orbit", "planetary orbits"), `hubble_constant_km_s_mpc` | `gdot_over_g_per_yr` = (dG/dt)/G today, per Julian year | dynamics/g-dot |
| `gravity.preferred_frame` | `regime` ("weak field", "neutron star"), `gravity_to_light_speed_ratio` (null handle, 1) | one per case: `alpha_1`, `alpha_2`, `xi`, the PPN coefficients of Will 2014, Box 2 | dynamics/preferred-frame-gravity |
| `orbit.external_field_quadrupole` | `gm_m3_s2` (the Sun), `external_field_m_s2` (acceleration of the solar system toward the Galactic centre), `galactocentric_distance_kpc` | `quadrupole_q2_s2` = Q2 in Φ = −GM/r − (Q2/2) xⁱxʲ(eᵢeⱼ − δᵢⱼ/3), e toward the Galactic centre, in s⁻² | dynamics/saturn-external-field-quadrupole |

Conventions:

- Binary pulsars: a theory may work in units G = c = 1 with the second as the only unit. The projected
  semi-major axis is already a light travel time, so the masses come out as G m/c³ in seconds and no
  constant of nature is needed. `shapiro_shape` is the timing parameter s; it equals sin i in any theory
  with a logarithmic propagation delay and is offered as sin i to the others.
- `orbit.anomalous_acceleration` is about the Newtonian limit of an isolated mass. Velocity-dependent
  and second-order terms of a metric theory belong to `orbit.perihelion_advance` (gravity pack).
- Null handles follow the Lorentz pack: the handle is 1 in the real world and a theory that derives a
  null responds to it. For α₂ the response is α₂ = 1/r² − 1 (README of dynamics/preferred-frame-gravity).
- A theory returns every output name it finds in the request (`ctx.outputs`).
