# Observables of the gravity pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `orbit.perihelion_advance` | `semi_major_axis_m`, `eccentricity`, `orbital_period_s` (no mass: Kepler's third law supplies GM) | `advance_arcsec_per_century` | gravity/mercury-perihelion |
| `light.deflection` | `gm_m3_s2`, `observer_distance_m`, `elongation_deg` (static observer, source at infinity, apparent angle from the centre of the body) | `deflection_arcsec` (shift of the apparent direction away from the body) | gravity/solar-light-deflection |
| `light.shapiro_delay` | `gm_m3_s2`, `emitter_distance_m`, `reflector_distance_m`, `impact_parameter_near_m`, `impact_parameter_far_m` | `delay_change_us` (round-trip light time at the near geometry minus the far one, beyond the Euclidean change) | gravity/cassini-shapiro-delay |
| `clock.gravitational_redshift` | `gm_m3_s2`, `lower_radius_m`, `upper_radius_m` (static clocks) | `fractional_frequency_shift` = ν_upper/ν_lower − 1 | gravity/gravitational-redshift |
| `gyro.precession` | geodetic case: `gm_m3_s2`, `orbit_radius_m` (circular orbit); frame-dragging case: also `gyro_declination_deg`, `spin_angular_momentum_per_mass_m2_s` (polar orbit, axis in the orbital plane) | one per case: `geodetic_mas_per_yr` or `frame_dragging_mas_per_yr` | gravity/gyroscope-precession |
| `bh.shadow_diameter` | `theta_g_uas` = GM/(c²D) from stellar or gas dynamics far from the hole | `shadow_diameter_uas` | gravity/black-hole-shadows |
| `gravity.yukawa_strength` | `range_m` (the range λ asked about), `min_separation_m`, `max_separation_m` (the window of the experiment) | `yukawa_strength` = summed strength α of every correction exp(−r/λᵢ) to the Newtonian potential with λᵢ ≥ `range_m`, in units of the Newtonian potential (0: exact inverse-square law) | gravity/short-range-inverse-square |

Conventions shared by the pack, chosen so that every input is a coordinate-free statement:

- **Masses** enter as GM in m³/s², the far-field (Kepler) value. No eval of this pack needs G.
- **Positions** are *areal* radii: circumference/2π of the sphere through the point. A theory whose
  metric is written in another radial coordinate converts; `pe_geodesics` does it for any static metric.
  In the solar system the difference between coordinates is GM/c² (1.5 km for the Sun), which matters
  only for the Shapiro delay.
- **Light rays** are labelled by their impact parameter at infinity (angular momentum over energy, times
  c) or by the angle at which a static observer sees them.
- **Times** are those of a distant static clock; angles per Julian year or century.
- A theory that gives the static field as a metric ds² = −A c²dt² + B dr² + C dΩ² answers all six from
  one function: see [sdk/python/pe_gravity.py](../../sdk/python/pe_gravity.py) (`register`) and
  [sdk/python/pe_geodesics.py](../../sdk/python/pe_geodesics.py). A theory that is not a metric theory
  implements the observables directly (see `theories/newton/modules/gravity.py`).
- `gyro.precession` is asked with one output per case; a theory returns whichever of the two names it
  finds in `ctx.outputs` and may abstain on the other.
