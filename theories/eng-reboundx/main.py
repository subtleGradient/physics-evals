#!/usr/bin/env python3
"""Adapter entry point.  The harness starts this with the system python3; the library lives in the
virtualenv .venv-eng at the root of the repository (docs/ENGINEERING.md says how it was made), so the
first thing done here is to start again under that interpreter.  Without the virtualenv the modules
cannot import the library and every question is declined with that reason."""
import os
import sys
from pathlib import Path

VENV = Path(__file__).resolve().parents[2] / ".venv-eng"
if (VENV / "bin" / "python").exists() and Path(sys.prefix).resolve() != VENV.resolve() and not os.environ.get("PE_ENG_REEXEC"):
    os.environ["PE_ENG_REEXEC"] = "1"
    site = VENV / "lib" / f"python{sys.version_info.major}.{sys.version_info.minor}" / "site-packages"
    # REBOUNDx was built from source; its shared object looks for REBOUND's next to it through the loader path.
    os.environ["LD_LIBRARY_PATH"] = str(site) + os.pathsep + os.environ.get("LD_LIBRARY_PATH", "")
    os.execv(str(VENV / "bin" / "python"), [str(VENV / "bin" / "python"), str(Path(__file__).resolve())])

from pe_theory import serve

if __name__ == "__main__":
    serve()
