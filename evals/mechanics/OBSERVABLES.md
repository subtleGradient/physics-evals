# Observables of the mechanics pack

Units are in the field names. Distances of the Moon test are in Paris feet because the source is; no conversion is
needed to answer.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `orbit.distance_from_period` | `system` (label: jupiter, saturn, sun), `observer` (label), `periods_days` (array: sidereal periods of the bodies circling one centre) | `log10_distance` (array): log10 of the mean distance of each body from the centre, in any unit (one additive constant per case is profiled out) | mechanics/principia-third-law |
| `gravity.surface_fall_from_orbit` | `orbit_radius_in_body_radii`, `orbital_period_s` (sidereal), `body_circumference_paris_feet` | `fall_in_first_second_paris_feet`: distance a body released at rest at the surface falls in its first second | mechanics/moon-test |
| `gas.sound_speed` | `gas` (label: air), `pressure_pa`, `density_kg_m3` | `sound_speed_m_s` | mechanics/sound-speed-air |
| `gravity.body_mean_density` | `seconds_pendulum_length_m` (surface gravity is π² times this, per s²), `body_mean_diameter_m`, `water_density_kg_m3`; the constant of gravitation is forbidden | `mean_density_over_water` | mechanics/cavendish-earth-density-1798 |

Conventions:

- `orbit.distance_from_period` asks only for ratios of distances within one system. A theory that can give absolute
  distances (from a mass) may return them; the constant is removed in scoring.
- `gas.sound_speed` differs from `fluid.sound_speed` of the matter pack in what is given: there the measured heat
  capacities are inputs and the question is an identity of thermodynamics; here only pressure and density are given
  and the theory must supply what it knows about the gas.
