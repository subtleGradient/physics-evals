# Telling a derivation from a table

A suite of evals invites the same failure as any benchmark: an implementation
that returns the right numbers without containing the reason for them. This
page lists what the harness does about it, and what it cannot do.

## Structural barriers

**The theory never sees the data.** Each theory runs as a separate process under
a Landlock sandbox (`tools/bin/landrun`). It can read its own directory, a
private copy of the SDK and the Python installation. It cannot read `evals/`,
`results/` or anything else, and has no network. A theory that runs unsandboxed
is flagged on the leaderboard.

**The theory cannot fit.** It declares parameters and ranges; the harness
moves them. The theory code never receives a residual or a score.

**Parameters are fitted on train evals and frozen for test evals.** When a
parameter can only be constrained by the data that score it, the result is
flagged "no holdout".

## Probes

For a sample of each eval's questions the harness re-asks the theory:

| probe | what is done | what it catches |
|---|---|---|
| repeat | the same question twice | hidden state, unseeded randomness |
| units | the same question in another coherent unit system (every base unit rescaled by a random factor) | dimensional numbers typed into the source; undeclared dimensional parameters; answers keyed on SI values |
| continuity | every continuous input moved by about one part in 10⁶ | answers keyed on the eval's exact inputs |

The units probe is the sharp one. A theory that computes Mercury's perihelion
advance from `mu`, `a`, `e` and `c` gives the same angle in any units. A
theory that has `42.98` in it does not, unless it also rebuilt the unit
conversion, at which point it is most of the way to a derivation.

## Costs that are counted

| column | what it measures |
|---|---|
| free parameters | declared, fitted by the harness, used by at least one answer |
| per-object parameters | fitted inside an eval, one set per galaxy or nucleus |
| measured constants used | which of `pe/constants.py` the theory actually read |
| typed digits | significant digits of numeric literals in the source and of numbers in bundled data files (small integers and simple fractions excluded) |
| gzip bytes | compressed size of the implementation |
| bits explained / bit of theory | information in the data reproduced (N log₂(D_noise/D) over passed evals) divided by 8 × gzip bytes + 32 per fitted parameter |

The last column is a crude minimum-description-length ratio. A table cannot
beat 1, because it stores what it reproduces. A real theory starts below 1 too,
when the suite is small, and climbs with every eval it passes without new code.
Compare theories on the trend, not on the value.

## The lookup control

`theories/lookup` is a table of the reference theory's answers to the exact
questions the evals ask. It passes on score wherever the reference does.
`python3 -m pe check` fails unless the probes and the size columns catch it.
It is regenerated with `python3 tools/make_lookup.py` whenever evals change.

## What none of this catches

- **A memorised dimensionless number.** "γ = 1" typed into a theory passes every
  probe. Whether it was derived is a question about the derivation, which code
  metrics cannot answer. The remedy is to ask lower-level questions (supply the
  metric, and let the harness compute γ from it) and, eventually, machine-checked
  derivations (see `formal/` when it exists).
- **A theory tuned by its author against public data.** All the data here are
  public. An author can adjust a formula until it fits and then declare zero
  parameters. The defences are new evals the author has not seen, the typed-digits
  column, and variants that record abandoned choices.
- **A smooth interpolant.** A spline through the data passes continuity and,
  for dimensionless inputs, units. It is caught by its size and by extrapolation
  evals (fit one range, score another).
- **Shared assumptions in the data.** Some "measurements" were reduced assuming
  the standard theory (masses from orbital fits, distances from a fiducial
  cosmology). Each eval's `SOURCES.md` says where this applies.
