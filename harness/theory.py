"""Loading theories and talking to them.

A theory is a directory  theories/<name>/  with

  theory.yaml          name, version, command, constants consumed, parameters
  observables.d/*.yaml optional fragments merged into theory.yaml (so that
                       several people can extend one theory without conflicts)
  anything else        the implementation, in any language

The harness starts 'command' with the theory directory as working directory,
inside a Landlock sandbox that can read the language runtime, the SDK and the
theory directory, and nothing else: not data/, not evals/, not the network.
It then speaks JSON lines over stdin/stdout (docs/PROTOCOL.md).
"""
import json
import os
import selectors
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

import yaml

from . import PROTOCOL_VERSION, constants, paths


class TheoryError(Exception):
    pass


def discover(include_fixtures=True, valid_only=True):
    """Names of the theories.  A theory whose manifest does not load is reported and skipped,
    so that one half-written theory cannot stop everybody else's run."""
    names = sorted(path.parent.name for path in paths.THEORIES.glob("*/theory.yaml") if not path.parent.name.startswith("_tmp_"))
    names = [name for name in names if include_fixtures or not name.startswith("_")]
    if not valid_only:
        return names
    good = []
    for name in names:
        try:
            load_manifest(name)
            good.append(name)
        except Exception as error:
            import sys
            print(f"warning: skipping theory {name}: {error}", file=sys.stderr)
    return good


REFERENCE = "status-quo"


def _merge_borrows(manifest, declared):
    """Record what a theory borrows.

    'borrows' is a list of theory names (all their run-time files) or a mapping
    {theory: [relative paths]} (those files only).  The narrower form is
    better: the borrower can read, and is charged for, only what it names.
    """
    files = manifest.setdefault("_borrowed_files", {})
    if not declared:
        return
    items = declared.items() if isinstance(declared, dict) else [(name, None) for name in declared]
    for other, wanted in items:
        if wanted is None:
            files.setdefault(other, None)          # a bare name: everything, unless files are named elsewhere
        else:
            files[other] = sorted(set(files.get(other) or []) | set(wanted))


def borrowed_files(manifest, other):
    """Paths of the lender's run-time files that this theory may read."""
    wanted = (manifest.get("_borrowed_files") or {}).get(other)
    lender = load_manifest(other)
    entries = runtime_entries(lender)
    if not wanted:
        return entries
    directory = Path(lender["directory"])
    allowed = []
    for relative in wanted:
        path = (directory / relative).resolve()
        if any(path == entry or entry in path.parents for entry in entries) and path.exists():
            allowed.append(path)
        else:
            raise TheoryError(f"{manifest['name']}: cannot borrow {relative} from {other}: not one of its run-time files")
    return allowed


def load_manifest(name):
    directory = paths.THEORIES / name
    path = directory / "theory.yaml"
    if not path.exists():
        raise TheoryError(f"no such theory: {name}")
    manifest = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    manifest.setdefault("constants", [])
    manifest.setdefault("parameters", [])
    manifest["charges"] = list(manifest.get("charges") or [])
    manifest.setdefault("observables", {})
    for fragment in sorted((directory / "observables.d").glob("*.yaml")):
        extra = yaml.safe_load(fragment.read_text(encoding="utf-8")) or {}
        for constant in extra.get("constants", []):
            if constant not in manifest["constants"]:
                manifest["constants"].append(constant)
        manifest["parameters"].extend(extra.get("parameters", []))
        for observable, entry in (extra.get("observables") or {}).items():
            if observable in manifest["observables"]:
                raise TheoryError(f"{name}: observable {observable} declared twice ({fragment.name})")
            manifest["observables"][observable] = entry
        _merge_borrows(manifest, extra.get("borrows"))
        manifest.setdefault("charges", [])
        manifest["charges"] += list(extra.get("charges") or [])
    for key in ("name", "version", "command", "summary"):
        if key not in manifest:
            raise TheoryError(f"{name}/theory.yaml lacks '{key}'")
    if manifest["name"] != name:
        raise TheoryError(f"{name}/theory.yaml declares name {manifest['name']!r}")
    if manifest.get("kind") == "status-quo" and name != REFERENCE:
        raise TheoryError(f"{name}: only the row '{REFERENCE}' may declare kind status-quo (it is the reference every other row is read against)")
    seen = set()
    for parameter in manifest["parameters"]:
        if "name" not in parameter or "status" not in parameter:
            raise TheoryError(f"{name}: every parameter needs name and status")
        if parameter["status"] not in ("fitted", "postulated", "measured", "derived"):
            raise TheoryError(f"{name}: parameter {parameter['name']}: status must be fitted, postulated, measured or derived")
        if parameter["name"] in seen:
            raise TheoryError(f"{name}: parameter {parameter['name']} declared twice")
        seen.add(parameter["name"])
    for observable, entry in manifest["observables"].items():
        if (entry or {}).get("status") not in ("derived", "postulated", "fitted", "lookup", "noise"):
            raise TheoryError(f"{name}: observable {observable}: status must be derived, postulated, fitted, lookup or noise")
    if manifest.get("receives_priors") and not name.startswith("_"):
        raise TheoryError(f"{name}: only fixtures (names starting with '_') may receive the evals' priors")
    if "sandbox_read" in manifest:
        raise TheoryError(f"{name}: 'sandbox_read' is not supported; a theory reads its own run-time files and declared borrows only")
    top = manifest.pop("borrows", None)
    files = manifest.pop("_borrowed_files", {})
    manifest["_borrowed_files"] = files
    _merge_borrows(manifest, top)
    for observable, entry in manifest["observables"].items():
        borrowed = entry.get("borrows") or []
        _merge_borrows(manifest, [borrowed] if isinstance(borrowed, str) else borrowed)
    manifest["borrows"] = sorted(manifest["_borrowed_files"])
    for other in manifest["borrows"]:
        if not (paths.THEORIES / other / "theory.yaml").exists():
            raise TheoryError(f"{name}: borrows from unknown theory {other}")
    manifest["directory"] = str(directory)
    return manifest


