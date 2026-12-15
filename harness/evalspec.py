"""Loading evals.

An eval is a directory  evals/<pack>/<name>/  holding

  eval.yaml   what is asked, of which observable, how it is scored, where the
              data came from, and which assumptions are baked into the data
  build.py    build(ctx) -> {"cases": [...]}  turns the dataset into cases

A case is one statistically independent block of data:

  id           unique within the eval
  inputs       {name: number | [numbers] | string}   -- all a theory ever sees
  targets      {output: number | [numbers]}          -- never shown to a theory
  sigma        {output: number | [numbers]}          1-sigma, uncorrelated part
  cov          {output: [[...]]}                     optional full covariance (replaces sigma)
  corr_frac    {output: f | [f]}                     optional fully correlated fractional error:
                                                     adds (f*target)(f*target)^T to the covariance
  free_offset  {output: true}                        optional additive nuisance, profiled out
  calibration  {"inputs": {...}, "targets": {...}, "sigma": {...}}   optional data the theory
                                                     may fit to; what it does with it is measured
  meta         anything for reports

build() may also return "probe_inputs": [{"inputs": {...}, "n": {output: count}}],
questions with no measured answer (a planet that does not exist, a nuclide that
has not been measured).  They are asked but not scored: a theory answers them,
a table of results cannot.  Use them where inputs are integers or categories
and the jitter probe cannot scale them.

The harness, not the theory, imports build.py.
"""
import hashlib
import importlib.util
import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import yaml

from . import paths


class EvalError(Exception):
    pass


@dataclass
class BuildContext:
    eval_dir: Path

    def data(self, relative):
        """A vendored file under data/."""
        path = paths.DATA / relative
        if not path.exists():
            raise EvalError(f"vendored data file missing: data/{relative}")
        return path

    def uploads(self, relative):
        """A large referenced file under the uploads root; DataMissing if absent."""
        path = paths.uploads_root() / relative
        if not path.exists():
            raise DataMissing(f"referenced dataset not present: {path} (set PE_UPLOADS)")
        return path

    def local(self, relative):
        return self.eval_dir / relative

    def pack_module(self, name="_shared"):
        """Import evals/<pack>/<name>.py, code shared by the evals of one pack."""
        path = self.eval_dir.parent / f"{name}.py"
        spec = importlib.util.spec_from_file_location(f"pe_pack_{self.eval_dir.parent.name.replace('-', '_')}_{name}", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module


class DataMissing(EvalError):
    pass


@dataclass
class Eval:
    id: str
    directory: Path
    spec: dict
    cases: list = field(default_factory=list)
    probe_inputs: list = field(default_factory=list)

    @property
    def observable(self):
        return self.spec["observable"]

    @property
    def outputs(self):
        return self.spec["outputs"]


REQUIRED = ("id", "title", "question", "observable", "outputs", "scoring", "data", "theory_laden")


def discover():
    """Every eval id, sorted."""
    found = []
    for spec in sorted(paths.EVALS.glob("*/*/eval.yaml")):
        found.append(f"{spec.parent.parent.name}/{spec.parent.name}")
    return found


def load_spec(eval_id):
    directory = paths.EVALS / eval_id
    path = directory / "eval.yaml"
    if not path.exists():
        raise EvalError(f"no such eval: {eval_id}")
    spec = yaml.safe_load(path.read_text(encoding="utf-8"))
    missing = [key for key in REQUIRED if key not in spec]
    if missing:
        raise EvalError(f"{eval_id}/eval.yaml lacks: {', '.join(missing)}")
    if spec["id"] != eval_id:
        raise EvalError(f"{eval_id}/eval.yaml declares id {spec['id']!r}")
    for name, output in spec["outputs"].items():
        prior = output.get("prior")
        if prior and not all(isinstance(prior.get(key), (int, float)) for key in ("lo", "hi")):
            raise EvalError(f"{eval_id}: output {name}: prior lo/hi must be numbers (YAML reads 1.0e15 as text; write 1.0e+15)")
        if not prior or prior.get("kind") not in ("uniform", "loguniform") or not prior["hi"] > prior["lo"]:
            raise EvalError(f"{eval_id}: output {name} needs prior: {{kind: uniform|loguniform, lo, hi}}")
        if prior["kind"] == "loguniform" and prior["lo"] <= 0:
            raise EvalError(f"{eval_id}: output {name}: loguniform prior needs lo > 0")
    return directory, spec


def split_of(eval_id, case_id, holdout_fraction):
    """Deterministic dev/holdout assignment by hash, stable under reordering."""
    if not holdout_fraction:
        return "dev"
    digest = hashlib.sha256(f"{eval_id}::{case_id}".encode()).digest()
    return "holdout" if int.from_bytes(digest[:4], "big") / 2**32 < holdout_fraction else "dev"


def _as_array(value):
    return np.atleast_1d(np.asarray(value, dtype=float))


def load(eval_id):
    """Spec plus built, validated cases."""
    directory, spec = load_spec(eval_id)
    module_path = directory / "build.py"
    module_spec = importlib.util.spec_from_file_location(f"pe_eval_{eval_id.replace('/', '_').replace('-', '_')}", module_path)
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    built = module.build(BuildContext(directory))
    cases = built["cases"]
    if not cases:
        raise EvalError(f"{eval_id}: build() returned no cases")
    seen = set()
    fraction = spec.get("holdout_fraction", 0.0)
    for case in cases:
        if case["id"] in seen:
            raise EvalError(f"{eval_id}: duplicate case id {case['id']}")
        seen.add(case["id"])
        case.setdefault("meta", {})
        case.setdefault("split", split_of(eval_id, case["id"], fraction))
        for name in case["targets"]:
            if name not in spec["outputs"]:
                raise EvalError(f"{eval_id}/{case['id']}: target {name} is not a declared output")
            target = _as_array(case["targets"][name])
            if not np.all(np.isfinite(target)):
                raise EvalError(f"{eval_id}/{case['id']}: non-finite target {name}")
            if name in case.get("cov", {}):
                cov = np.asarray(case["cov"][name], dtype=float)
                if cov.shape != (target.size, target.size):
                    raise EvalError(f"{eval_id}/{case['id']}: cov shape {cov.shape} for {target.size} targets")
            else:
                sigma = np.broadcast_to(_as_array(case["sigma"][name]), target.shape)
                if not np.all(sigma > 0):
                    raise EvalError(f"{eval_id}/{case['id']}: sigma must be positive for {name}")
    return Eval(eval_id, directory, spec, cases, list(built.get("probe_inputs", [])))


def canonical(value):
    """JSON-ready copy with numpy removed and floats left exact."""
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [canonical(item) for item in value]
    if isinstance(value, np.ndarray):
        return [canonical(item) for item in value.tolist()]
    if isinstance(value, (np.floating,)):
        return float(value)
    if isinstance(value, (np.integer,)):
        return int(value)
    return value


def question_key(observable, inputs, outputs):
    """Stable identity of a question (observable, inputs, requested output names)."""
    text = json.dumps({"observable": observable, "inputs": canonical(inputs), "outputs": sorted(outputs)},
                      sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode()).hexdigest()[:20]
