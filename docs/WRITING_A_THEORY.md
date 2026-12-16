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

A compiled theory adds a build step, which the harness runs outside the sandbox
when the product is missing or older than the sources
(see [theories/bohr-lean](../theories/bohr-lean/), Lean 4):

    build:
      command: [lake, build]
      creates: .lake/build/bin/bohr
    command: [.lake/build/bin/bohr]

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
When one observable is computed for one eval and carried from the literature for another, say so with
`status_by_eval: {<eval id>: <status>}` inside the observable's declaration: the cell of that eval then shows
that status instead of the observable's (the status quo's `lepton.anomalous_magnetic_moment` is `derived` for
the electron and `postulated` on `particle/muon-anomaly`, where the value is typed from the white paper).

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
   its own files except `derivations/`, `tests/`, `docs/`, hidden entries and the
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

## Manifest keys added in the third session

All optional. The page prints what they say; none changes a verdict.

| key | where | what it says |
|---|---|---|
| `invokes` | theory.yaml | a list of the things the theory needs that nobody has observed directly: `{what, share_of_cosmic_energy (a number or null), note}`. An empty list is a claim too. A row that shows a lender's cosmology or galaxy cells inherits the lender's share |
| `stances` | theory.yaml | what the theory says where no eval here decides, with fixed keys (`faster_than_light_signals`, `spacetime_dimensions`, `entanglement`, `determinism`, `dark_matter`, `singularities`, `quantum_gravity`), each `{value, because}` with the source's page. Not scored ([SESSION3_CONVENTIONS.md](SESSION3_CONVENTIONS.md) has the allowed values) |
| `same_law_as: [row]` | an observable | the answer is another row's law under this theory's constants (a fork's galaxy law that is MOND's function). Like `same_physics_as`, it means the cell is not the row's own |
| `status_by_eval: {eval id: status}` | an observable | the status of the answer to one eval where it differs from the observable's (computed for the electron, carried from the literature for the muon) |
| `changed_after_data: [eval ids]` | theory.yaml | answers that were changed after their score had been seen; the cells are flagged and are never passes that could have failed |
| `libraries: [names]` | theory.yaml, `kind: engineering` only | off-the-shelf codes the row runs as they ship; installed apart, granted to this row alone, charged whole ([ENGINEERING_CODES.md](ENGINEERING_CODES.md)) |
| `lookup: true` | theory.yaml | the row is a table of measured values; every cell is flagged `lookup-like` |

Constants declared in a fragment (`observables.d/*.yaml`) belong to the observables of that fragment; those of
`theory.yaml` belong to all. An eval that forbids a constant rules a row out only if the fragment that answers it
declares the constant; a constant declared by another fragment is withheld from the process for that eval.

Before a board is built, `./pe skeleton` asks every Python theory again from its code without comments and
docstrings. Keep the calculation in code: a row whose answers change is flagged and charged for its files whole,
and until the check has passed on the files as they stand the row is charged whole anyway.

A row built in this repository (`built_here: true`) also keeps a `LEDGER.md`: what its postulates imply for each
eval, written and committed before the eval is run ([PROCESS.md](PROCESS.md), "Added in the third session").

