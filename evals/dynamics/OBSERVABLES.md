# Observables of the dynamics pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `gw.speed` | `frequency_hz`, `distance_mpc` | `c_over_vgw_minus_1` = c/v_gw − 1 (0: equal speeds; −1: instantaneous action) | dynamics/gw170817-speed |
| `orbit.anomalous_acceleration` | `gm_m3_s2`, `orbit_radius_m` | `extra_acceleration_m_s2` = acceleration toward the mass minus GM/r², in the theory's Newtonian limit (c → ∞), for a test body at rest near an isolated point mass; positive for an extra pull | dynamics/solar-system-extra-acceleration |
