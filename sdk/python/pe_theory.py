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
ctx.outputs      {name: {"unit", "n", "prior"}} for the requested outputs
ctx.calibration  None, or {"inputs", "targets", "sigma"} data the theory may fit

Return {output: number | list | numpy array}.  To state the theory's own
uncertainty or the number of parameters it fitted to the calibration data,
return (outputs, {"sigma": {...}, "fitted": k}).  Raise Abstain("why") to
decline.  Nothing here is required: the protocol is plain JSON lines.
"""
import importlib.util
import json
import sys
import traceback
from pathlib import Path

_REGISTRY = {}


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
        if name in _REGISTRY:
            raise RuntimeError(f"observable {name} registered twice")
        _REGISTRY[name] = function
        return function
    return register


def _plain(value):
    if hasattr(value, "tolist"):
        return value.tolist()
    if isinstance(value, dict):
        return {key: _plain(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(item) for item in value]
    return value


def _load_modules(directory):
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
                result = function(request["inputs"], Context(request))
                extras = {}
                if isinstance(result, tuple):
                    result, extras = result
                message = {"id": request["id"], "outputs": result}
                message.update({key: extras[key] for key in ("sigma", "fitted") if key in extras})
                reply(message)
            except Abstain as reason:
                reply({"id": request["id"], "abstain": str(reason) or "abstain"})
            except Exception as error:  # report, keep serving
                traceback.print_exc(file=sys.stderr)
                reply({"id": request["id"], "error": f"{type(error).__name__}: {error}"})
        elif kind == "bye":
            break
