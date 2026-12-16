#| import math
#| from pe_theory import Abstain, observable
#| TWO_THIRDS = 2.0 / 3.0
#|
#| @observable('orbit.distances_from_periods')
#| def distances_from_periods(inputs, ctx):
#|     periods = inputs['periods_days']
#|     periods = periods if isinstance(periods, list) else [periods]
#|     if any((period <= 0 for period in periods)):
#|         raise Abstain('a period must be positive')
#|     return {'distance': [period ** TWO_THIRDS for period in periods]}
#|
#| @observable('gravity.surface_fall_from_orbit')
#| def surface_fall_from_orbit(inputs, ctx):
#|     radii, period, circumference = (inputs['orbit_radius_in_body_radii'], inputs['orbital_period_s'], inputs['body_circumference_paris_feet'])
#|     if radii < 1 or period <= 0 or circumference <= 0:
#|         raise Abstain('the orbit must lie outside the sphere, and the period and circumference must be positive')
#|     acceleration = 2.0 * math.pi * radii ** 3 * circumference / period ** 2
#|     one_second = 1.0
#|     return {'fall_first_second_paris_feet': 0.5 * acceleration * one_second ** 2}
