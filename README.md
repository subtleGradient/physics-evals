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

## Where things stand

75 evals in nine domains (solar system, strong gravity, preferred-frame tests,
cosmology, galaxies, atoms, nuclei, particles, laboratory continuum physics),
all built from measured data with provenance. 15 of them are declared open
problems that the reference does not pass. 29 theory variants.

![skill matrix](results/skill-matrix.png)

| theory | pass | partial | fail | no prediction | skill, all evals | fitted parameters |
|---|---|---|---|---|---|---|
| `noise` (control) | 0 | 0 | 75 | 0 | 0.02 | 0 |
| `standard`: GR + ΛCDM + Standard Model | 57 | 0 | 13 | 5 | 0.86 | 25, plus 134 per galaxy |
| `claude-medium@elastic` | 31 | 0 | 0 | 44 | 0.41 | 3 |
| `claude-medium@capillary` | 23 | 0 | 7 | 45 | 0.36 | 4 |
| `binyamin-at@areal` | 15 | 1 | 18 | 41 | 0.32 | 2 |
| `binyamin-at@isotropic` | 12 | 1 | 21 | 41 | 0.28 | 2 |
| `lookup-smart` (control: a careful table) | 55 | 0 | 12 | 8 | 0.83 | 0, and 263,293 typed digits |

The full table, with the qualifiers on each pass count, is
[LEADERBOARD.md](LEADERBOARD.md); every number behind it is in
[results/DETAILS.md](results/DETAILS.md).

What the first run says:

- **The controls hold.** Noise fails all 75. The standard stack passes every
  eval that names it as reference; its 13 failures are all declared open
  problems (the distance-ladder value of H₀, rotation curves at the data's own
  smoothness, glass aging, nuclear masses at 0.5 MeV, light nuclei, and others).
- **The standard stack's weak spot is galaxies.** It answers rotation curves
  with two fitted numbers per galaxy and makes no parameter-free prediction
  for the acceleration relation, the Tully–Fisher relation or the lensing
  relation. A single acceleration scale (`mond`, `claude-medium@capillary`)
  passes three of the five galaxy evals, and the one such theory here that
  also answers cosmology fails it for lack of a cold component. No theory here
  passes both sets without per-galaxy fits. That is the open ground.
- **Binyamin's model, extracted with permalinks and nothing added**, passes the
  solar-system tests that depend only on the static field, with one metric
  form (the other fails Mercury by a factor 4/3 and the black-hole shadow); it
  fails where the sources commit to a formula that the data contradict (the
  strong coupling, the supernova distance law, hydrogen levels without the
  reduced mass, longitudinal gravitational waves) and makes no prediction on
  41 evals. See [theories/binyamin-at](theories/binyamin-at/README.md).
- **A continuum model can pass every gravity eval**, and
  `claude-medium@elastic` does: 31 passes, no failures. It does so by being
  general relativity in other variables plus a dust component, which is worth
  knowing and is not a discovery. See
  [theories/claude-medium](theories/claude-medium/README.md) for what it
  derives, what it quotes, and what it cannot do.
- **Passing is cheap; passing with less is the game.** A table that memorised
  the reference's answers passes 55 evals and every integrity probe. Only its
  size gives it away. The columns that count parameters, fixed inputs, typed
  digits and description length are the part of the leaderboard to read first.

Two independent reviews and a Lean track shaped these numbers:
[docs/REVIEW.md](docs/REVIEW.md) (fairness and correctness of evals and
theories), [docs/REDTEAM.md](docs/REDTEAM.md) (attacks on the harness, and what
cannot be closed), [formal/](formal/README.md) (machine-checked claims,
cross-checked against the code).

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
Node.js for the one theory written in JavaScript. A full run takes about three
minutes on four cores.

## Layout

| path | what |
|---|---|
| [SPEC.md](SPEC.md) | the contract between evals, theories and the harness |
| `spec/` | the capability catalogue: the shared vocabulary of questions |
| `evals/<domain>/<id>/` | question, data with provenance, scoring |
| `theories/<id>/` | implementations; one directory each |
| `pe/` | the harness; `pe/adapters/` derive observables from lower-level answers |
| [LEADERBOARD.md](LEADERBOARD.md), `results/` | generated |
| [docs/](docs/) | process, integrity, the two reviews, datasets, what to build next |
| [formal/](formal/README.md) | Lean statements about theories, judged by the Lean comparator and cross-checked against the implementations |
| `tests/` | harness self-tests, a regression test per review finding, the Lean cross-check |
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
