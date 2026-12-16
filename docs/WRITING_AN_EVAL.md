# Writing an eval

An eval asks nature's question of any theory: *given these inputs, what is
measured?* It must not care how the answer is produced.

## Checklist

1. **One observable, plainly named.** `domain.quantity`, e.g. `orbit.perihelion_advance`.
   Reuse an existing observable when the question is the same with new data; then
   every theory that implements it is tested for free. The registry is
   [evals/OBSERVABLES.md](../evals/OBSERVABLES.md): add a row when you create one.
2. **Inputs a theory-neutral observer could state.** Masses, distances, redshifts,
   charge and mass numbers. Units in the field names (`_kg`, `_m`, `_kms`). No
   redundant inputs: the jitter probe changes one input at a time.
3. **Targets with honest errors.** Published uncertainties; full covariance when
   published (`cov`); correlated systematics as `corr_frac`; additive nuisances as
   `free_offset`. If you must invent an error model, say so under `theory_laden`
   and use a `chi2_per_dof_max` verdict.
4. **An ignorance prior per output** (`uniform` or `loguniform`, generous). It sets
   the zero of the closeness scale and is what the noise fixture samples.
5. **`theory_laden`: every assumption baked into the data reduction.** Most
   "observations" were reduced with the standard theory. List what a rival would
   contest. An eval with an empty list is suspect.
6. **Provenance.** Each file with sha256, source and citation. Small files are
   vendored under `data/`; large ones are referenced under the uploads root
   (`root: uploads`) and the eval is skipped where they are absent. Numbers typed
   from a paper go in a YAML or CSV under `data/` with page or table references,
   never inline in `build.py`.
   Say there who is favoured by the eval existing. If you knew a theory's answer when you
   added the eval, name the theory under `selected_for: [...]`: its cell is then flagged
   `selected` and is not counted among passes that could have failed. If the data are
   already counted by another eval (the same survey in another reduction, a subset, a
   rebinning), set `counts: false` with a `counts_note`: one survey is counted once.
7. **Probes.** List the inputs that any reasonable theory must respond to under
   `probes.jitter.inputs`.
8. **Selftest green, before any theory is tuned:**

       ./pe selftest -e pack/name

   noise must FAIL, the oracle must be perfect and caught, mutated data must be
   detected. This is the red step; commit it as `red: pack/name`.
9. **A README** next to `eval.yaml`: what is asked, why these data, what the status
   quo scores and why, known weaknesses of the eval.

## Layout

    evals/<pack>/<name>/eval.yaml     specification (see evals/galaxies/sparc-rotation-curves)
    evals/<pack>/<name>/build.py      build(ctx) -> {"cases": [...]}
    evals/<pack>/<name>/README.md
    evals/<pack>/_shared.py           optional code shared within the pack (ctx.pack_module())

`build(ctx)` returns cases; see the docstring of
[harness/evalspec.py](../harness/evalspec.py) for every field. A case is one
statistically independent block: a galaxy, a planet, or a whole supernova
compilation with its covariance matrix.

## Null tests

For a measurement of "no effect" (an anisotropy, a violation parameter), the
target is the measured value (usually consistent with zero), the error its
uncertainty, and the prior a `uniform` range as wide as a naive theory might
predict. The theory outputs the size of the effect it predicts.

Zero is a legitimate answer only if it follows from the theory, and a constant
zero looks exactly like a lookup table to the jitter probe. So a null eval carries
a **symmetry-breaking handle**: one input whose real-world value is the symmetric
one (for light-speed isotropy, the ratio of the limiting speed of matter to the
speed of light, measured to be 1) and to which any theory that *derives* the null
must respond. Declare it as `probes: {null_handle: <input>}`, list it under
`probes.jitter.inputs`, and give each case `meta.null_response`: the size of
d(output)/d ln(handle) at the symmetric value that kinematics dictates. A theory
whose response to the handle is absent, or is not within a factor of two of that
size, is flagged `asserted-null`. (A theory that answers every null with zero and
a token response was the first thing the red team built.)

The ignorance prior is not sent to theories, because zero sits at its centre.
A passed null test is weak evidence on its own in any case: it is the cheapest
guess. What it does well is kill the theories that predict an effect.

## What makes an eval good

- A famous wrong theory fails it, and the right one passes. Put both in
  `theories/` if they are missing; an eval that cannot rank Newton below Einstein
  is not measuring much.
- It discriminates between live rivals, or it is cheap.
- Its data were not used to build the theories it tests; or it has a holdout.

## Keys and rules added in the third session

- `era: newton | electric | einstein | nuclear | modern` with a one-line `era_note`: the age of the physics the
  measurement first decided, not the year of the best data.
- `selected_for: [rows]`: every row whose answer you knew when you added the eval. On the page such a pass is "known
  beforehand": shown, not counted in a row's number.
- `counts: false` with `counts_note`: shown, not counted. Use it when every target is a limit that you centred on a
  value of your choosing, when published measurements disagree among themselves, when the verdict of the status quo
  turns on a choice your error model does not contain, or when a trivial answer does as well as the intended one.
- `scores_constant: [names]`: the scored quantity is this constant in other units (the muon lifetime is the Fermi
  constant); `forbidden_constants` as before.
- **Red first**: commit the eval and its data, with the error model in the README, before any theory answers
  (`red:` in the commit subject; `evals/` and `data/` only).
- **Score the trivial answers first**: zero, the centre of the prior, the input handed back, the oldest recipe that
  extrapolates from the inputs. Put their closeness in the README beside the intended answer's. If one of them comes
  near it, the eval does not separate what it says it separates.
- **One case per distinct question**; a label is not an input.
- Numbers typed from a paper go in `data/<source>/` with the string as printed and the page, and a
  `check_typed_numbers.py` that finds each string in the source's text.

