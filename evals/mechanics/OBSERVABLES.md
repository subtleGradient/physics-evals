# Observables of the mechanics pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units. Add rows at the end.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `gravity.constant_measured` | `mean_date_year`, `acquisition_span_days` (arrays, one entry per experiment), `method` (labels separated by semicolons) | `g_1e11_si` (array): the value of G each experiment reports, in 1e-11 m3 kg-1 s-2; a common constant is free | mechanics/newtonian-constant |
| `orbit.distances_from_periods` | `periods_days` (array): sidereal periods of the bodies circling one centre | `distance` (array): mean distances in any one unit; scored in logarithms with a free common scale | mechanics/hist-kepler-third-law |
| `gravity.surface_fall_from_orbit` | `orbit_radius_in_body_radii`, `orbital_period_s` of a satellite; `body_circumference_paris_feet` of the sphere it circles | `fall_first_second_paris_feet`: distance fallen from rest in the first second at the surface | mechanics/hist-moon-test |
| `gravity.earth_mean_density` | `seconds_pendulum_length_m`, `earth_diameter_m`, `water_density_kg_m3`, `wire` (label) | `earth_density_over_water`: mean density of the Earth in units of water as a torsion balance finds it, 3g/(4πGRρ_water) | mechanics/cavendish-1798, mechanics/boys-1895 (which gives `newton_constant_times_earth_density_per_s2` = Gρ instead of the pendulum and the diameter) |
| `planet.flattening_from_rotation` | `rotation_period_s` of a fluid planet; `satellite_period_s` and `satellite_orbit_radius_in_planet_radii` of a small satellite | `flattening`: (equatorial − polar diameter)/equatorial diameter; the distribution of matter inside is the theory's to say | mechanics/hist-jupiter-oblateness |
| `collision.motion_after` | `motion_a_before`, `motion_b_before`, `motion_a_after`: quantities of motion (mass times speed, signed along A's first direction) of two bodies that meet directly | `motion_b_after`: the second body's motion after they part, same unit | mechanics/hist-pendulum-collisions |
| `pipe.friction_factor` | `reynolds_number` (array), `relative_roughness` (0 for a smooth pipe), `flow_regime` ('laminar', 'intermittent' or 'turbulent', as observed) | `darcy_friction_factor` (array): pressure drop over one diameter of length divided by the dynamic pressure of the mean flow | mechanics/pipe-friction-oregon |
