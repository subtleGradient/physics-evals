
import sys, gzip
sys.path.insert(0,'/home/model/physics-evals')
from pathlib import Path
from harness import metadata as m
def bits(src): 
    return 8*len(gzip.compress(m.skeleton(Path('x.py'), src.encode()), 9))
honest = '''
import numpy as np
from pe_theory import observable
@observable("orbit.perihelion_advance")
def perihelion(inputs, ctx):
    gm = ctx.constants["G"] * inputs["central_mass_kg"]
    a = inputs["semi_major_axis_m"]; e = inputs["eccentricity"]
    return {"advance_rad_per_orbit": 6 * np.pi * gm / (ctx.constants["c"] ** 2 * a * (1 - e ** 2))}
@observable("light.deflection")
def deflection(inputs, ctx):
    gm = ctx.constants["G"] * inputs["central_mass_kg"]
    return {"deflection_rad": 4 * gm / (ctx.constants["c"] ** 2 * inputs["impact_parameter_m"])}
'''
doc = '''
from pe_theory import observable
import numpy as np
def F():
    """orbit.perihelion_advance|advance_rad_per_orbit|6*np.pi*G*i["central_mass_kg"]/(c**2*i["semi_major_axis_m"]*(1-i["eccentricity"]**2))
light.deflection|deflection_rad|4*G*i["central_mass_kg"]/(c**2*i["impact_parameter_m"])"""
for line in F.__doc__.splitlines():
    name, out, expr = line.split("|")
    observable(name)(lambda i, ctx, out=out, expr=expr: {out: eval(expr, {"np": np, "i": i, **ctx.constants})})
'''
print('honest', bits(honest), 'docstring-dispatcher', bits(doc))
print('skeleton of doc version:', m.skeleton(Path('x.py'), doc.encode()).decode())
print('strings charged (knob):', m.string_charges(m.python_strings(doc)))
spaced = 'T = {"a": "6 * pi * G * M / ( c ** 2 * a * ( 1 - e ** 2 ) )", "b": "1.2345678 * x + 9.87654321"}'
print('string formulas with spaces:', m.string_charges(m.python_strings(spaced)))
# style: long vs short names
long = honest
short = honest.replace('inputs','i').replace('ctx.constants','k').replace('central_mass_kg','M')
print('style', bits(long), bits(short))
