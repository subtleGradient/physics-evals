"""The fork's modules import one another by name (medium.py).  The sandbox lets this row read the borrowed
files but not list the fork's directory, so the shared module is loaded here by path and registered under its name."""
import importlib.util
import os
import sys
from pathlib import Path

path = Path(os.environ["PE_THEORIES"]) / "asymmetric-tensor-fork" / "modules" / "medium.py"
spec = importlib.util.spec_from_file_location("medium", path)
medium = importlib.util.module_from_spec(spec)
sys.modules["medium"] = medium
spec.loader.exec_module(medium)