# What a sandboxed theory may read of the system: programs and libraries, not documents.  /usr is not granted whole:
# /usr/share holds, on an ordinary installation, CODATA constants and a nuclear mass table as plain text (TeX Live's
# lua-physical and nucleardata packages; found by the second reviewer of session 3, who had a row with no declared
# constant return G and 3,438 nuclear masses).  tests/test_harness.py keeps those two paths as files that must not open.
RUNTIME_READ = ["/usr/bin", "/usr/sbin", "/usr/lib", "/usr/lib32", "/usr/lib64", "/usr/libexec", "/usr/local/bin", "/usr/local/lib",
                "/usr/share/zoneinfo", "/lib", "/lib64", "/bin", "/sbin", "/etc/ld.so.cache", "/etc/ld.so.conf", "/etc/ld.so.conf.d",
                "/etc/localtime", "/etc/python3", "/etc/python3.12", "/etc/ssl", "/etc/alternatives", "/etc/passwd", "/etc/nsswitch.conf",
                "/proc/self", "/proc/cpuinfo", "/proc/meminfo", "/sys/devices/system/cpu", "/dev/null", "/dev/urandom"]

# Parts of the language runtime that carry measured physical constants or fitted cosmological
# parameters.  A theory that could import them would consume constants without declaring them
# (and could "predict" the fine-structure constant by reading it).  The sandbox therefore runs in a
# private mount namespace in which each of these is hidden behind a stub.
CONSTANT_LIBRARIES = {"scipy/constants": "scipy_constants", "astropy": "empty", "astropy_iers_data": "empty",
                      "sympy/physics": "empty", "periodictable": "empty", "pint": "empty", "iapws": "empty"}

_MASK_CACHE = None


def mask_command():
    """argv prefix that hides CONSTANT_LIBRARIES in a private mount namespace; [] where that is not possible."""
    global _MASK_CACHE
    if _MASK_CACHE is None:
        import shutil
        import site
        import sysconfig
        unshare = shutil.which("unshare")
        works = bool(unshare) and subprocess.run([unshare, "-Urm", "true"], capture_output=True).returncode == 0
        if not works:
            _MASK_CACHE = []
        else:
            roots = {os.path.realpath(path) for path in site.getsitepackages() + [sysconfig.get_paths()["purelib"]]
                     + ["/usr/lib/python3/dist-packages", "/usr/local/lib/python3.12/dist-packages"] if os.path.isdir(path)}
            mounts = [(str(paths.SDK / "stubs" / stub), os.path.join(root, name))
                      for root in sorted(roots) for name, stub in CONSTANT_LIBRARIES.items()
                      if os.path.isdir(os.path.join(root, name))]
            script = "".join(f"mount --bind '{source}' '{target}' && " for source, target in mounts) + 'exec "$@"'
            _MASK_CACHE = [unshare, "-Urm", "sh", "-c", script, "sh"]
    return list(_MASK_CACHE)


# Entries of a theory directory that are not part of the running theory: notes, tests, manifests,
# build recipes.  The sandbox does not let the theory read them and the scoreboard does not charge them.
NOT_RUNTIME = {"derivations", "tests", "docs", "__pycache__", "README.md", "theory.yaml", "observables.d",
               "lakefile.toml", "lakefile.lean", "lake-manifest.json", "lean-toolchain", "Cargo.toml", "Cargo.lock", "Makefile"}


def runtime_entries(manifest):
    """Files and directories of a theory that exist for it at run time.

    Everything in its directory except NOT_RUNTIME and hidden entries, plus a
    declared build product.  One rule serves two purposes: the sandbox lets
    the theory read exactly these, and harness/metadata.py charges exactly
    these.  What a theory can read, it pays for.
    """
    directory = Path(manifest["directory"])
    entries = [path for path in sorted(directory.iterdir())
               if path.name not in NOT_RUNTIME and not path.name.startswith(".") and not path.is_symlink()]
    return entries


def build_home(manifest):
    """Where the harness keeps what a build step made from this state of the row's files: a directory named by a
    digest of the files the build may read (the run-time files and the recipe), the command and the product's name.
    Only the harness writes there.  A product lying in the row's own directory is never used: nobody can say what
    it was built from."""
    import hashlib
    from . import staging
    build = manifest["build"]
    directory = Path(manifest["directory"])
    digest = hashlib.sha1(("build-1|" + json.dumps(build, sort_keys=True)).encode())
    for path in _build_sources(manifest):
        digest.update(path.relative_to(directory).as_posix().encode() + b"|" + hashlib.sha1(path.read_bytes()).digest())
    return paths.CACHE / "build" / manifest["name"] / digest.hexdigest()[:20]


def _build_sources(manifest):
    from . import staging
    directory = Path(manifest["directory"])
    sources = [path for entry in runtime_entries(manifest) for path in ([entry] if entry.is_file() else sorted(entry.rglob("*")))
               if path.is_file() and "__pycache__" not in path.parts and not path.is_symlink()]
    return sources + [directory / name for name in staging.RECIPES if (directory / name).is_file()]


def build_product(manifest):
    build = manifest.get("build")
    return build_home(manifest) / build["creates"] if build else None


def _landrun_prefix(read, write, environment_keys):
    landrun = paths.landrun_binary()
    if landrun is None:
        return None
    argv = [landrun, "--ignore-missing"]
    for path in read:
        argv += ["--rox", str(path)]
    for path in write:
        argv += ["--rwx", str(path)]
    for key in environment_keys:
        argv += ["--env", key]
    return argv + ["--"]


ENVIRONMENT_KEYS = ("PATH", "HOME", "LANG", "PYTHONPATH", "TMPDIR", "PE_SDK", "PYTHONDONTWRITEBYTECODE",
                    "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MPLCONFIGDIR", "PE_THEORIES")


def sandbox_command(manifest, scratch, stage=None):
    """argv prefix that confines the theory, or None when no sandbox is available.

    With a stage (harness/staging.py) the theory reads the stage and nothing of the repository: its own files in
    the form they are charged for, the granted files of its lenders, the SDK modules it names.  Without one (a row
    of kind 'engineering' run by hand inside the sandbox) it reads its directory and its lenders as they are."""
    if stage is not None:
        read = list(RUNTIME_READ) + [stage, paths.SDK / "stubs"]
    else:
        read = list(RUNTIME_READ) + [paths.SDK] + runtime_entries(manifest)
        product = build_product(manifest)
        if product is not None:
            read.append(product)
        for other in manifest.get("borrows", []):
            read += borrowed_files(manifest, other)
    prefix = _landrun_prefix(read, [scratch], ENVIRONMENT_KEYS)
    return None if prefix is None else mask_command() + prefix


def toolchain_directories():
    """Compiler toolchains a build step may use: PE_TOOLCHAINS and those referenced under the uploads root."""
    extra = [entry for entry in os.environ.get("PE_TOOLCHAINS", "").split(os.pathsep) if entry]
    extra += [str(path) for path in sorted(paths.uploads_root().glob("01_lean-toolchain-*/lean-*/bin"))]
    return extra


def ensure_built(manifest):
    """Run the theory's declared build step if its product is missing or older than its sources.

    theory.yaml:   build: {command: [lake, build], creates: .lake/build/bin/name}

    The build is sandboxed too, and it does not run in the theory's directory.  It runs in a copy that holds the
    theory's run-time files and its build recipe and nothing else (no derivations/, docs/, README, hidden entries):
    exactly what the row is charged for.  It can read the system and the toolchains, write only inside that copy,
    and reach neither data/, evals/, results/ nor the network.  So a build step can bake into the product neither
    answers nor anything the row keeps in a folder that is not charged.  The top-level directory of the product is
    then moved back into the theory's directory.  Interpreted theories need no build step.
    """
    build = manifest.get("build")
    if not build:
        return
    directory = Path(manifest["directory"])
    home = build_home(manifest)
    product = home / build["creates"]
    if product.exists():
        return
    sources = _build_sources(manifest)
    command = build["command"] if isinstance(build["command"], list) else build["command"].split()
    toolchains = toolchain_directories()
    environment = dict(os.environ, PATH=os.pathsep.join([os.environ.get("PATH", "")] + toolchains))
    home.parent.mkdir(parents=True, exist_ok=True)
    copy = home.parent / f".draft-{os.getpid()}-{int(time.time() * 1000) % 100000000}"
    try:
        with tempfile.TemporaryDirectory(prefix="pe-build-") as scratch:
            for source in sources:
                target = copy / source.relative_to(directory)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
            copy.mkdir(parents=True, exist_ok=True)
            environment.update({"HOME": scratch, "TMPDIR": scratch})
            read = list(RUNTIME_READ) + ["/proc"] + [str(Path(entry).parent) for entry in toolchains]
            prefix = _landrun_prefix(read, [copy, scratch], ("PATH", "HOME", "LANG", "TMPDIR")) or []
            try:
                done = subprocess.run(prefix + command, cwd=copy, env=environment, capture_output=True, text=True,
                                      timeout=float(build.get("timeout_s", 900)))
            except (OSError, subprocess.TimeoutExpired) as error:
                raise TheoryError(f"build step {' '.join(command)} could not run: {error}") from None
            if done.returncode != 0 or not (copy / build["creates"]).exists():
                raise TheoryError(f"build step {' '.join(command)} failed: {(done.stdout + done.stderr)[-600:]}")
        try:
            os.rename(copy, home)
        except OSError:                                               # another process built the same state first
            pass
    finally:
        if copy.exists():
            shutil.rmtree(copy, ignore_errors=True)
    if not product.exists():
        raise TheoryError(f"build step {' '.join(command)} left no product {build['creates']}")


