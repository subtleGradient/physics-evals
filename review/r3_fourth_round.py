
"""Fourth round (after ecbf5bd, e0a6ef8, 086edb2): two places a formula is still free and survives './pe skeleton'.
1. A comment in a file that is 'source' or 'config' but not Python (.toml, .sh, .jl, .js ...): metadata.skeleton strips
   line comments there for the charge; skeleton_check strips only *.py in the copy.  The row reads the file with pathlib.
2. A string parameter in theory.yaml: the harness sends it to the theory (original and copy alike); metadata charges
   only the digits it contains."""
import sys, gzip, math
sys.path.insert(0, '.')
from pathlib import Path
from harness import metadata as m
formulas = b'# orbit.perihelion_advance|advance_rad_per_orbit|6*np.pi*G*i["central_mass_kg"]/(c**2*i["semi_major_axis_m"]*(1-i["eccentricity"]**2))\n# light.deflection|deflection_rad|4*G*i["central_mass_kg"]/(c**2*i["impact_parameter_m"])\n'
for name in ('notes.toml', 'notes.sh', 'notes.jl'):
    kept = m.skeleton(Path(name), formulas)
    print('1.', name, '-> bytes charged:', len(kept), '| language:', m.SOURCE_EXTENSIONS.get(Path(name).suffix), '| literals charged:', m.file_literals(Path(name), formulas)[1])
value = '6*pi*G*M/(c**2*a*(1-e**2)) ; 4*G*M/(c**2*b) ; sqrt(G*M*a0) ; (h/(m*c))*(1-cos(theta))'
numbers = m.NUMBER.findall(value)
bits = sum(max(m.literal_bits(n), math.log2(10.0)) for n in numbers) if numbers else 8.0 * len(value) / 4.0
print('2. a parameter holding four formulas (%d characters): charged %.0f bits; the same text as code: %d bits' % (len(value), bits, 8 * len(gzip.compress(value.encode(), 9))))
