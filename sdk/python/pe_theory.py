"""Optional helper for theories written in Python.

    from pe_theory import observable, Abstain, serve

    @observable("orbit.perihelion_advance")
    def perihelion(inputs, ctx):
        gm = ctx.constants["G"] * inputs["central_mass_kg"]
        ...
        return {"advance_rad_per_orbit": value}

    if __name__ == "__main__":
        serve()          # also imports every modules/*.py next to the caller

ctx.constants    the measured constants listed in theory.yaml, and only those
ctx.parameters   the parameter values declared in theory.yaml
ctx.outputs      {name: {"unit", "n"}} for the requested outputs
ctx.calibration  None, or {"inputs", "targets", "sigma"} data the theory may fit

To reuse another theory's module (declared under 'borrows' in the manifest):
    from pe_theory import borrow
    borrow("status-quo", "modules/gravity.py")

Return {output: number | list | numpy array}.  To state the theory's own
uncertainty or the number of parameters it fitted to the calibration data,
return (outputs, {"sigma": {...}, "fitted": k}).  Raise Abstain("why") to
decline.  Nothing here is required: the protocol is plain JSON lines.
"""
import importlib.util
import json
import os
import sys
import traceback
from pathlib import Path

_REGISTRY = {}
_CAPTURE = None


class Abstain(Exception):
    """The theory makes no prediction for this question."""


class Context:
    constants = {}
    parameters = {}

    def __init__(self, request):
        self.outputs = request.get("outputs", {})
        self.calibration = request.get("calibration")
        self.observable = request.get("observable")


def observable(name):
    def register(function):
        if _CAPTURE is not None:
            _CAPTURE[name] = function
            return function
        if name in _REGISTRY:
            raise RuntimeError(f"observable {name} registered twice")
        _REGISTRY[name] = function
        return function
    return register


def borrow(theory, relative, only=None, exclude=()):
    """Reuse another theory's module: register its observables in this theory.

        borrow("status-quo", "modules/gravity.py", exclude=["gyro.precession"])

    The other theory must be listed under 'borrows' in this theory's manifest
    (that is what lets the sandbox read it, and what puts the "borrows" flag
    on the scoreboard).  The borrowed code runs with this theory's constants
    and parameters.  Returns the module, so that its functions can be wrapped.
    """
    global _CAPTURE
    base = Path(os.environ["PE_THEORIES"]) / theory
    path = base / relative
    name = f"borrowed_{theory}_{path.stem}".replace("-", "_")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    previous, _CAPTURE = _CAPTURE, {}
    sys.path.insert(0, str(base))
    try:
        spec.loader.exec_module(module)
        captured = _CAPTURE
    finally:
        _CAPTURE = previous
        sys.path.remove(str(base))
    for observable_name, function in captured.items():
        if (only is not None and observable_name not in only) or observable_name in exclude:
            continue
        if observable_name in _REGISTRY:
            raise RuntimeError(f"observable {observable_name} is already registered; cannot borrow it from {theory}")
        _REGISTRY[observable_name] = function
    return module


def _traced(function, inputs, context, base):
    """Call the observable and record which lines of the theory's files (its own and borrowed ones) ran.

    The harness asks for this once per eval (request field "trace") to measure how much of a theory's working code
    serves more than one pack, and how much of it is borrowed.  Only files under the theory's directory and under
    the other theories' directories are followed; libraries and this helper are not."""
    theories = Path(os.environ.get("PE_THEORIES", base.parent)).resolve()
    labels, seen = {}, set()

    def label_of(filename):
        if filename not in labels:
            label = None
            try:
                if filename.startswith("<frozen"):                  # the interpreter's own import machinery
                    labels[filename] = None
                    return None
                if filename.startswith("<") or not os.path.isfile(filename):
                    # Code compiled from a string has no file (or names one that is not there): reported, so that
                    # the harness can say that this row's lines say nothing.
                    labels[filename] = "dynamic:" + filename[:40]
                    return labels[filename]
                path = Path(filename).resolve()
                if base in path.parents:
                    label = "own:" + str(path.relative_to(base))
                elif theories in path.parents:
                    relative = path.relative_to(theories)
                    label = "borrowed:" + str(relative)
            except (OSError, ValueError):
                label = None
            labels[filename] = label
        return labels[filename]

    def tracer(frame, event, argument):
        label = label_of(frame.f_code.co_filename)
        if label is None:
            return None
        if event == "line":
            seen.add((label, frame.f_lineno))
        return tracer

    sys.settrace(tracer)
    try:
        result = function(inputs, context)
    finally:
        sys.settrace(None)
    lines = {}
    for label, number in seen:
        lines.setdefault(label, []).append(number)
    return result, {label: sorted(numbers) for label, numbers in lines.items()}


def _plain(value):
    if hasattr(value, "tolist"):
        return value.tolist()
    if isinstance(value, dict):
        return {key: _plain(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(item) for item in value]
    return value


def _load_modules(directory):
    sys.path.insert(0, str(directory))       # modules may import one another by name
    for path in sorted(Path(directory).glob("*.py")):
        if path.name.startswith("_"):
            continue
        spec = importlib.util.spec_from_file_location(f"theory_module_{path.stem}", path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)


def serve(modules="modules"):
    protocol_out = sys.stdout
    sys.stdout = sys.stderr          # stray prints must not corrupt the protocol stream
    base = Path(sys.argv[0]).resolve().parent
    sys.path.insert(0, str(base))
    if (base / modules).is_dir():
        _load_modules(base / modules)

    def reply(message):
        protocol_out.write(json.dumps(_plain(message), separators=(",", ":")) + "\n")
        protocol_out.flush()

    for line in sys.stdin:
        if not line.strip():
            continue
        request = json.loads(line)
        kind = request.get("type")
        if kind == "hello":
            Context.constants = request.get("constants", {})
            Context.parameters = request.get("parameters", {})
            reply({"type": "ready", "observables": sorted(_REGISTRY)})
        elif kind == "predict":
            function = _REGISTRY.get(request["observable"])
            if function is None:
                reply({"id": request["id"], "abstain": "observable not implemented"})
                continue
            try:
                trace = None
                if request.get("trace"):
                    result, trace = _traced(function, request["inputs"], Context(request), base)
                else:
                    result = function(request["inputs"], Context(request))
                extras = {}
                if isinstance(result, tuple):
                    result, extras = result
                message = {"id": request["id"], "outputs": result}
                if trace is not None:
                    message["trace"] = trace
                message.update({key: extras[key] for key in ("sigma", "fitted") if key in extras})
                reply(message)
            except Abstain as reason:
                reply({"id": request["id"], "abstain": str(reason) or "abstain"})
            except Exception as error:  # report, keep serving
                traceback.print_exc(file=sys.stderr)
                reply({"id": request["id"], "error": f"{type(error).__name__}: {error}"})
        elif kind == "bye":
            break
