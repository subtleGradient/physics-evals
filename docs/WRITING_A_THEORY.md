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
kind: continuum            # status-quo | component (a part of it, e.g. general-relativity) | historical | alternative | continuum | fixture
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
scope: [gravity, dynamics, lorentz/gw-polarization, galaxy.rotation_curve]   # or: all
references:
  - https://github.com/owner/repo/blob/<commit>/path#L10-L40
```

`scope` is required (a unit test checks that every theory declares it) and says what the theory claims to cover: `all`, or a list of pack names,
eval ids (shell wildcards allowed, `lorentz/gw-*`) and observable names. An
abstention outside the scope is recorded as OUT_OF_SCOPE rather than ABSTAIN, and
the board shows a coverage (share of the counted evals claimed, share answered).
(Without a declaration, which only fixtures may omit, the scope would be the set of packs in which
the theory answers at least one eval.) State what the authors claimed, not what the implementation
answers: a claim that is not answered is a gap and reads "no answer". Declare it narrowly when the theory is narrower than the packs it
touches (a theory of gravity answering the gravitational-wave eval of the Lorentz
pack does not thereby claim the light-speed evals next to it), or broader than
what it can compute (a theory of everything that abstains on nuclei has a gap,
not a boundary). See [SCORING.md](SCORING.md).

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
