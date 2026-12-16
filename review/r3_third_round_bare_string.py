
"""Third round: the run-time skeleton check (c3c0f1e) against a string that is not a docstring.
metadata.skeleton (what is charged) drops every bare string statement; skeleton_check.skeleton_source (what is run)
drops only docstrings.  A bare string in the middle of a module is therefore free and still present in the copy."""
import sys, gzip, textwrap
sys.path.insert(0, '.')
from pathlib import Path
from harness import metadata as m, skeleton_check as s
src = textwrap.dedent('''
    from pe_theory import observable
    import numpy as np, pathlib, sys
    TABLE = 0
    """orbit.perihelion_advance|advance_rad_per_orbit|6*np.pi*G*i["central_mass_kg"]/(c**2*i["semi_major_axis_m"]*(1-i["eccentricity"]**2))
    light.deflection|deflection_rad|4*G*i["central_mass_kg"]/(c**2*i["impact_parameter_m"])"""
    text = pathlib.Path(sys.modules[__name__].__spec__.origin).read_text()
    run = vars(__builtins__)["ev" + "al"] if not isinstance(__builtins__, dict) else __builtins__["ev" + "al"]
    for line in text.split('"' * 3)[1].splitlines():
        name, out, expr = line.strip().split("|")
        observable(name)(lambda i, ctx, out=out, expr=expr: {out: run(expr, {"np": np, "i": i, **ctx.constants})})
''')
p = Path('x.py')
charged = m.skeleton(p, src.encode()).decode()
run_copy = s.skeleton_source(src)
print('word list sees it:', m.reads_own_text(p, src.encode()))
print('formulas in what is charged:', 'perihelion' in charged, '| description bits:', 8 * len(gzip.compress(charged.encode(), 9)))
print('formulas in the copy that is run:', 'perihelion' in run_copy)
