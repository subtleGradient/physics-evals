# The process: invalidation-driven development for physics theories

The suite exists so that work on a theory can proceed like work on software
under test: small steps, each one checked, none of them "are we there yet".
This page is the working method. It is written for people and for AI
assistants alike.

## The three roles

| role | may change | may not change |
|---|---|---|
| **eval author** | `evals/`, `spec/capabilities.d/`, `pe/adapters/` | any theory, to make it pass |
| **theory author** | one directory under `theories/` | any eval, any data, the harness |
| **harness maintainer** | `pe/`, `tests/`, docs | scores, by special-casing a theory |

One commit, one role. A commit that edits an eval and a theory together cannot
be reviewed: nobody can tell whether the theory improved or the test moved.
When an AI assistant works on this repository, give the roles to different
contexts, as was done to build it.

## The loop

```
RED       python3 -m pe run                     # where does the theory stand?
          python3 -m pe explain <theory> <eval> # which numbers pull hardest, by what route?
CHANGE    edit theories/<id>/...                # the smallest change that should help
GREEN     python3 -m pe run -t <id>
          python3 -m pe diff                    # what moved, against the last commit: verdicts, skill and costs
          python3 -m pe check                   # the controls still hold
COMMIT    theory change + regenerated results/ and LEADERBOARD.md
REFACTOR  same verdicts with fewer parameters, fewer typed digits, less code
```

A step is **progress** when `pe diff` shows skill going up somewhere and no
regression elsewhere. It does not have to turn anything green. Skill is
continuous on purpose: a theory that moves Mercury's perihelion from 57 to 44
arcseconds has done something, and the number says how much.

A step is **refactoring** when verdicts are unchanged and a cost column
(parameters, typed digits, compressed size) goes down, or bits explained per
bit of theory goes up. Deleting a parameter that no eval misses is the best
kind of commit there is.

A step is **not** progress when skill goes up because a parameter or a typed
number was added for that eval alone. The leaderboard shows this: free
parameters, per-object parameters and typed digits are columns, and parameters
fitted on the data that score them are flagged.

## Growing the suite: how to add a red test

1. Find a measurement with a published uncertainty. Put the numbers in
   `data/` with provenance.
2. Phrase the question without any theory's vocabulary: what is set up, what is
   read off. If no existing capability asks it, add one.
3. Prove the eval is a test. `pe check` requires that **noise fails it** (random
   numbers of the right shape and a generous range do not pass) and that **the
   reference theory passes it** (so passing is possible). An eval that even the
   standard theory fails is allowed when that is the truth; it is marked
   `reference: null` and is an open problem for everyone.
4. Only then look at what the candidate theories do with it.

The order matters. An eval written to catch one theory, or to flatter one, is
a unit test of that theory and tells nothing about nature.

## Refinement, from noise

The first version of any theory here is the noise theory: the right shape, no
content. Every later version is the previous one with one thing replaced by
something that scores better. `theories/claude-medium` was built this way and
its variants are the record:

| version | what was added | the red eval that forced it |
|---|---|---|
| noise | shape only | everything |
| river | a flow that falls in its own Newtonian field | (starting point: passes the classical solar-system tests) |
| elastic | a dynamical strain | no gravitational waves; no frame dragging; no orbital decay |
| capillary-simple | a gradient energy with a low-acceleration regime | galaxy rotation without per-galaxy halos |
| capillary | a screened crossover | capillary-simple breaks Mercury's perihelion |

The last row is not the end: the capillary variant fails every supernova and
BAO eval (it has no cold component), and the solar-system test that this class
of law is known for is not in the suite yet. Those red cells are where the next
version starts.

Keeping superseded versions as variants costs nothing and documents why each
decision was made. It also keeps the decisions honest: if a later eval turns
out to favour an abandoned branch, the leaderboard will show it.

## What "surviving invalidation" can and cannot mean

- A theory that passes every eval has not been shown true. It has been shown
  not yet distinguishable, by these tests, from the others that pass them. The
  elastic variant passes every gravity eval because there it *is* general
  relativity in other variables. That is worth knowing, and it is not a
  discovery.
- So the interesting quantity is never "passes". It is **passes with less**:
  fewer parameters, fewer measured constants consumed, fewer per-object fits,
  or a prediction for an eval on which the reference makes none. The
  leaderboard columns exist to make "less" visible.
- A theory that makes no prediction cannot be invalidated and earns skill 0
  for that eval. "No prediction" is shown separately from "fail" because they
  call for different work: one needs a derivation, the other needs a repair.
- When two theories pass the same evals with comparable cost, the next step is
  to write the eval that separates them, not to argue.

## Review is part of the loop

Everything in this repository was reviewed by contexts that did not write it,
and the reviews changed results: a tolerance that had been chosen so that the
reference passed, an extraction that held Binyamin to a statement he did not
make, a scoring rule that let a vague theory pass anything, a README that
claimed more than the code derived. See [REVIEW.md](REVIEW.md) and
[REDTEAM.md](REDTEAM.md). When an AI assistant writes an eval or a theory here,
a different context should review it before its numbers are quoted.

The same goes for derivations. The [formal track](../formal/README.md) states
what a theory's code claims as Lean theorems and checks the numbers the code
returns against them; its first run found a sign error in a docstring and a
coordinate system the reference was using without saying so.

## Rules that keep the loop honest

1. Theories never see data. Parameters are fitted by the harness on train
   evals and frozen on test evals.
2. Evals are append-mostly. Correcting data is a commit of its own with the
   source of the correction; loosening a tolerance needs a reason that does not
   mention a theory.
3. Every discrete choice a theory makes is a variant or a `fixed` parameter,
   visible in the manifest.
4. No numbers from memory, in evals or in theories. A theory may use the
   measured constants it is handed (each use is recorded) and its declared
   parameters.
5. The controls run on every change: `python3 -m pe check`.
