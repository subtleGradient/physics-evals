# Observables of the dynamics pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `gw.speed` | `frequency_hz`, `distance_mpc` | `c_over_vgw_minus_1` = c/v_gw − 1 (0: equal speeds; −1: instantaneous action) | dynamics/gw170817-speed |
| `orbit.anomalous_acceleration` | `gm_m3_s2`, `orbit_radius_m` | `extra_acceleration_m_s2` = acceleration toward the mass minus GM/r², in the theory's Newtonian limit (c → ∞), for a test body at rest near an isolated point mass; positive for an extra pull | dynamics/solar-system-extra-acceleration |
| `binary.orbital_decay` | `orbital_period_d`, `eccentricity`, `projected_semi_major_axis_s`, `periastron_advance_deg_per_yr`, and `einstein_delay_s` (B1913+16) or `shapiro_shape` and `mass_ratio` (J0737−3039A) | `orbital_period_derivative` = dP_b/dt of the orbit in its own frame, from gravity alone (dimensionless) | dynamics/binary-pulsar-orbital-decay |
| `binary.post_keplerian` | `orbital_period_d`, `eccentricity`, `projected_semi_major_axis_s`, `mass_ratio`, `shapiro_shape` (= sin i) | one per case: `periastron_advance_deg_per_yr`, `einstein_delay_s`, `shapiro_range_s` | dynamics/double-pulsar-post-keplerian |
