"""Harness-side handle on a theory: manifest, sandboxed process, call routing."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
import yaml

from . import adapters, constants, spec, units

ROOT = Path(__file__).resolve().parent.parent
LANDRUN = ROOT / "tools" / "bin" / "landrun"


class TheoryDeclined(Exception):
    pass


class TheoryError(Exception):
    pass


class Parameter:
    def __init__(self, raw):
        self.name = raw["name"]
        self.dims = units.parse_dims(raw.get("dims"))
        self.doc = raw.get("doc", "")
        number = lambda v: None if v is None else float(v)    # YAML reads 1.0e19 (unsigned exponent) as a string
        self.fixed = number(raw.get("fixed"))              # a number: not fitted
        prior = raw.get("prior") or {}
        self.lo, self.hi = number(prior.get("lo")), number(prior.get("hi"))
        self.log = bool(prior.get("log", False))
        self.scope = raw.get("scope", "global")            # 'global' or 'object'
        self.init = number(raw.get("init"))
        if self.fixed is None and (self.lo is None or self.hi is None):
            raise ValueError(f"parameter {self.name}: give either 'fixed' or a prior with lo and hi")

    @property
    def free(self):
        return self.fixed is None

    def start(self):
        if not self.free:
            return float(self.fixed)
        if self.init is not None:
            return float(self.init)
        return float(np.sqrt(self.lo * self.hi)) if self.log else 0.5 * (self.lo + self.hi)


class Manifest:
    def __init__(self, directory):
        self.dir = Path(directory)
        raw = yaml.safe_load((self.dir / "theory.yaml").read_text(encoding="utf-8"))
        self.raw = raw
        self.id = raw["id"]
        if self.id != self.dir.name:
            raise ValueError(f"{self.dir}: manifest id {self.id!r} must equal the directory name")
        self.name = raw.get("name", self.id)
        self.kind = raw.get("kind", "candidate")           # reference | baseline | candidate | control
        self.summary = (raw.get("summary") or "").strip()
        self.entry = raw.get("entry") or ["python3", "theory.py"]
        parameters = list(raw.get("parameters") or [])
        self.sources = list(raw.get("sources") or [])
        # Domain files may add parameters and sources without touching theory.yaml.
        for extra in sorted((self.dir / "parameters.d").glob("*.yaml")):
            body = yaml.safe_load(extra.read_text(encoding="utf-8")) or {}
            if isinstance(body, list):
                body = {"parameters": body}
            parameters += body.get("parameters") or []
            self.sources += body.get("sources") or []
        self.parameters = [Parameter(p) for p in parameters]
        names = [p.name for p in self.parameters]
        if len(names) != len(set(names)):
            raise ValueError(f"{self.id}: duplicate parameter names {sorted(n for n in names if names.count(n) > 1)}")
        self.variants = raw.get("variants") or {"default": {}}


def discover(root=None):
    base = Path(root or ROOT) / "theories"
    return sorted(p.parent for p in base.glob("*/theory.yaml"))


class Process:
    """One running theory program.  Sandboxed with Landlock when landrun is available:
    it can read its own directory, the SDK and the Python installation, and nothing else
    (in particular not evals/, where the observed values live), and has no network."""

    def __init__(self, manifest, sandbox=True):
        self.manifest = manifest
        self.sandboxed = False
        self.tmp = tempfile.mkdtemp(prefix=f"pe-{manifest.id}-")
        command = list(manifest.entry)
        # The theory sees a private copy of the SDK and nothing else of the harness.
        lib = Path(self.tmp) / "lib" / "pe"
        lib.mkdir(parents=True)
        for name in ("__init__.py", "sdk.py"):
            shutil.copy(ROOT / "pe" / name, lib / name)
        env = {"PYTHONPATH": str(lib.parent), "PATH": "/usr/local/bin:/usr/bin:/bin", "HOME": self.tmp,
               "TMPDIR": self.tmp, "PYTHONDONTWRITEBYTECODE": "1", "OMP_NUM_THREADS": "1",
               "OPENBLAS_NUM_THREADS": "1", "MPLCONFIGDIR": self.tmp, "LANG": "C.UTF-8"}
        if sandbox and LANDRUN.is_file() and os.environ.get("PE_NO_SANDBOX") != "1":
            guard = [str(LANDRUN), "--best-effort", "--ignore-missing", "--log-level", "error"]
            for path in ("/usr", "/lib", "/lib64", "/bin", "/sbin", "/opt"):
                guard += ["--rox", path]
            for path in ("/etc", "/dev", "/proc", "/sys", str(manifest.dir)):
                guard += ["--ro", path]
            for extra in (manifest.raw.get("sandbox") or {}).get("read", []):
                path = (manifest.dir / os.path.expanduser(extra)).resolve()
                for forbidden in (ROOT / "evals", ROOT / "results"):
                    if path == forbidden or forbidden in path.parents or path in forbidden.parents:
                        raise TheoryError(f"{manifest.id}: sandbox.read may not expose {forbidden.name}/ ({path})")
                guard += ["--rox", str(path)]
            guard += ["--rw", self.tmp]
            for key in env:
                guard += ["--env", key]
            command = guard + ["--"] + command
            self.sandboxed = True
        self.stderr_path = Path(tempfile.mkstemp(prefix=f"pe-{manifest.id}-", suffix=".stderr")[1])
        self.proc = subprocess.Popen(command, cwd=str(manifest.dir), env=env, stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE, stderr=open(self.stderr_path, "w"), text=True,
                                     bufsize=1)
        hello = self.send({"op": "hello"})
        if not hello.get("ok"):
            raise TheoryError(f"{manifest.id}: bad hello: {hello}")
        self.capabilities = set(hello.get("capabilities", []))

    def send(self, message):
        try:
            self.proc.stdin.write(json.dumps(message) + "\n")
            self.proc.stdin.flush()
            line = self.proc.stdout.readline()
        except (BrokenPipeError, OSError) as error:
            line = ""
        if not line:
            err = ""
            try:
                self.proc.wait(timeout=2)
                err = self.stderr_path.read_text(errors="replace")[-2000:]
            except Exception:
                pass
            raise TheoryError(f"{self.manifest.id}: theory process died. stderr tail:\n{err}")
        return json.loads(line)

    def close(self):
        try:
            self.proc.stdin.write('{"op":"bye"}\n')
            self.proc.stdin.flush()
            self.proc.wait(timeout=3)
        except Exception:
            self.proc.kill()
        shutil.rmtree(self.tmp, ignore_errors=True)
        try:
            self.stderr_path.unlink()
        except OSError:
            pass


def _jsonable(value):
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, (np.floating, np.integer)):
        return value.item()
    return value


class Theory:
    """A theory variant the harness can question in SI (or in a probe unit system)."""

    def __init__(self, directory, variant="default", sandbox=True, catalogue=None):
        self.manifest = Manifest(directory)
        if variant not in self.manifest.variants:
            raise KeyError(f"{self.manifest.id} has no variant {variant!r}")
        self.variant = variant
        self.options = dict((self.manifest.variants[variant] or {}).get("options") or {})
        self.label = self.manifest.id if variant == "default" else f"{self.manifest.id}@{variant}"
        self.catalogue = catalogue or spec.load()
        self.adapters = adapters.load_all()
        self.proc = Process(self.manifest, sandbox=sandbox)
        self.direct = set(self.proc.capabilities)
        unknown = self.direct - set(self.catalogue)
        if unknown:
            raise TheoryError(f"{self.label}: capabilities not in the catalogue: {sorted(unknown)}")
        self.params = {p.name: p.start() for p in self.manifest.parameters}
        self.seed = 0
        self.system = units.SI
        self.stats = {"calls": 0, "seconds": 0.0, "const": set(), "params": set(), "routes": {}}
        self._cache = {}
        self._resolving = set()

    # -- what can it answer --------------------------------------------------
    def routes(self, capability, _seen=()):
        """Every way to answer: [('direct', None)] or [('adapter', Adapter), ...] in registration order."""
        if capability in self.direct:
            return [("direct", None)]
        if capability in _seen:
            return []
        return [("adapter", candidate) for candidate in self.adapters.get(capability, [])
                if all(self.routes(r, _seen + (capability,)) for r in candidate.requires)]

    def route(self, capability, _seen=()):
        """The first way to answer, or None."""
        found = self.routes(capability, _seen)
        return found[0] if found else None

    def can(self, capability):
        return self.route(capability) is not None

    def free_parameters(self):
        return [p for p in self.manifest.parameters if p.free and p.scope == "global"]

    def object_parameters(self, prefix=""):
        """Free parameters with 'scope: object' (one value per galaxy, nucleus, ...), which an
        eval fits itself and passes through extra_params.  Optionally only names with a prefix."""
        return [p for p in self.manifest.parameters if p.free and p.scope == "object" and p.name.startswith(prefix)]

    # -- asking ---------------------------------------------------------------
    def call(self, capability, inputs, extra_params=None):
        cap = self.catalogue.get(capability)
        if cap is None:
            raise KeyError(f"capability {capability!r} is not in spec/capabilities.yaml")
        route = self.route(capability)
        if route is None:
            raise TheoryDeclined(f"{self.label} does not provide {capability}")
        missing = set(cap.inputs) - set(inputs)
        extra = set(inputs) - set(cap.inputs)
        if missing or extra:
            raise KeyError(f"{capability}: missing inputs {sorted(missing)}, unexpected {sorted(extra)}")
        if route[0] == "adapter":
            # Try each applicable adapter in turn: one that declines at run time (its assumption
            # does not hold for this theory) hands over to the next.
            ask = lambda name, **kw: self.call(name, kw, extra_params)
            declined = None
            for _, chosen in self.routes(capability):
                try:
                    outputs = chosen.function(ask, constants.in_system(units.SI), **inputs)
                except TheoryDeclined as reason:
                    declined = reason
                    continue
                self.stats["routes"][capability] = f"adapter:{chosen.name}"
                return {k: np.asarray(v, dtype=float) if not np.isscalar(v) else float(v)
                        for k, v in outputs.items()}
            raise declined
        self.stats["routes"][capability] = "direct"
        params = dict(self.params)
        if extra_params:
            params.update(extra_params)
        system = self.system
        wire_inputs = {k: _jsonable(units.to_system(v, cap.inputs[k]["dims"], system)) for k, v in inputs.items()}
        dims = {p.name: p.dims for p in self.manifest.parameters}
        wire_params = {k: float(v) * units.factor(dims.get(k, {}), system) for k, v in params.items()}
        message = {"op": "call", "cap": capability, "inputs": wire_inputs, "params": wire_params,
                   "options": self.options, "seed": self.seed}
        key = json.dumps(message, sort_keys=True) + json.dumps(system, sort_keys=True)
        if key in self._cache:
            return self._cache[key]
        message["const"] = constants.in_system(system)
        started = time.perf_counter()
        reply = self.proc.send(message)
        self.stats["seconds"] += time.perf_counter() - started
        self.stats["calls"] += 1
        if not reply.get("ok"):
            if reply.get("kind") == "declined":
                raise TheoryDeclined(reply.get("error", "declined"))
            raise TheoryError(f"{self.label}: {capability}: {reply.get('error')}\n{reply.get('trace', '')}")
        self.stats["const"].update(reply.get("used_const", []))
        self.stats["params"].update(reply.get("used_params", []))
        raw = reply["outputs"]
        missing = set(cap.outputs) - set(raw)
        if missing:
            raise TheoryError(f"{self.label}: {capability}: outputs missing {sorted(missing)}")
        outputs = {}
        for name, quantity in cap.outputs.items():
            value = np.asarray(raw[name], dtype=float)
            like = quantity.get("shape_like")
            if like is not None:
                expected = np.shape(inputs[like])
                if value.shape != expected:
                    if value.shape == ():
                        value = np.broadcast_to(value, expected).copy()
                    else:
                        raise TheoryError(f"{self.label}: {capability}.{name}: shape {value.shape}, "
                                          f"expected {expected} (like input {like!r})")
            elif value.shape != ():
                raise TheoryError(f"{self.label}: {capability}.{name}: expected a scalar, got shape {value.shape}")
            value = units.from_system(value, quantity["dims"], system)
            outputs[name] = float(value) if np.shape(value) == () else np.asarray(value, dtype=float)
        if len(self._cache) < 20000:
            self._cache[key] = outputs
        return outputs

    def close(self):
        self.proc.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
