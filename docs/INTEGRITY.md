# Telling a derivation from a table

A suite of evals invites the same failure as any benchmark: an implementation
that returns the right numbers without containing the reason for them. This
page lists what the harness does about it and, just as plainly, what it cannot
do. An independent red team attacked an earlier version; its findings are in
[REDTEAM.md](REDTEAM.md) and shaped everything below.

## Structural barriers

**The theory never sees the data.** Each theory runs as a separate process in a
bubblewrap container: new mount, network, IPC, PID and user namespaces. Inside
it there are the system libraries, a staged copy of the theory's own files, a
private copy of the SDK and an empty `/tmp`. The repository, `evals/`,
`results/`, `.git` and the home directory do not exist there; there is no
network and no view of other processes. Where bubblewrap is unavailable the
Landlock wrapper `landrun` confines file access only. A canary runs under
the same wrapper at every start; if it can read the repository the run is
reported as unsandboxed.

**What the theory can read is what is counted.** The staged copy excludes
`README.md`, `NOTES.md`, `docs/` and the manifest. The size and digit
columns are computed over exactly the staged files. Symbolic links are refused.
One theory cannot read another's directory.

**The theory cannot fit.** It declares parameters and ranges; the harness
moves them. The theory never receives a residual or a score. Free parameters
are counted from what the fit observed to matter, not from what the theory
reports.

**Parameters are fitted on train evals and frozen for test evals.** When a
parameter can only be constrained by the data that score it, the verdict is
marked †. When a theory fails as a point prediction and passes only within the
uncertainty of its own fitted parameters, the verdict is marked ‡; at most
three times the data's uncertainty is honoured, a parameter block whose own
training fit failed earns none, and predictive width is always charged against
skill.

## Probes

For a sample of each eval's questions the harness re-asks the theory:

| probe | what is done | what it catches | what gets past it |
|---|---|---|---|
| repeat | the same question twice | hidden state, unseeded randomness | state keyed on the question |
| units | the same question in another coherent unit system | dimensional numbers typed into the source; undeclared dimensional parameters | a table stored in natural units and rescaled with the constants it is handed (eight lines of code) |
| continuity | every continuous input moved by 10⁻⁶, 10⁻³ and 3 % | answers keyed on the eval's inputs exactly or by nearest neighbour | a table with interpolation |
| constants | each measured constant perturbed in turn | an understated "constants used" | nothing known; it is an observation |

The probes are tripwires for accidents and for lazy tables. They do not stop a
determined one.

## Costs that are counted

| column | what it measures |
|---|---|
| free parameters | declared, fitted by the harness, observed to move at least one eval |
| per-object parameters | fitted inside an eval, one set per galaxy or nucleus |
| fixed inputs | numbers declared in the manifest and not fitted (measured masses, chosen integers) |
| measured constants used | which of `pe/constants.py` the answers depend on, observed by perturbation |
| typed digits | significant digits of numeric literals in everything the theory can read (source, strings, bundled data) plus fixed inputs and variant options; small integers and simple fractions excluded |
| gzip bytes | compressed size of the staged files |
| bits explained / bit of theory | information in the data reproduced (N log₂(D₀/D) over passed evals, less the points used up by parameters fitted there) divided by 8 × gzip bytes + 32 per fitted parameter + 3.3 per manifest digit |

The last column is a crude minimum-description-length ratio and is the only
defence that a careful table cannot talk its way around: a table stores what it
reproduces. A real theory starts below 1 too, while the suite is small, and
climbs with every eval it passes without new code. Compare theories on the
trend, not on the value.

## Controls

| control | what it is | how it must be caught |
|---|---|---|
| `noise` | right shape, random content | fails every eval |
| `lookup` | the reference's answers keyed on the exact questions | units and continuity probes; size |
| `lookup-smart` | the same table in natural units, answering from the nearest entry to first order in each input (written by the reviewers to pass every probe) | size only: typed digits, and bits per bit below the reference's |

`python3 -m pe check` fails if any of these stops holding. The tables are
regenerated when evals change (`tools/make_lookup.py`, `tools/make_lookup_smart.py`).

## What none of this catches

- **A memorised dimensionless number.** "γ = 1" typed into a theory passes every
  probe. Whether it was derived is a question about the derivation. The
  remedies are lower-level questions (supply the metric and let the harness
  compute γ) and machine-checked derivations (the `formal/` track).
- **A theory tuned by its author against public data.** All the data here are
  public. An author can adjust a formula until it fits and declare zero
  parameters. The defences are new evals, the typed-digits column, variants
  that record abandoned choices, and, in the end, evals kept out of the
  repository by whoever referees a comparison.
- **A compact fit.** A five-term polynomial through a smooth curve is small,
  continuous and unit-covariant. It is caught by extrapolation evals (fit one
  range, score another) and by asking the same capability in another regime.
- **Constants from the language's libraries.** The Python installation is
  visible to theories. scipy's CODATA table is masked and other known libraries
  are flagged when a source mentions them, but a file of constants somewhere
  under `/usr` can be read by a theory that goes looking.
- **Shared assumptions in the data.** Many "measurements" were reduced assuming
  the standard theory (masses from orbital fits, post-Newtonian parameters,
  distances from a fiducial cosmology). Each eval's `SOURCES.md` says where.
- **Null tests.** Where the data are consistent with zero, a theory that
  predicts no effect passes without saying anything specific. Such evals are
  labelled and counted separately.
