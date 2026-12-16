#| import math
#| from pe_theory import Abstain, observable
#|
#| def spherical_bessel_2(x):
#|     return (3.0 / x ** 3 - 1.0 / x) * math.sin(x) - 3.0 * math.cos(x) / x ** 2
#|
#| def spherical_bessel_1(x):
#|     return math.sin(x) / x ** 2 - math.cos(x) / x
#|
#| def flattening_coefficient_index_one():
#|     x = math.pi
#|     j2 = spherical_bessel_2(x)
#|     slope = spherical_bessel_1(x) - 3.0 * j2 / x
#|     return 5.0 / 6.0 * j2 / (j2 + x / 3.0 * slope)
#|
#| def centrifugal_over_gravity(inputs):
#|     rotation, period = (inputs['rotation_period_s'], inputs['satellite_period_s'])
#|     distance = inputs['satellite_orbit_radius_in_planet_radii']
#|     if min(rotation, period) <= 0 or distance <= 1:
#|         raise Abstain('periods must be positive and the satellite outside the planet')
#|     return (period / rotation) ** 2 / distance ** 3
#|
#| @observable('planet.flattening_from_rotation')
#| def flattening_from_rotation(inputs, ctx):
#|     ratio = centrifugal_over_gravity(inputs)
#|     if ratio >= 0.5:
#|         raise Abstain('not a slow rotation: the first-order figure does not apply')
#|     flattening = flattening_coefficient_index_one() * ratio
#|     return ({'flattening': flattening}, {'sigma': {'flattening': ratio * flattening}})
