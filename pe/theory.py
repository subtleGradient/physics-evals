"""Harness-side handle on a theory: manifest, sandboxed process, call routing."""
from __future__ import annotations

import json
import os
import select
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
        if self.fixed is None and not self.lo < self.hi:
            raise ValueError(f"parameter {self.name}: prior needs lo < hi (a single value is 'fixed')")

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


# What a theory cannot see is not counted, and everything it can see is counted (pe/metrics.py
# uses the same rule): documentation and the manifest stay outside the sandbox.
UNSTAGED = {"README.md", "NOTES.md", "theory.yaml", "parameters.d", "docs", "__pycache__"}
ALLOWED_EXTRA_READS = {"spec"}        # and only for the named controls (the noise theory reads the catalogue)
CONTROL_IDS = {"noise", "lookup", "lookup-smart"}
REPLY_TIMEOUT = float(os.environ.get("PE_REPLY_TIMEOUT", "900"))    # seconds a theory may take per question

CODATA_STUB = '''"""Masked by the physics-evals sandbox: theories get measured constants from ctx.const only."""
physical_constants = {}
_obsolete_constants = {}
_aliases = {}
class ConstantWarning(DeprecationWarning):
    pass
def value(key):
    return float("nan")
def unit(key):
    return ""
def precision(key):
    return float("nan")
def find(sub=None, disp=False):
    return []
__all__ = ["physical_constants", "value", "unit", "precision", "find", "ConstantWarning"]
'''

CANARY = r'''
import json, os, socket, sys
leaks = []
for path in sys.argv[1:]:
    try:
        os.listdir(path) if os.path.isdir(path) else open(path).read(1)
        leaks.append("read " + path)
    except OSError:
        pass
try:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.sendto(b"x", ("192.0.2.1", 9))
    leaks.append("udp send")
except OSError:
    pass
if os.getppid() not in (0, 1) and os.path.exists("/proc/%d/cmdline" % os.getppid()) and os.getpid() > 50:
    leaks.append("sees host processes")
print(json.dumps(leaks))
'''

_canary_cache = {}


def staged_files(directory):
    """The files of a theory that are copied into its sandbox, relative to its directory."""
    directory = Path(directory)
    out = []
    for path in sorted(directory.rglob("*")):
        relative = path.relative_to(directory)
        if relative.parts[0] in UNSTAGED or any(part.startswith(".") or part == "__pycache__" for part in relative.parts):
            continue
        if path.is_symlink():
            raise TheoryError(f"{directory.name}: symbolic links are not allowed in a theory directory ({relative})")
        if path.is_file():
            out.append(relative)
    return out


def _hidden_paths():
    paths = ["/usr/share"] if Path("/usr/share").is_dir() else []
    try:
        import sympy
        units_dir = Path(sympy.__file__).parent / "physics" / "units"
        if units_dir.is_dir():
            paths.append(str(units_dir))
    except Exception:
        pass
    return paths


def _scipy_codata():
    try:
        import scipy.constants
        path = Path(scipy.constants.__file__).parent / "_codata.py"
        return path if path.is_file() else None
    except Exception:
        return None


