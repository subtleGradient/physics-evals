# The contract

Three kinds of thing live in this repository, and they meet only through the
capability catalogue.

| thing | owns | never sees |
|---|---|---|
| **capability** (`spec/capabilities.d/*.yaml`) | a question about nature: operational inputs, observable outputs, dimensions | any theory, any data |
| **eval** (`evals/<domain>/<id>/`) | measured data, their uncertainties, which capabilities to ask, how to score | how any theory works |
| **theory** (`theories/<id>/`) | answers to capabilities, and a list of its free parameters | the data (it runs in a sandbox that cannot read `evals/`) |

The harness (`pe/`) asks each theory the questions each eval needs, fits the
theory's declared parameters on its behalf, scores, probes and measures.

## 1. Capabilities

```yaml
gravity.orbit.periapsis_advance:
  doc: |
    What is being asked, in words a physicist from any school would accept.
  assumes: "optional: anything the question presupposes"
  inputs:
    mu: {dims: "L^3 T^-2", doc: "..."}
    a:  {dims: "L"}
    e:  {dims: ""}
    n:  {dims: "", discrete: true}        # quantum numbers, counts: never nudged
  outputs:
    advance_per_orbit: {dims: "", noise: {lo: 1.0e-10, hi: 1.0e-3, log: true, signed: true}}
    v: {dims: "L T^-1", shape_like: r, noise: {lo: 1.0e3, hi: 1.0e6, log: true}}
```

- Quantities are plain numbers or arrays in a **coherent unit system**; `dims`
  gives exponents of M, L, T, I, K. Angles are radians. No eV, no parsecs, no
  arcseconds cross the boundary: evals convert.
- Inputs may be scalars or arrays. An output with `shape_like: x` has the
  shape of input `x`; every other output is a scalar.
- Every output declares a `noise` range in SI: what one would guess before
  having a theory. The noise theory draws from it.
- Name capabilities by what is observed (`cosmology.distance_modulus`), not by
  how a theory computes it. Prefer few, general capabilities: many evals per
  capability is the goal.
- **Levels.** Some capabilities are low-level (a metric function, an expansion
  rate) and some are observables. **Adapters** in `pe/adapters/` derive
  observables from lower levels under a stated assumption, so a theory that
  supplies only `cosmology.expansion_rate` is scored on every distance eval. A
  theory that rejects the assumption answers the observable directly; direct
  answers win. The route taken is recorded in the results.

## 2. Theories

```
theories/<id>/
  theory.yaml          id, name, kind, summary, sources, parameters, variants
  theory.py            three lines: load the cap_*.py files and serve
  cap_<domain>.py      def register(T): ... @T.capability("...") def f(ctx, **inputs): return {...}
  parameters.d/<domain>.yaml   optional: more parameters and sources, one file per domain
  <anything>.py        shared code the cap files import
```

A capability function receives `ctx` and the inputs by name, and returns a dict
with every output.

- `ctx.const["c"]`: measured constants (`pe/constants.py`). Reads are recorded.
- `ctx.params["Omega_m"]`: the theory's declared parameters; the harness chooses the values.
- `ctx.options`: the options of the variant being run.
- `raise Declined("reason")`: no prediction for this question.
- `ctx.assume("statement")`: this answer rests on something the code does not
  derive (a limit taken from the literature, a regime assumed). Declared
  assumptions are printed next to the result in `results/DETAILS.md`.

Rules (the first is enforced; the second and fourth are probed on a sample of
questions; the third is counted):

1. **No data.** A theory may not read `evals/` or `results/`; the sandbox denies it.
2. **No units.** Use the inputs and constants as given; never type a conversion
   factor or a dimensional number. A dimensional quantity the theory needs is
   either derived from constants or declared as a parameter with `dims`.
3. **No hidden knobs.** Every adjustable number is a declared parameter. Typed
   numeric literals are counted.
4. **Pure.** The same request gets the same answer.

Parameters:

```yaml
parameters:
  - name: Omega_m
    dims: ""
    prior: {lo: 0.05, hi: 0.95}          # add 'log: true' for a scale parameter
    doc: "present matter density in units of critical"
  - name: halo_v200
    dims: "L T^-1"
    scope: object                         # one value per object; the eval fits it
    prior: {lo: 1.0e4, hi: 1.0e6, log: true}
  - name: n_colors
    fixed: 3                              # a choice, not a fit; still visible
```

