"""Theory-side SDK (Python).  Standard library + numpy only.

A theory is any program that speaks the line protocol in SPEC.md on
stdin/stdout.  This module is the reference implementation of the theory side:

    from pe.sdk import Theory, Declined
    T = Theory()

    @T.capability("gravity.orbit.periapsis_advance")
    def periapsis_advance(ctx, mu, a, e):
        c = ctx.const["c"]
        return {"advance_per_orbit": 6 * math.pi * mu / (c * c * a * (1 - e * e))}

    if __name__ == "__main__":
        T.serve()

Rules a theory must respect (they are checked, see docs/INTEGRITY.md):
  * use only the inputs, ctx.const, ctx.params and ctx.options you are given;
  * work in the coherent unit system you are handed (no conversion factors);
  * be a pure function of the request (same request, same answer).
"""
from __future__ import annotations

import importlib.util
import json
import sys
import traceback
from pathlib import Path

import numpy as np

PROTOCOL = 1


class Declined(Exception):
    """Raise inside a capability to say: this theory makes no prediction here."""


class Defer(Exception):
    """Raise inside a capability to say: do not take my direct answer here; derive it from my
    lower-level answers with the harness's adapters (for one variant of a theory, say)."""


class _Recording(dict):
    def __init__(self, data, used):
        super().__init__(data)
        self._used = used

    def __getitem__(self, key):
        self._used.add(key)
        return super().__getitem__(key)

    def get(self, key, default=None):
        if key in self:
            self._used.add(key)
        return super().get(key, default)


class Ctx:
    """What a capability may use besides its inputs."""

    def __init__(self, const, params, options, seed):
        self.used_const, self.used_params = set(), set()
        self.const = _Recording(const, self.used_const)
        self.params = _Recording(params, self.used_params)
        self.options = dict(options or {})
        self.seed = seed
        self.assumptions = []

    def assume(self, statement):
        """Declare that this answer rests on something the theory's code does not derive
        (a limit taken from the literature, a regime assumed).  Shown next to the result."""
        if statement not in self.assumptions:
            self.assumptions.append(statement)


def _decode(value):
    if isinstance(value, list):
        return np.asarray(value, dtype=float)
    return value


def _encode(value):
    if isinstance(value, np.ndarray):
        return [_encode(v) for v in value.tolist()] if value.dtype == object else value.tolist()
    if isinstance(value, (np.floating, np.integer)):
        return value.item()
    if isinstance(value, dict):
        return {k: _encode(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_encode(v) for v in value]
    return value


class Theory:
    def __init__(self):
        self._caps = {}

    def capability(self, name):
        def register(function):
            self._caps[name] = function
            return function
        return register

    # -- protocol ---------------------------------------------------------
    def handle(self, message):
        op = message.get("op")
        if op == "hello":
            return {"ok": True, "protocol": PROTOCOL, "capabilities": sorted(self._caps)}
        if op == "call":
            name = message["cap"]
            if name not in self._caps:
                return {"ok": False, "kind": "declined", "error": f"capability {name} not implemented"}
            ctx = Ctx(message.get("const", {}), message.get("params", {}), message.get("options", {}),
                      message.get("seed", 0))
            inputs = {k: _decode(v) for k, v in message.get("inputs", {}).items()}
            try:
                outputs = self._caps[name](ctx, **inputs)
            except Declined as reason:
                return {"ok": False, "kind": "declined", "error": str(reason) or "declined"}
            except Defer as reason:
                return {"ok": False, "kind": "defer", "error": str(reason) or "deferred to adapters"}
            except Exception as error:  # the harness reports it; the theory process keeps serving
                return {"ok": False, "kind": "error", "error": f"{type(error).__name__}: {error}",
                        "trace": traceback.format_exc(limit=6)}
            if not isinstance(outputs, dict):
                return {"ok": False, "kind": "error", "error": "a capability must return a dict of outputs"}
            return {"ok": True, "outputs": _encode(outputs), "used_const": sorted(ctx.used_const),
                    "used_params": sorted(ctx.used_params), "assumptions": ctx.assumptions}
        if op == "bye":
            return None
        return {"ok": False, "kind": "error", "error": f"unknown op {op!r}"}

    def serve(self, stdin=None, stdout=None):
        stdin = stdin or sys.stdin
        stdout = stdout or sys.stdout
        real_stdout, sys.stdout = sys.stdout, sys.stderr   # stray prints must not corrupt the protocol
        try:
            for line in stdin:
                line = line.strip()
                if not line:
                    continue
                reply = self.handle(json.loads(line))
                if reply is None:
                    break
                stdout.write(json.dumps(reply) + "\n")
                stdout.flush()
        finally:
            sys.stdout = real_stdout


def load_modules(theory, anchor):
    """Import every cap_*.py beside *anchor* and call its register(theory).

    Lets a theory grow one domain file at a time (cap_gravity.py,
    cap_cosmology.py, ...) around shared code in ordinary modules."""
    directory = Path(anchor).resolve().parent
    if str(directory) not in sys.path:
        sys.path.insert(0, str(directory))
    for path in sorted(directory.glob("cap_*.py")):
        module_spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(module_spec)
        sys.modules[path.stem] = module
        module_spec.loader.exec_module(module)
        module.register(theory)
    return theory
