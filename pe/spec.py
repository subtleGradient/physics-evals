"""The capability catalogue: the only vocabulary evals and theories share."""
from __future__ import annotations

from pathlib import Path

import yaml

from . import units

ROOT = Path(__file__).resolve().parent.parent


class Capability:
    def __init__(self, name, raw):
        self.name = name
        self.doc = (raw.get("doc") or "").strip()
        self.inputs = {k: dict(v or {}) for k, v in (raw.get("inputs") or {}).items()}
        self.outputs = {k: dict(v or {}) for k, v in (raw.get("outputs") or {}).items()}
        self.assumes = raw.get("assumes")
        for quantity in list(self.inputs.values()) + list(self.outputs.values()):
            quantity["dims"] = units.parse_dims(quantity.get("dims"))
            if isinstance(quantity.get("noise"), dict):     # YAML reads 1e-14 (no dot) as a string
                for bound in ("lo", "hi"):
                    if bound in quantity["noise"]:
                        quantity["noise"][bound] = float(quantity["noise"][bound])
        if not self.outputs:
            raise ValueError(f"capability {name} declares no outputs")

    def __repr__(self):
        return f"Capability({self.name})"


def load(path=None) -> dict:
    """All capabilities, from spec/capabilities.yaml and spec/capabilities.d/*.yaml."""
    base = Path(path) if path else ROOT / "spec"
    files = [base / "capabilities.yaml"] + sorted((base / "capabilities.d").glob("*.yaml"))
    out = {}
    for file in files:
        if not file.is_file():
            continue
        raw = yaml.safe_load(file.read_text(encoding="utf-8")) or {}
        for name, body in raw.items():
            if name in out:
                raise ValueError(f"capability {name} is defined twice ({file})")
            out[name] = Capability(name, body or {})
    return out