Global parameters are fitted by the harness on **train** evals and frozen for
**test** evals. The theory code cannot fit anything: it never sees a residual.

`kind` is one of `reference` (the standard stack), `candidate`, `baseline`
(older or simpler theories kept as yardsticks) or `control` (noise, lookup).

`variants` lets one code base stand for several inequivalent choices
(`binyamin-at@isotropic`, `binyamin-at@areal`); each is a leaderboard row.

### Other languages

A theory is any program that answers JSON lines on stdin/stdout; set
`entry: ["bun", "theory.js"]` (or anything else) in `theory.yaml`.

```
-> {"op": "hello"}
<- {"ok": true, "protocol": 1, "capabilities": ["gravity.orbit.periapsis_advance"]}
-> {"op": "call", "cap": "...", "inputs": {...}, "params": {...}, "const": {...}, "options": {...}, "seed": 0}
<- {"ok": true, "outputs": {...}, "used_const": ["c"], "used_params": []}
<- {"ok": false, "kind": "declined" | "error", "error": "..."}
-> {"op": "bye"}
```

## 3. Evals

```
evals/<domain>/<id>/
  eval.yaml     id, title, question, split (train|test), reference, sources, pass_p
  eval.py       class Eval(pe.evals.Eval): load(), requests(), model()
  data/         the measured values, small and in plain text, with provenance
  SOURCES.md    where every number came from: file, table, page; how it was extracted
```

```python
from pe.evals import Eval as Base, Request

class Eval(Base):
    def load(self):                 # the data; runs once
        self.z, self.y, self.cov = ...
        self.nuisance = np.ones((len(self.y), 1))   # optional: directions every theory gets free
    def requests(self):             # questions, inputs only, SI
        return [Request("mu", "cosmology.distance_modulus", z=self.z)]
    def model(self, answers):       # predictions aligned with self.y, in the data's units
        return answers["mu"]["mu"]
```

- Scoring is Gaussian: χ² with `self.sigma` or a full `self.cov`. Nuisance
  columns (an unknown absolute magnitude, say) are profiled analytically and are
  the same for every theory.
- A theory **passes** when its p-value is at least `pass_p` (default 0.001).
- `split: train` lets theories fit parameters on this eval. Everything else is
  `test`. An eval may instead set `self.fit_mask` (boolean per point): fits use
  the masked points, the score uses the rest.
- `reference`: the theory expected to pass (normally `standard`). `null`
  declares an open problem that nothing yet passes.
- `slack: false` in `eval.yaml` scores frozen parameters as point values, with no
  allowance for their uncertainty. Use it where carrying parameters over is the
  question (extrapolation evals).
- `partial: true` in `eval.yaml` lets a theory answer NaN for points it does not
  cover. It is scored on the rest and its skill is multiplied by the fraction
  covered, so declining the hard points is never free.
- Evals that need per-object parameters override `evaluate_theory`.
- An eval is theory-agnostic if its inputs are things one measures and its
  outputs are things one observes. If a number in `data/` was itself obtained
  by assuming a theory (a mass from a GR fit, say), say so in `SOURCES.md`.

## 4. Scores and metadata

For each theory and eval: verdict, χ², p, and **distance** D = √(χ²/N) (1 means
"as good as the data"). **Skill** = 1 − ln max(D,1) / ln D₀, clipped to
[0, 1], where D₀ is the distance of a prediction with no content: the median
over seeds of the noise theory, or the prediction "zero everywhere" when that
is closer to the data (and the data are not themselves consistent with zero).
Skill is the fraction of the decades between knowing nothing and the data's
precision that the theory covers. It is the number to push up one commit at a
time.

For each theory: free parameters (global and per-object), measured constants
read, lines of code, typed digits, compressed size, bits of data explained per
bit of theory, runtime, and three integrity probes (repeat, unit covariance,
continuity; see `docs/INTEGRITY.md`).

## 5. Controls

`python3 -m pe check` fails unless: the noise theory fails every eval; every
eval's reference theory passes it; the lookup theory (a memorised table) passes
on score and is caught by the probes and by its size; lookup-smart (a careful
table) passes every probe and is caught by its size; no other theory trips a
probe.
