#| import math
#| from pe_theory import observable
#|
#| def newton_acceleration(ctx, mass_kg, distance_m):
#|     return ctx.constants['G'] * mass_kg / distance_m ** 2
#|
#| @observable('gravity.constant_measured')
#| def constant_measured(inputs, ctx):
#|     scale = 100000000000.0
#|     count = len(inputs['mean_date_year'])
#|     return {name: [ctx.constants['G'] * scale] * count for name in ctx.outputs}
#|
#| @observable('gravity.earth_mean_density')
#| def earth_mean_density(inputs, ctx):
#|     if 'newton_constant_times_earth_density_per_s2' in inputs:
#|         density = inputs['newton_constant_times_earth_density_per_s2'] / ctx.constants['G']
#|         return {'earth_density_over_water': density / inputs['water_density_kg_m3']}
#|     half_period_s = 1.0
#|     g = math.pi ** 2 * inputs['seconds_pendulum_length_m'] / half_period_s ** 2
#|     radius = inputs['earth_diameter_m'] / 2.0
#|     unit_density_gravity = newton_acceleration(ctx, 4.0 / 3.0 * math.pi * radius ** 3, radius)
#|     return {'earth_density_over_water': g / unit_density_gravity / inputs['water_density_kg_m3']}