class Process:
    """One running theory program, confined.

    The theory's files (minus documentation and manifest) are copied to a staging directory
    and the program is started inside a bubblewrap container: new mount, network, IPC and PID
    namespaces, in which only the system libraries, the staged copy, a private copy of the SDK
    and a private /tmp exist.  The repository, the data and the home directory are not there to
    be read; there is no network and no view of other processes.  Without bubblewrap the
    Landlock wrapper landrun is used (files only); without either the theory runs unconfined
    and is reported as such.  A canary checks on every start that the confinement holds."""

    def __init__(self, manifest, sandbox=True):
        self.manifest = manifest
        self.sandboxed, self.sandbox, self.leaks = False, "none", []
        self.tmp = tempfile.mkdtemp(prefix=f"pe-{manifest.id}-")
        stage = Path(self.tmp) / "stage"
        home = stage / "theories" / manifest.id
        home.mkdir(parents=True)
        for relative in staged_files(manifest.dir):
            (home / relative).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(manifest.dir / relative, home / relative)
        lib = stage / "lib" / "pe"
        lib.mkdir(parents=True)
        for name in ("__init__.py", "sdk.py"):
            shutil.copy(ROOT / "pe" / name, lib / name)
        for extra in (manifest.raw.get("sandbox") or {}).get("read", []):
            path = (manifest.dir / extra).resolve()
            if manifest.id not in CONTROL_IDS or path.parent != ROOT or path.name not in ALLOWED_EXTRA_READS:
                raise TheoryError(f"{manifest.id}: sandbox.read may only name ../../spec, and only for the controls")
            shutil.copytree(path, stage / path.name)
        stub = Path(self.tmp) / "codata_stub.py"
        stub.write_text(CODATA_STUB)
        scratch = Path(self.tmp) / "scratch"
        scratch.mkdir()
        base_env = {"PATH": "/usr/local/bin:/usr/bin:/bin", "PYTHONDONTWRITEBYTECODE": "1", "OMP_NUM_THREADS": "1",
                    "OPENBLAS_NUM_THREADS": "1", "LANG": "C.UTF-8"}
        command, cwd, env = list(manifest.entry), str(home), dict(base_env)
        wrapper = None
        if sandbox and os.environ.get("PE_NO_SANDBOX") != "1":
            if shutil.which("bwrap") and os.environ.get("PE_SANDBOX") != "landrun":
                wrapper = ["bwrap", "--unshare-all", "--die-with-parent", "--new-session", "--clearenv"]
                for path in ("/usr", "/lib", "/lib64", "/bin", "/sbin", "/opt", "/etc"):
                    wrapper += ["--ro-bind-try", path, path]
                wrapper += ["--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp", "--ro-bind", str(stage), "/stage",
                            "--chdir", f"/stage/theories/{manifest.id}"]
                # Hide the tables of measured values that ship with the system: scipy's CODATA
                # table (source and compiled), sympy's unit definitions, and /usr/share (TeX
                # isotope tables, unit databases, documentation).
                codata = _scipy_codata()
                if codata is not None:
                    wrapper += ["--ro-bind", str(stub), str(codata)]
                    if (codata.parent / "__pycache__").is_dir():
                        wrapper += ["--tmpfs", str(codata.parent / "__pycache__")]
                for hidden in _hidden_paths():
                    wrapper += ["--tmpfs", hidden]
                env.update({"PYTHONPATH": "/stage/lib", "HOME": "/tmp", "TMPDIR": "/tmp", "MPLCONFIGDIR": "/tmp"})
                for key, value in env.items():
                    wrapper += ["--setenv", key, value]
                self.sandbox = "bubblewrap"
            elif LANDRUN.is_file():
                wrapper = [str(LANDRUN), "--best-effort", "--ignore-missing", "--log-level", "error"]
                for path in ("/usr", "/lib", "/lib64", "/bin", "/sbin", "/opt"):
                    wrapper += ["--rox", path]
                for path in ("/etc", "/dev", str(stage)):
                    wrapper += ["--ro", path]
                wrapper += ["--rw", str(scratch)]
                env.update({"PYTHONPATH": str(lib.parent), "HOME": str(scratch), "TMPDIR": str(scratch),
                            "MPLCONFIGDIR": str(scratch)})
                for key in env:
                    wrapper += ["--env", key]
                self.sandbox = "landlock"
        if wrapper is None:
            env.update({"PYTHONPATH": str(lib.parent), "HOME": str(scratch), "TMPDIR": str(scratch)})
        else:
            self.leaks = self._canary(wrapper, env, cwd)
            self.sandboxed = not any(leak.startswith("read ") for leak in self.leaks)
            command = wrapper + ["--"] + command
        self.stderr_path = Path(tempfile.mkstemp(prefix=f"pe-{manifest.id}-", suffix=".stderr")[1])
        self.proc = subprocess.Popen(command, cwd=cwd if self.sandbox != "bubblewrap" else None, env=env,
                                     stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                     stderr=open(self.stderr_path, "w"), text=True, bufsize=1)
        hello = self.send({"op": "hello"})
        if not hello.get("ok"):
            raise TheoryError(f"{manifest.id}: bad hello: {hello}")
        self.capabilities = set(hello.get("capabilities", []))

    def _canary(self, wrapper, env, cwd):
        """Run a probe under the same wrapper: can it read the repository, the data or the
        home directory, send a packet, or see the harness process?  Cached per wrapper kind."""
        if self.sandbox in _canary_cache:
            return _canary_cache[self.sandbox]
        targets = [str(ROOT / "SPEC.md"), str(ROOT / "evals"), str(ROOT / "results"), str(Path.home()),
                   str(ROOT / ".git")]
        try:
            done = subprocess.run(wrapper + ["--", "python3", "-c", CANARY] + targets, env=env,
                                  cwd=cwd if self.sandbox != "bubblewrap" else None, capture_output=True,
                                  text=True, timeout=60)
            leaks = json.loads(done.stdout.strip().splitlines()[-1]) if done.stdout.strip() else \
                ["read (canary did not run: " + done.stderr.strip()[-200:] + ")"]
        except Exception as error:
            leaks = [f"read (canary failed: {error})"]
        _canary_cache[self.sandbox] = leaks
        return leaks

    def send(self, message):
        try:
            self.proc.stdin.write(json.dumps(message) + "\n")
            self.proc.stdin.flush()
            ready, _, _ = select.select([self.proc.stdout], [], [], REPLY_TIMEOUT)
            if not ready:
                self.proc.kill()
                raise TheoryError(f"{self.manifest.id}: no reply within {REPLY_TIMEOUT:g} s; theory stopped")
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
        try:
            reply = json.loads(line)
        except ValueError:
            reply = None
        if not isinstance(reply, dict):
            raise TheoryError(f"{self.manifest.id}: reply is not a JSON object: {line[:200]!r}")
        return reply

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
        self._sandbox = sandbox
        self.proc = Process(self.manifest, sandbox=sandbox)
        self.direct = set(self.proc.capabilities)
        unknown = self.direct - set(self.catalogue)
        if unknown:
            raise TheoryError(f"{self.label}: capabilities not in the catalogue: {sorted(unknown)}")
        self.params = {p.name: p.start() for p in self.manifest.parameters}
        self.seed = 0
        self.system = units.SI
        self.stats = {"calls": 0, "seconds": 0.0, "const": set(), "params": set(), "routes": {},
                      "assumptions": {}}
        self.const_scale = {}         # probe hook: multiply named constants (pe/probes.py dependencies)
        self._cache = {}
        self._resolving = set()

    # -- what can it answer --------------------------------------------------
    def routes(self, capability, _seen=(), adapters_only=False):
        """Every way to answer: [('direct', None)] or [('adapter', Adapter), ...] in registration order."""
        if capability in self.direct and not adapters_only:
            return [("direct", None)]
        if capability in _seen:
            return []
        return [("adapter", candidate) for candidate in self.adapters.get(capability, [])
                if all(self.routes(r, _seen + (capability,)) for r in candidate.requires)]

    def _adapt(self, capability, inputs, extra_params, adapters_only=False):
        """Answer through the adapters.  One that declines at run time (its assumption does not
        hold for this theory) hands over to the next."""
        ask = lambda name, **kw: self.call(name, kw, extra_params)
        declined = TheoryDeclined(f"{self.label} does not provide {capability}")
        for _, chosen in self.routes(capability, adapters_only=adapters_only):
            try:
                outputs = chosen.function(ask, constants.in_system(units.SI), **inputs)
            except TheoryDeclined as reason:
                declined = reason
                continue
            self.stats["routes"][capability] = f"adapter:{chosen.name}"
            return {k: np.asarray(v, dtype=float) if not np.isscalar(v) else float(v) for k, v in outputs.items()}
        raise declined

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
            return self._adapt(capability, inputs, extra_params)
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
        key = json.dumps(message, sort_keys=True) + json.dumps(system, sort_keys=True) + json.dumps(self.const_scale, sort_keys=True)
        if key in self._cache:
            return self._cache[key]
        message["const"] = constants.in_system(system)
        for name, scale in self.const_scale.items():
            message["const"][name] *= scale
        started = time.perf_counter()
        reply = self.proc.send(message)
        self.stats["seconds"] += time.perf_counter() - started
        self.stats["calls"] += 1
        if not reply.get("ok"):
            if reply.get("kind") == "defer":
                return self._adapt(capability, inputs, extra_params, adapters_only=True)
            if reply.get("kind") == "declined":
                raise TheoryDeclined(reply.get("error", "declined"))
            raise TheoryError(f"{self.label}: {capability}: {reply.get('error')}\n{reply.get('trace', '')}")
        # Everything a theory reports about itself is text from an untrusted program that ends
        # up in published tables: keep only known names, and flatten free text.
        try:
            for statement in list(reply.get("assumptions") or []):
                statement = " ".join(str(statement).split()).replace("|", "/").replace("`", "'")[:300]
                self.stats["assumptions"].setdefault(capability, [])
                if statement not in self.stats["assumptions"][capability] \
                        and len(self.stats["assumptions"][capability]) < 8:
                    self.stats["assumptions"][capability].append(statement)
            self.stats["const"].update(n for n in reply.get("used_const") or []
                                       if isinstance(n, str) and n in constants.CODATA)
            self.stats["params"].update(n for n in reply.get("used_params") or []
                                        if isinstance(n, str) and n in self.params)
        except (TypeError, AttributeError) as error:
            raise TheoryError(f"{self.label}: {capability}: malformed reply: {error}")
        raw = reply.get("outputs")
        if not isinstance(raw, dict):
            raise TheoryError(f"{self.label}: {capability}: reply has no outputs object")
        missing = set(cap.outputs) - set(raw)
        if missing:
            raise TheoryError(f"{self.label}: {capability}: outputs missing {sorted(missing)}")
        outputs = {}
        for name, quantity in cap.outputs.items():
            try:
                value = np.asarray(raw[name], dtype=float)
            except (TypeError, ValueError) as error:
                raise TheoryError(f"{self.label}: {capability}.{name}: malformed output: {error}")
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

    def restart(self):
        """Start the theory program afresh (no memory of earlier questions)."""
        self.proc.close()
        self.proc = Process(self.manifest, sandbox=self._sandbox)
        self._cache.clear()

    def close(self):
        self.proc.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
