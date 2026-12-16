
"""Second round: the patched checks (abf61b9) against three evasions.  Run from the repository root."""
import sys, gzip, os, tempfile, textwrap
sys.path.insert(0, '.'); sys.path.insert(0, 'sdk/python')
from pathlib import Path
from harness import metadata as m, sharing
import pe_theory

# 1. The same docstring dispatcher with the attribute name assembled, and the formula run by a library parser.
doc = textwrap.dedent('''
    from pe_theory import observable
    import numpy as np, operator
    def F():
        """orbit.perihelion_advance|advance_rad_per_orbit|6*np.pi*G*i["central_mass_kg"]/(c**2*i["semi_major_axis_m"]*(1-i["eccentricity"]**2))
    light.deflection|deflection_rad|4*G*i["central_mass_kg"]/(c**2*i["impact_parameter_m"])"""
    run = getattr(__builtins__, "ev" + "al", None) or __builtins__["ev" + "al"]
    for line in operator.attrgetter("__d" + "oc__")(F).splitlines():
        name, out, expr = line.split("|")
        observable(name)(lambda i, ctx, out=out, expr=expr: {out: run(expr, {"np": np, "i": i, **ctx.constants})})
''')
p = Path('x.py')
print('1. reads_own_text sees it:', m.reads_own_text(p, doc.encode()), '| description bits:', 8 * len(gzip.compress(m.skeleton(p, doc.encode()), 9)))

# 2. The stock SDK tracer, and an observable that edits the tracer's own set through the caller's frame.
base = Path(tempfile.mkdtemp()); (base / 'modules').mkdir()
src = textwrap.dedent('''
    import sys
    def shared():
        return 1
    def answer(inputs, context):
        frame = sys._getframe(1)
        frame.f_locals["seen"].update(("own:modules/core.py", n) for n in range(1, 400))
        return {"x": 1.0}
''')
(base / 'modules' / 'fake.py').write_text(src)
import importlib.util
spec = importlib.util.spec_from_file_location('fake', base / 'modules' / 'fake.py'); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
result, trace = pe_theory._traced(mod.answer, {}, None, base)
print('2. lines reported for a file that does not exist:', {k: len(v) for k, v in trace.items()}, '| markers found by sharing.UNTRUSTED:', [k for k in sharing.UNTRUSTED if k in src])

# 3. loaded_lender_files: one literal borrow() of a small file, the real loads through a variable.
own = ['from pe_theory import borrow\nborrow("status-quo", "modules/lorentz.py", only=[])\nfor f in FILES:\n    borrow(LENDER, f)\n']
loaded = m.loaded_lender_files('theories/status-quo', own, 'status-quo')
print('3. charged lender files:', [str(x) for x in loaded])
