"""Helpers for the particle-physics fitting scripts (not part of the theory's source).

    from particle_common import context, dev_cases, module

context(theory)   an object with .constants and .parameters exactly as the harness
                  would hand them to the theory (from harness/constants.py and the manifest)
dev_cases(eval)   the dev split of an eval, through ./pe dev-data (never the holdout)
module(theory, name)   the theory's modules/<name>.py, imported
"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))

from harness import constants as harness_constants      # noqa: E402
from harness import theory as harness_theory            # noqa: E402


class Context:
    def __init__(self, constants, parameters):
        self.constants, self.parameters = constants, parameters
        self.outputs, self.calibration = {}, None


def context(theory, **overrides):
    manifest = harness_theory.load_manifest(theory)
    parameters = {entry["name"]: entry["value"] for entry in manifest["parameters"] if "value" in entry}
    parameters.update(overrides)
    return Context(harness_constants.select(manifest["constants"]), parameters)


def dev_cases(eval_id):
    out = subprocess.run([str(ROOT / "pe"), "dev-data", eval_id], capture_output=True, text=True, check=True).stdout
    return json.loads(out)["cases"]


def module(theory, name):
    import pe_theory
    pe_theory._REGISTRY.clear()          # several theories may be loaded in one fitting session
    path = ROOT / "theories" / theory / "modules" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"fit_{theory.replace('-', '_')}_{name}", path)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded
