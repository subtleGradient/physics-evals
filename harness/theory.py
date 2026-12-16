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
    """Paths of the lender's run-time files that this theory may read, which are also the ones it is charged for.

    If the theory's own source names the files it loads (literal borrow("lender", "path") calls), it may read those
    and the sibling modules they import, and nothing else of the lender's, whatever the manifest declares: what it
    can read it pays for, and what it does not pay for it cannot read."""
    wanted = (manifest.get("_borrowed_files") or {}).get(other)
    lender = load_manifest(other)
    entries = runtime_entries(lender)
    from . import metadata
    try:
        own_texts = [path.read_text(encoding="utf-8", errors="replace") for entry in runtime_entries(manifest)
                     for path in ([entry] if entry.is_file() else sorted(entry.rglob("*.py"))) if path.is_file() and path.suffix == ".py"]
        # A lender's file may itself borrow() from a second lender (einstein-aether-2008 loads einstein-aether's
        # module, which loads three of the status quo's): those calls count as the theory's own, so that the second
        # lender is narrowed to what is loaded instead of being granted, and charged, whole.
        texts, seen = list(own_texts), set()
        for _ in range(8):
            grown = False
            for name in manifest.get("borrows", []):
                try:
                    files = metadata.loaded_lender_files(load_manifest(name)["directory"], texts, name) or []
                except (TheoryError, OSError):
                    files = []
                for path in files:
                    if path not in seen and path.suffix == ".py":
                        seen.add(path)
                        texts.append(path.read_text(encoding="utf-8", errors="replace"))
                        grown = True
            if not grown:
                break
        loaded = metadata.loaded_lender_files(lender["directory"], texts, other)
    except OSError:
        loaded = None
    if loaded is not None:
        inside = [path for path in loaded if any(path == entry or entry in path.parents for entry in entries)]
        if wanted:
            named = {(Path(lender["directory"]) / relative).resolve() for relative in wanted}
            inside = [path for path in inside if path.resolve() in named or any(parent in named for parent in path.resolve().parents)] or inside
        if inside:
            return inside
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
    # Which constants belong to which observable: those of theory.yaml itself (and of fragments that declare no
    # observable) belong to all; those of a fragment belong to the observables that fragment declares.  A theory
    # that predicts the W mass in one module and reads the measured W mass in another is then asked the first
    # with the constant withheld, instead of being ruled out of the eval whole (harness/run.py).
    manifest["_base_constants"] = list(manifest["constants"])
    manifest["_fragment_constants"] = {}
    for fragment in sorted((directory / "observables.d").glob("*.yaml")):
        extra = yaml.safe_load(fragment.read_text(encoding="utf-8")) or {}
        if extra.get("observables"):
            for observable in extra["observables"]:
                manifest["_fragment_constants"][observable] = list(extra.get("constants", []))
        else:
            manifest["_base_constants"] += [constant for constant in extra.get("constants", []) if constant not in manifest["_base_constants"]]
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
    libraries = manifest.get("libraries") or []
    if not isinstance(libraries, list):
        raise TheoryError(f"{name}: 'libraries' must be a list of names of installed libraries")
    libraries = [item.get("name") if isinstance(item, dict) else item for item in libraries]
    if not all(isinstance(item, str) and item for item in libraries):
        raise TheoryError(f"{name}: 'libraries' must be a list of names (or of mappings with a 'name')")
    if libraries and manifest.get("kind") != "engineering":
        raise TheoryError(f"{name}: 'libraries' is for rows of kind 'engineering' (an off-the-shelf code run as it ships)")
    manifest["libraries"] = list(libraries)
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


RUNTIME_READ = ["/usr", "/lib", "/lib64", "/bin", "/sbin", "/etc", "/opt", "/proc/self", "/proc/cpuinfo", "/proc/meminfo",
                "/sys/devices/system/cpu", "/dev/null", "/dev/urandom"]

# Parts of the language runtime that carry measured physical constants or fitted cosmological
# parameters.  A theory that could import them would consume constants without declaring them
# (and could "predict" the fine-structure constant by reading it).  The sandbox therefore runs in a
# private mount namespace in which each of these is hidden behind a stub.
CONSTANT_LIBRARIES = {"scipy/constants": "scipy_constants", "astropy": "empty", "astropy_iers_data": "empty",
                      "sympy/physics": "empty", "periodictable": "empty", "pint": "empty", "iapws": "empty",
                      # pyerfa: erfa.CMPS, erfa.DAU, erfa.SRS (the Sun's Schwarzschild radius), erfa.plan94 (planetary positions)
                      "erfa": "empty"}

# Data that ships with the operating system.  /usr must be readable for the language runtime, but /usr/share
# also holds tables of measured physics (TeX Live's nuclear mass table and CODATA styles, LibreOffice's and
# other packages' data).  Everything under /usr/share is hidden except what a runtime or a compiler needs.
SYSTEM_SHARE = "/usr/share"
SYSTEM_SHARE_KEPT = {"zoneinfo", "locale", "terminfo", "python3", "python-wheels", "gcc", "gdb", "rustc-1.91", "cmake", "cmake-3.28",
                     "ca-certificates", "ca-certificates-java", "java", "pkgconfig", "aclocal", "misc", "file", "mime", "tabset",
                     "build-essential", "dpkg", "perl", "perl5", "bash-completion", "base-files", "libc-bin", "glib-2.0", "fonts", "fontconfig"}

_MASK_CACHE = {}


def _site_roots():
    import site
    import sysconfig
    return sorted({os.path.realpath(path) for path in site.getsitepackages() + [sysconfig.get_paths()["purelib"]]
                   + ["/usr/lib/python3/dist-packages", "/usr/local/lib/python3.12/dist-packages"] if os.path.isdir(path)})


def mask_command(unmasked=()):
    """argv prefix that hides CONSTANT_LIBRARIES in a private mount namespace; [] where that is not possible.

    'unmasked' names entries of CONSTANT_LIBRARIES to leave visible: only for a row that declares them under
    'libraries' in its manifest (see library_grants)."""
    key = tuple(sorted(unmasked))
    if key not in _MASK_CACHE:
        import shutil
        unshare = shutil.which("unshare")
        works = bool(unshare) and subprocess.run([unshare, "-Urm", "true"], capture_output=True).returncode == 0
        if not works:
            _MASK_CACHE[key] = []
        else:
            mounts = [(str(paths.SDK / "stubs" / stub), os.path.join(root, name))
                      for root in _site_roots() for name, stub in CONSTANT_LIBRARIES.items()
                      if name not in key and os.path.isdir(os.path.join(root, name))]
            try:
                hidden = sorted(entry for entry in os.listdir(SYSTEM_SHARE)
                                if entry not in SYSTEM_SHARE_KEPT and os.path.isdir(os.path.join(SYSTEM_SHARE, entry))
                                and not os.path.islink(os.path.join(SYSTEM_SHARE, entry)))
            except OSError:
                hidden = []
            mounts += [(str(paths.SDK / "stubs" / "empty"), os.path.join(SYSTEM_SHARE, entry)) for entry in hidden]
            script = "".join(f"mount --bind '{source}' '{target}' && " for source, target in mounts) + 'exec "$@"'
            _MASK_CACHE[key] = [unshare, "-Urm", "sh", "-c", script, "sh"]
    return list(_MASK_CACHE[key])


# Off-the-shelf codes.  A row of kind 'engineering' may name installed libraries in its manifest,
#     libraries: [rebound, reboundx]
# and that one row can then import them, inside the same sandbox otherwise.  Two kinds of library:
#   installed   a directory  <libraries root>/<name>/  made by 'pip install --target' (install_library below);
#               no ordinary theory can read it (it is outside the sandbox's read list and off its path);
#   runtime     a part of the language runtime that is hidden from ordinary theories behind a stub
#               (CONSTANT_LIBRARIES), named with dots: scipy.constants, sympy.physics.
# What the row is granted it is charged for, in full: harness/metadata.py adds the compressed size of every
# granted directory to its description length and its knob bits, and its cells carry 'library:<name>'.
LIBRARY_REQUIREMENTS = {
    # name: what 'pip install --no-deps --target <root>/<name>' is given.  Dependencies that the ordinary runtime
    # lacks are listed, installed into the same directory and charged with it.
    "astropy": ["astropy==8.0.3", "pyerfa", "astropy-iers-data", "packaging"],
    "rebound": ["rebound==5.2.2", "reboundx==5.1.0"],          # REBOUNDx links against REBOUND's shared object: one directory
    "coolprop": ["CoolProp==8.1.0"],
    "iapws": ["iapws==1.5.5"],
    "pyscf": ["pyscf==2.15.1", "h5py"],
    "pymunk": ["pymunk==7.4.0", "cffi", "pycparser"],
    "box2d": ["Box2D==2.3.10"],
    "fluids": ["fluids==1.3.1"],
    "ht": ["ht==1.2.0"],
    "camb": ["camb==2.0.5"],
    "mujoco": ["mujoco==4.1.0", "mujoco-core==4.1.0", "absl-py", "etils", "glfw", "pyopengl"],
    "xraydb": ["xraydb==4.6.2", "sqlalchemy", "greenlet", "typing_extensions"],
    "particle": ["particle==1.1.0", "hepunits", "attrs"],
    "einsteinpy": ["einsteinpy==0.5.0"],
    "scikit_rf": ["scikit-rf==2.2.0"],
    "pybullet": ["pybullet==3.2.7"],                          # no wheel for this Python: builds from source, twenty minutes
}


def libraries_root():
    return Path(os.environ.get("PE_LIBRARIES", str(paths.ROOT / ".libraries")))


def library_directories(name):
    """Directories that make up the library 'name': what a row declaring it may read and is charged for.

    Raises TheoryError when it is not installed, so that the row's cells say so instead of failing obscurely."""
    if not all(part.isidentifier() for part in str(name).replace("-", "_").split(".")):
        raise TheoryError(f"library name {name!r} is not a package name")
    installed = libraries_root() / name
    if installed.is_dir():
        return "installed", [installed]
    relative = name.replace(".", "/")
    if relative in CONSTANT_LIBRARIES:
        found = [Path(root) / relative for root in _site_roots() if (Path(root) / relative).is_dir()]
        if found:
            return "runtime", found
    raise TheoryError(f"library {name!r} is not installed: python3 -c \"from harness.theory import install_library; "
                      f"install_library('{name}')\" (docs/ENGINEERING_CODES.md)")


def library_grants(manifest):
    """(directories to add to the sandbox's read list and to PYTHONPATH, names to leave unmasked) for this manifest."""
    paths_granted, unmasked = [], []
    for name in manifest.get("libraries") or []:
        kind, directories = library_directories(name)
        if kind == "installed":
            paths_granted += directories
        else:
            unmasked.append(name.replace(".", "/"))
    return paths_granted, unmasked


def install_library(name, quiet=True):
    """pip install --no-deps --target <libraries root>/<name> the pinned requirement.  Needs the package index."""
    import sys
    target = libraries_root() / name
    target.mkdir(parents=True, exist_ok=True)
    ignore = libraries_root() / ".gitignore"
    if not ignore.exists():
        ignore.write_text("*" + chr(10))
    command = [sys.executable, "-m", "pip", "install", "--no-deps", "--upgrade", "--target", str(target)] + (["-q"] if quiet else [])
    return subprocess.run(command + LIBRARY_REQUIREMENTS[name]).returncode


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
    # Top-level Markdown (README, a ledger, a roadmap) is documentation: the running theory cannot read it and is
    # not charged for it.  The same one rule as before: what a theory cannot read, it does not pay for.
    entries = [path for path in sorted(directory.iterdir())
               if path.name not in NOT_RUNTIME and not path.name.startswith(".") and not path.is_symlink()
               and not (path.is_file() and path.suffix.lower() == ".md")]
    return entries


def build_product(manifest):
    build = manifest.get("build")
    return Path(manifest["directory"]) / build["creates"] if build else None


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


def sandbox_command(manifest, scratch):
    """argv prefix that confines the theory, or None when no sandbox is available."""
    read = list(RUNTIME_READ) + [paths.SDK] + runtime_entries(manifest)
    product = build_product(manifest)
    if product is not None:
        read.append(product)
    for other in manifest.get("borrows", []):
        read += borrowed_files(manifest, other)
    read += [Path(entry) for entry in manifest.get("_extra_read", [])]       # set by harness/skeleton_check.py only
    granted, unmasked = library_grants(manifest)
    read += granted
    # An installed library may consist of shared objects that load one another by name (REBOUNDx and REBOUND).
    prefix = _landrun_prefix(read, [scratch], ENVIRONMENT_KEYS + (("LD_LIBRARY_PATH",) if granted else ()))
    return None if prefix is None else mask_command(unmasked) + prefix


def toolchain_directories():
    """Compiler toolchains a build step may use: PE_TOOLCHAINS and those referenced under the uploads root."""
    extra = [entry for entry in os.environ.get("PE_TOOLCHAINS", "").split(os.pathsep) if entry]
    extra += [str(path) for path in sorted(paths.uploads_root().glob("01_lean-toolchain-*/lean-*/bin"))]
    return extra


def ensure_built(manifest):
    """Run the theory's declared build step if its product is missing or older than its sources.

    theory.yaml:   build: {command: [lake, build], creates: .lake/build/bin/name}

    The build is sandboxed too: it can read the system, the toolchains and the
    theory's own directory, write only inside that directory, and reach neither
    data/, evals/, results/ nor the network, so a build step cannot bake
    answers into the product.  Interpreted theories need no build step.
    """
    build = manifest.get("build")
    if not build:
        return
    directory = Path(manifest["directory"])
    product = build_product(manifest)
    # What a built row runs must come from files that are charged.  Its product and its hidden entries are not
    # charged, so they must not arrive with the repository: if git tracks any of them the row is refused.
    try:
        tracked = subprocess.run(["git", "ls-files", "--", "."], cwd=directory, capture_output=True, text=True, timeout=20).stdout.split(chr(10))
    except (OSError, subprocess.SubprocessError):
        tracked = []
    smuggled = [name for name in tracked if name and (any(part.startswith(".") and part != ".gitignore" for part in Path(name).parts)
                                                      or (directory / name) == product)]
    if smuggled:
        raise TheoryError(f"{manifest['name']}: a built theory may not ship its build product or hidden files ({smuggled[0]} is tracked by git)")
    sources = [path for entry in runtime_entries(manifest) for path in ([entry] if entry.is_file() else entry.rglob("*")) if path.is_file()]
    newest = max((path.stat().st_mtime for path in sources), default=0.0)
    if product.exists() and product.stat().st_mtime >= newest:
        return
    command = build["command"] if isinstance(build["command"], list) else build["command"].split()
    toolchains = toolchain_directories()
    environment = dict(os.environ, PATH=os.pathsep.join([os.environ.get("PATH", "")] + toolchains))
    with tempfile.TemporaryDirectory(prefix="pe-build-") as scratch:
        environment.update({"HOME": scratch, "TMPDIR": scratch})
        read = list(RUNTIME_READ) + ["/proc"] + [str(Path(entry).parent) for entry in toolchains]
        prefix = _landrun_prefix(read, [directory, scratch], ("PATH", "HOME", "LANG", "TMPDIR")) or []
        if prefix:
            prefix = mask_command() + prefix                        # a build must not bake hidden data into its product
        try:
            done = subprocess.run(prefix + command, cwd=directory, env=environment, capture_output=True, text=True,
                                  timeout=float(build.get("timeout_s", 900)))
        except (OSError, subprocess.TimeoutExpired) as error:
            raise TheoryError(f"build step {' '.join(command)} could not run: {error}") from None
    if done.returncode != 0 or not product.exists():
        raise TheoryError(f"build step {' '.join(command)} failed: {(done.stdout + done.stderr)[-600:]}")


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
        granted, _ = library_grants(self.manifest)             # raises before anything is started if a library is missing
        self.scratch = tempfile.TemporaryDirectory(prefix="pe-theory-")
        self.stderr_file = tempfile.TemporaryFile()
        command = self.manifest["command"]
        command = command if isinstance(command, list) else command.split()
        environment = dict(os.environ)
        environment.update({
            "PE_SDK": str(paths.SDK), "TMPDIR": self.scratch.name, "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONPATH": str(paths.SDK / "python"), "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1",
            "MPLCONFIGDIR": self.scratch.name, "HOME": self.scratch.name,
            "PE_THEORIES": str(self.manifest.get("_theories_root") or paths.THEORIES)})
        if granted:
            environment["PYTHONPATH"] = os.pathsep.join([environment["PYTHONPATH"]] + [str(path) for path in granted])
            environment["LD_LIBRARY_PATH"] = os.pathsep.join(str(path) for path in granted)
        prefix = sandbox_command(self.manifest, self.scratch.name) if self.sandbox_requested else None
        self.sandboxed = prefix is not None
        self.process = subprocess.Popen(
            (prefix or []) + command, cwd=self.manifest["directory"], env=environment,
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

    def ask(self, observable, inputs, outputs, calibration=None, trace=False):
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
        if trace:
            request["trace"] = True          # a theory that does not know the field ignores it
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
        if trace and isinstance(reply.get("trace"), dict):
            answer["trace"] = {str(label): [int(number) for number in numbers][:20000]
                               for label, numbers in reply["trace"].items() if isinstance(numbers, list)}
        return answer
