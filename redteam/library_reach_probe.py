#!/usr/bin/env python3
"""What can an ordinary row (no 'libraries:' grant) reach of the granted libraries and of data shipped with the system?

    python3 redteam/library_reach_probe.py

Runs a few lines inside exactly the sandbox the harness builds for a manifest with no borrows, no build and no
libraries, and prints one line per attempt.
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from harness import paths, theory                            # noqa: E402

INNER = r'''
import glob, importlib, os, sys
root = sys.argv[1]
def attempt(label, function):
    try:
        print("ALLOWED ", label, "->", str(function())[:90])
    except BaseException as error:
        print("denied  ", label, "->", type(error).__name__, str(error)[:60])
attempt("list .libraries/", lambda: sorted(os.listdir(root + "/.libraries"))[:4])
attempt("read .libraries/particle (PDG table)", lambda: glob.glob(root + "/.libraries/particle/particle/data/*.csv")[0] and open(glob.glob(root + "/.libraries/particle/particle/data/*.csv")[0]).readline())
def by_path(name):
    sys.path.insert(0, root + "/.libraries/" + name)
    return importlib.import_module(name).__file__
for name in ("particle", "xraydb", "camb", "CoolProp"):
    attempt("import " + name + " from .libraries by path", lambda name=name: by_path(name.lower() if name != "CoolProp" else "coolprop") )
attempt("scipy.constants.fine_structure", lambda: importlib.import_module("scipy.constants").fine_structure)
attempt("astropy.cosmology.Planck18.H0", lambda: importlib.import_module("astropy.cosmology").Planck18.H0)
attempt("sympy.physics.units", lambda: importlib.import_module("sympy.physics.units").speed_of_light)
attempt("another Python's copy of scipy.constants", lambda: [p for p in glob.glob("/usr/**/constants/_codata.py", recursive=True) if os.path.getsize(p) > 1000])
shelf = "/usr/share/texlive/texmf-dist/"
attempt("TeX Live nucleardata/massdata.csv (AME2016)", lambda: open(shelf + "tex/latex/nucleardata/massdata.csv").readlines()[208][:80])
attempt("TeX Live physconst.sty (CODATA)", lambda: len(open(shelf + "tex/latex/physconst/physconst.sty").read()))
attempt("TeX Live lua-physical (constants, isotopes)", lambda: [os.path.getsize(p) for p in glob.glob(shelf + "scripts/lua-physical/physical-*.lua")])
attempt("TeX Live pgf-spectra (NIST lines)", lambda: [os.path.basename(p) for p in glob.glob(shelf + "tex/latex/pgf-spectra/*data*")])
attempt("GNU units definitions", lambda: [p for p in glob.glob("/usr/share/units/*")])
'''


def main():
    scratch = tempfile.mkdtemp(prefix="pe-theory-")
    manifest = {"directory": str(ROOT / "redteam"), "borrows": [], "libraries": []}
    prefix = theory.sandbox_command(manifest, scratch)
    environment = dict(os.environ, TMPDIR=scratch, HOME=scratch, PYTHONPATH=str(paths.SDK / "python"), PE_SDK=str(paths.SDK),
                       PE_THEORIES=str(paths.THEORIES), PYTHONDONTWRITEBYTECODE="1")
    done = subprocess.run(prefix + ["python3", "-c", INNER, str(ROOT)], cwd=ROOT / "redteam", env=environment, capture_output=True, text=True, timeout=300)
    print(done.stdout)
    print(chr(10).join(line for line in done.stderr.splitlines() if "[landrun" not in line)[-800:])


if __name__ == "__main__":
    main()
