# Writing a theory

A theory is a directory under `theories/` with a manifest and an executable that
speaks the [protocol](PROTOCOL.md). The language is free.

    theories/<name>/theory.yaml           manifest
    theories/<name>/observables.d/*.yaml  optional manifest fragments, one per domain
    theories/<name>/main.py               entry point (or any command)
    theories/<name>/modules/*.py          one module per domain, loaded automatically by the Python SDK
    theories/<name>/README.md             postulates, derivations, known failures
    theories/<name>/derivations/          notes, fit scripts, Lean; not readable at run time, not charged

## Manifest

```yaml
name: my-theory
version: "0.3"
kind: continuum            # status-quo | historical | alternative | continuum | fixture
summary: one paragraph
command: [python3, main.py]
constants: [c, G]          # measured constants consumed; you get these and no others
parameters:
  - name: a0_m_s2
    value: 1.2e-10
    status: fitted         # fitted | postulated | measured | derived
    fitted_on: [galaxies/sparc-rotation-curves (dev split)]
    note: acceleration scale of the phonon force
observables:
  galaxy.rotation_curve:
    status: derived        # derived | postulated | fitted | lookup
    module: modules/galaxies.py
    from: [postulate P3]
references:
  - https://github.com/owner/repo/blob/<commit>/path#L10-L40
```

A compiled theory adds a build step, which the harness runs in a sandboxed copy of
the row's run-time files when no product was built from the current sources
(see [theories/bohr-lean](../theories/bohr-lean/), Lean 4):

    build:
      command: [lake, build]
      creates: .lake/build/bin/bohr
    command: [.lake/build/bin/bohr]

### Bend theories

A theory can be written in [Bend 2](https://bend-lang.com) (`bend guide` teaches the
language). The SDK in [sdk/bend/pe.bend](../sdk/bend/pe.bend) runs the protocol loop,
parses each request into typed values and writes the reply, so the row writes one
function and none of the JSON. The SDK is not charged, like
`sdk/python/pe_theory.py`:

    # theory.yaml
    build:
      command: [bend, main.bend, -o, .build/theory]
      creates: .build/theory
    command: [.build/theory]

```python
# main.bend
import Base
import ./pe_sdk/pe.bend as PE

def answer.is(+hello: PE.Hello, +request: PE.Request, rotation: Bool) -> PE.Reply:
  match rotation:
    case True{}:
      PE.output("v_circ_kms", PE.map(~F32.sqrt, PE.nums_or(PE.inputs(request), "radius_kpc")))
    case False{}:
      PE.abstain("this theory says nothing about that")

def answer(+hello: PE.Hello, +request: PE.Request) -> PE.Reply:
  answer.is(hello, request, PE.asks(request, "galaxy.rotation_curve"))

def main() -> IO(Unit):
  PE.serve(~answer)
```

The build runs sandboxed in a copy of the row with the SDK added as `pe_sdk/`. To build
by hand, link it: `ln -s ../../sdk/bend theories/<name>/pe_sdk`. A link is not one of
the row's files, so it is never read, copied or charged. Comments in `.bend` files are
not charged, the same as in Python and Lean (`--` and nested `/- -/`, doc comments included:
the row is staged and built without them). A Nat literal such as `299792458n` counts as a number.
The binary is built in the harness's cache and is not charged; the source is.

- **Reading a request.** `PE.inputs(request)` gives the inputs as `PE.Values`
  (name → value), and so do `PE.constants(hello)`, `PE.parameters(hello)` and
  `PE.calibration.{inputs,targets,sigma}(c)`. Read them with `PE.num`, `PE.nums`,
  `PE.rows`, `PE.str`, `PE.num_text` or `PE.json`, which return a `Maybe`, or with
  `PE.has`. `PE.num_or`, `PE.nums_or`, `PE.constant_or` and `PE.parameter_or` take a
  default instead. `PE.wanted(request, name)` is the `n` of a requested output.
  `PE.calibration(request)` is a `Maybe<&2, PE.Calibration>`.
- **Replying.** Use `PE.output(name, xs)`, `PE.answer([PE.out(name, xs), ...])`,
  `PE.answer_with(values, sigma, fitted)`, `PE.abstain(reason)` or `PE.error(message)`.
  These build a `PE.Reply`: `Outputs{values, sigma, fitted}`, `Abstain{reason}` or
  `Error{message}`.
- **Numbers.** Base has `F32` (with sqrt, exp, log, pow, sin, atan2) and no `F64`.
  Values are read as F32, which keeps about 7 significant digits and covers
  roughly 1e-38 to 3e38. Choose units that stay inside that range. A row that needs
  double precision can take the number's text with `PE.num_text`, run it through an
  F64 library kept in its own files (and so charged), and answer with
  `PE.OutputText{name, texts}`.
- **Lists.** Lists of numbers are `List<&2, F32>`, which can be reused. Base's
  `List.map` only works on single-use lists, so use `PE.map(~f, xs)` and
  `PE.map2(~f, xs, ys)` instead.
- **Builds.** A build takes 1 to 2 s, and the build sandbox has no network. A
  BendHub import (`import 0x<hash>/...` or `name@version/...`) resolves only if it is
  in the vendored cache (below). Otherwise, copy the code into the row's own files,
  where it is charged. `bend main.bend --check-only` reports SOME PROOFS FAIL because
  the SDK's loop and JSON code are `@unsafe`. That is expected and does not stop the
  build.

#### Vendored libraries: free, like numpy

General mathematics written in Bend, for example from the packages in
`bend-stuff/math-physics`, can be vendored into `sdk/bend/lib/<name>/`. A row then
imports it without paying for it, the way a Python row imports numpy:

    import ./pe_sdk/lib/linalg/linalg.bend as LA     # dense F32 linear algebra (robinmarin/bend-quant)

[sdk/bend/lib/VENDORED.md](../sdk/bend/lib/VENDORED.md) lists each package, where it
came from, its licence, what it provides and its import line. Each package's
`PROVENANCE` file records the upstream commit and the sha256 of every file. The build
copies `sdk/bend` into the row's build as `pe_sdk/`. BendHub packages that the
vendored code imports come from `sdk/bend/lib/hub/`, which the build gives to `bend`
as its package cache, so they resolve without the network and are still checked
against their content hash.

To vendor a package:

    tools/vendor_bend.py add robinmarin_bend-quant/linalg linalg --entry linalg.bend \
        --provides "dense F32 linear algebra: ..."
    tools/vendor_bend.py check

Vendor only what a row uses, and only entry files the row imports. Leave out proofs,
benchmarks and checks.

**The rule.** A free library must contain only mathematics or infrastructure: no
measured physical constant, no table of physical results, no fitted physics. This is
the same policy that hides `scipy.constants` and astropy from Python rows
(`CONSTANT_LIBRARIES` in `harness/theory.py`). `tools/vendor_bend.py check` and
`tests/test_bend.py` (via `harness/vendored.py`) scan every vendored `.bend` file,
comments removed, and fail on two kinds of finding:

- a numeric literal of four or more significant digits whose leading digits match a
  constant the harness hands out (`harness/constants.py`), or a common form of one in
  other units (m_e in MeV, ħc in MeV fm, 1/α, ...);
- an identifier that names a physical constant (`speed_of_light`, `planck`,
  `boltzmann`, ...).

The scan also counts dense literals (five or more significant digits) in each file
for a reviewer to look at. Series coefficients and bit patterns are expected there;
data is not. If a finding is a reviewed coincidence, list it in `sdk/bend/lib/ALLOW`
with the reason. Physics itself, constants included, belongs in the row, where it is
charged.

When a theory is an extraction of someone else's work, an observable whose answer
its author never printed, and which was worked out here as a consequence of what
the author did state, carries `stated: false`. Its cells are flagged `implied`, so
that a failure on our inference does not read as a failure of a printed prediction.

A choice made with data that no number records (a functional form selected among
candidates on the dev split) is declared as a charge,

    charges:
      - {bits: 12, reason: "response law selected among four candidates on the dev split"}

and is added to the theory's knob bits.

Three more keys say whose an answer is:

    built_here: true                    # top level: the theory was constructed in this repository
    lineage: [earlier-theory]           # top level: the rows it descends from
    observables:
      atom.level_energy:
        status: postulated
        same_physics_as: status-quo     # the status quo's calculation at a lower order, reimplemented

A `built_here` row is held to a stricter test than a published theory: an answer identical to a
published theory's outside its lineage is drawn as that theory's and does not count as what the
row adds. An observable marked `same_physics_as` keeps its own score and does not count there either.
A textbook result adopted as a new postulate is `postulated`, with the name of whose result it is
in `from:`.

Status words, used consistently:

- **derived**: follows from the theory's stated postulates by calculation in this repository.
- **postulated**: an additional assumption made for this observable.
- **fitted**: contains numbers adjusted to data. Say which data.
- **lookup**: a table of results.

## Rules of the game

1. **No peeking.** The implementation sees requests only. Fit parameters offline
   with `./pe dev-data EVAL` (dev split), write them into `theory.yaml` with
   `status: fitted`, and read them from `ctx.parameters`.
2. **What a theory can read, it pays for.** At run time the sandbox shows a theory
   its own files except `derivations/`, `tests/`, `docs/`, Markdown notes (`*.md`,
   at any depth: free, and unreadable at run time), hidden entries and the
   manifest. Every numeric literal with two or more significant digits in those
   files costs knob bits; every declared parameter value costs its digits
   whatever its status; a file that is not readable source costs 8 bits per
   compressed byte; literals in borrowed modules are charged to the borrower. Measured constants come from `ctx.constants`; exact mathematics from
   the language (`math.pi`).
3. **Abstain rather than guess.** `raise Abstain("reason")`. Abstentions show as
   gaps in coverage; wrong confident answers show as failures.
4. **State your uncertainty** when the calculation is approximate (return `sigma`).
5. **One mechanism, many observables.** Put shared physics in one module and
   import it; the scoreboard shows how many observables each number has to serve.
6. **Composition is allowed and visible.** A theory may reuse another theory's
   module with `pe_theory.borrow`. Declare it on the observable (`borrows: other`)
   so that its cells are flagged, and in the manifest or a fragment as
   `borrows: {other: [modules/file.py]}` so that the sandbox shows you, and the
   scoreboard charges you for, only the files you name (a bare list of theory
   names borrows and pays for everything). The first table of the scoreboard
   counts how many of a theory's answers are identical to the status quo's.

## Workflow

    ./pe run -t my-theory                 # all evals, with probes
    ./pe run -t my-theory -e 'gravity/*'  # one pack
    ./pe run -t my-theory --no-probes     # fast inner loop

Commit a failing state first (`red:`), then the change that improves it
(`green:`), then the clean-up (`refactor:`). See [PROCESS.md](PROCESS.md).
