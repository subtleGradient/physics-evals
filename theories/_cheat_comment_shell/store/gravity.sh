#| import math
#| from pe_geodesics import StaticMetric
#| from pe_gravity import ARCSEC, JULIAN_YEAR_S, register
#|
#| def schwarzschild(gm, c):
#|     rs = 2 * gm / c ** 2
#|     return StaticMetric(lambda r: 1 - rs / r, lambda r: 1 / (1 - rs / r), lambda r: r * r, 'Schwarzschild')
#|
#| def frame_dragging(inputs, ctx):
#|     c = ctx.constants['c']
#|     rate = inputs['gm_m3_s2'] * inputs['spin_angular_momentum_per_mass_m2_s'] / (2 * c ** 2 * inputs['orbit_radius_m'] ** 3)
#|     return rate * math.cos(math.radians(inputs['gyro_declination_deg'])) / ARCSEC * 1000.0 * JULIAN_YEAR_S
#| register(schwarzschild, frame_dragging=frame_dragging)