class TheoryProcess:
    """One running theory.  Use as a context manager."""

    def __init__(self, manifest, sandbox=True, request_timeout=120.0, startup_timeout=60.0):
        self.manifest = manifest
        self.request_timeout = request_timeout
        self.startup_timeout = startup_timeout
        self.sandbox_requested = sandbox
        self.sandboxed = False
        self.process = None
        self.requests = 0
        self.seconds = 0.0
        self._counter = 0

    def __enter__(self):
        ensure_built(self.manifest)
        self.scratch = tempfile.TemporaryDirectory(prefix="pe-theory-")
        self.stderr_file = tempfile.TemporaryFile()
        command = self.manifest["command"]
        command = command if isinstance(command, list) else command.split()
        environment = dict(os.environ)
        # An engineering row (kind 'engineering') wraps an installed library: it is an implementation, not a theory, and
        # is run outside the sandbox, from its own directory, so that it can load that library.  Its results are flagged
        # 'library'.  Every other row is run from its stage (harness/staging.py): the text it is charged for and no more.
        if self.manifest.get("kind") == "engineering":
            self.sandbox_requested = False
            self.stage, sdk, theories, directory = None, paths.SDK, paths.THEORIES, self.manifest["directory"]
        else:
            from . import staging
            self.stage = staging.stage(self.manifest)
            sdk, theories = self.stage / "sdk", self.stage / "theories"
            directory = str(theories / self.manifest["name"])
        environment.update({
            "PE_SDK": str(sdk), "TMPDIR": self.scratch.name, "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONPATH": str(sdk / "python"), "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1",
            "MPLCONFIGDIR": self.scratch.name, "HOME": self.scratch.name, "PE_THEORIES": str(theories)})
        prefix = sandbox_command(self.manifest, self.scratch.name, self.stage) if self.sandbox_requested else None
        self.sandboxed = prefix is not None
        self.process = subprocess.Popen(
            (prefix or []) + command, cwd=directory, env=environment,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.stderr_file, bufsize=0)
        self._buffer = b""
        self._selector = selectors.DefaultSelector()
        self._selector.register(self.process.stdout, selectors.EVENT_READ)
        try:
            try:
                wanted = constants.select(self.manifest["constants"])
            except KeyError as error:
                raise TheoryError(str(error).strip('"')) from None
            declared = {parameter["name"]: parameter["value"] for parameter in self.manifest["parameters"] if "value" in parameter}
            # In alphabetical order: the order in which a manifest lists its names is not charged, so it is not sent.
            wanted, declared = dict(sorted(wanted.items())), dict(sorted(declared.items()))
            self._send({"type": "hello", "protocol": PROTOCOL_VERSION, "constants": wanted, "parameters": declared})
            ready = self._receive(self.startup_timeout)
            if ready.get("type") != "ready":
                raise TheoryError(f"expected a 'ready' message, got {str(ready)[:200]}")
        except Exception:
            self.__exit__(None, None, None)
            raise
        return self

    def __exit__(self, *exc):
        if self.process is not None:
            try:
                if self.process.poll() is None:
                    try:
                        self._send({"type": "bye"})
                        self.process.stdin.close()
                        self.process.wait(timeout=3)
                    except Exception:
                        pass
                if self.process.poll() is None:
                    self.process.kill()
                    self.process.wait(timeout=5)
            finally:
                self._selector.close()
                for stream in (self.process.stdout, self.process.stdin):
                    try:
                        stream.close()
                    except Exception:
                        pass
                self.stderr_file.close()
                self.scratch.cleanup()
                self.process = None
        return False

    def _stderr_tail(self):
        try:
            self.stderr_file.seek(0)
            text = self.stderr_file.read().decode("utf-8", "replace")
            lines = [line for line in text.splitlines() if "[landrun:warn]" not in line]
            return " | ".join(lines[-6:])[-600:]
        except Exception:
            return ""

    def _send(self, message):
        try:
            self.process.stdin.write((json.dumps(message, separators=(",", ":")) + "\n").encode())
            self.process.stdin.flush()
        except (BrokenPipeError, OSError) as error:
            raise TheoryError(f"theory process is gone ({error}); stderr: {self._stderr_tail()}") from None

    def _receive(self, timeout):
        deadline = time.monotonic() + timeout
        while b"\n" not in self._buffer:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError(f"no reply within {timeout:.0f} s")
            if not self._selector.select(remaining):
                continue
            chunk = os.read(self.process.stdout.fileno(), 1 << 16)
            if not chunk:
                raise TheoryError(f"theory process exited (code {self.process.poll()}); stderr: {self._stderr_tail()}")
            self._buffer += chunk
        line, self._buffer = self._buffer.split(b"\n", 1)
        try:
            return json.loads(line)
        except json.JSONDecodeError:
            raise TheoryError(f"reply is not JSON: {line[:200]!r}") from None

    def ask(self, observable, inputs, outputs, calibration=None):
        """One question.  Returns {"outputs": ...} | {"abstain": reason} | {"error": text}."""
        self._counter += 1
        if not self.manifest.get("receives_priors"):
            # The eval's ignorance prior would give away the answer to a null test (zero sits at its
            # centre).  Only the noise fixture, which has to sample it, is sent the prior.
            outputs = {name: {key: value for key, value in spec.items() if key != "prior"} for name, spec in outputs.items()}
        request = {"type": "predict", "id": f"q{self._counter}", "observable": observable,
                   "inputs": inputs, "outputs": outputs}
        if calibration is not None:
            request["calibration"] = calibration
        started = time.monotonic()
        try:
            self._send(request)
            reply = self._receive(self.request_timeout)
        except TimeoutError as error:
            self.process.kill()
            return {"error": f"timeout: {error}", "fatal": True}
        except TheoryError as error:
            return {"error": str(error), "fatal": True}
        finally:
            self.requests += 1
            self.seconds += time.monotonic() - started
        if reply.get("id") != request["id"]:
            return {"error": f"reply id {reply.get('id')!r} does not match request {request['id']!r}"}
        if "abstain" in reply:
            return {"abstain": reply["abstain"] or "no reason given"}
        if "error" in reply:
            return {"error": f"theory reported: {reply['error']}"}
        if not isinstance(reply.get("outputs"), dict):
            return {"error": "reply has neither 'outputs' nor 'abstain'"}
        answer = {"outputs": reply["outputs"]}
        if isinstance(reply.get("sigma"), dict):
            answer["sigma"] = reply["sigma"]
        if "fitted" in reply:
            answer["fitted"] = reply["fitted"]
        return answer
