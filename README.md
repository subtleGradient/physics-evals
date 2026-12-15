# physics-evals

Theory-agnostic, implementation-agnostic tests for theories of physics.

[TodoMVC](https://todomvc.com) made front-end frameworks comparable by having
each implement the same small application against the same tests. This
repository does that for physical theories. Each **eval** is a real measurement
with its uncertainty and a question phrased in no theory's vocabulary. Each
**theory** is a program that answers such questions. The harness asks, scores,
and measures what each theory needed in order to answer.

It exists to support one way of working: improve a theory in small steps, each
one checked against nature, with a number that moves before anything turns
green. See [docs/PROCESS.md](docs/PROCESS.md).

RESULTS_SUMMARY

## The idea in one example

```yaml
# spec/capabilities.yaml — a question
gravity.orbit.periapsis_advance:
  inputs:  {mu: "L^3 T^-2", a: "L", e: ""}
  outputs: {advance_per_orbit: ""}
```
```python
# evals/solar/mercury-perihelion/eval.py — a measurement (abridged)
def requests(self): return [Request("mercury", "gravity.orbit.periapsis_advance", mu=MU_SUN, a=A, e=E)]
def model(self, answers): return [to_arcsec_per_century(answers["mercury"]["advance_per_orbit"])]
```
```python
# theories/<yours>/cap_solar.py — an answer
@T.capability("gravity.orbit.periapsis_advance")
def periapsis_advance(ctx, mu, a, e):
    c = ctx.const["c"]
    return {"advance_per_orbit": 6 * math.pi * mu / (c * c * a * (1 - e * e))}
```

The eval does not know how any theory works. The theory never sees the
measured value: it runs in a sandbox that cannot read `evals/`. Its free
parameters, if it declares any, are fitted by the harness on training evals and
frozen for the rest.

## What is measured besides right and wrong

- **Skill**, 0 to 1: how much of the distance from random noise to the data's
  own precision a theory covers, in decades. It moves long before a verdict
  flips, which is what makes small steps visible.
- **Cost**: free parameters, per-object parameters, measured constants consumed,
  typed digits, code size, and the bits of data explained per bit of theory.
- **Integrity**: three probes (repeatability, unit covariance, continuity) that
  a derivation passes and a careless table does not; size columns for the
  careful one. See [docs/INTEGRITY.md](docs/INTEGRITY.md) for what this does and
  does not establish.
- **Coverage**: "no prediction" is shown separately from "fail".

## Controls

The suite tests itself on every run (`python3 -m pe check`):

- `noise`: the right shape with random content. It must fail every eval.
- `standard`: the reference. It must pass every eval that names it.
- `lookup`: a table that memorised the answers. It must pass on score and be
  caught by the probes and by its size.
- `lookup-smart`: a careful table built to pass every probe. It must be caught
  by its size alone.

## Quick start

```sh
sudo apt install bubblewrap       # once: the sandbox (tools/install_landrun.sh is a weaker fallback)
python3 -m pe run                 # every theory on every eval; writes LEADERBOARD.md
python3 -m pe explain binyamin-at@isotropic mercury-perihelion
python3 -m pe check
```

Python 3.12 with numpy, scipy, pyyaml, mpmath; matplotlib for the figure;
Node.js for the one theory written in JavaScript.

## Layout

| path | what |
|---|---|
| [SPEC.md](SPEC.md) | the contract between evals, theories and the harness |
| `spec/` | the capability catalogue: the shared vocabulary of questions |
| `evals/<domain>/<id>/` | question, data with provenance, scoring |
| `theories/<id>/` | implementations; one directory each |
| `pe/` | the harness; `pe/adapters/` derive observables from lower-level answers |
| [LEADERBOARD.md](LEADERBOARD.md), `results/` | generated |
| [docs/](docs/) | process, integrity, datasets, what to build next |
| [AGENTS.md](AGENTS.md) | working rules for AI assistants |

## Adding a theory

Copy `theories/nordstrom` (JavaScript, 60 lines) or `theories/mond` (Python),
declare parameters in `theory.yaml`, answer whichever capabilities the theory
speaks to, and run. A theory that answers one low-level capability (a static
metric, an expansion rate, an acceleration relation) is scored on every eval
the adapters can reach from it.

## Adding an eval

See "Growing the suite" in [docs/PROCESS.md](docs/PROCESS.md). The short form:
real data with provenance, a question in nobody's vocabulary, noise must fail,
the reference must pass or the eval is declared open.
