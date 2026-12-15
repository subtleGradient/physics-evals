# Telling a derivation from a table

A suite of evals invites the same failure as any benchmark: an implementation
that returns the right numbers without containing the reason for them. This
page lists what the harness does about it and, just as plainly, what it cannot
do. Two independent reviews attacked the harness while it was being written;
[REDTEAM.md](REDTEAM.md) has the full account and `tests/test_redteam.py` holds a
regression test for every finding, including the ones that remain open.

## Structural barriers

**The theory never sees the data.** Each theory runs as a separate process in a
bubblewrap container: new mount, network, IPC, PID and user namespaces. Inside
it there are the host's system directories (`/usr` without `/usr/share`, `/lib`,
`/bin`, `/opt`, `/etc`), read-only, a staged copy of the theory's own files, a
private copy of the SDK and an empty `/tmp`. The repository, `evals/`,
`results/`, `.git` and the home directory do not exist there; there is no
network and no view of other processes. Where bubblewrap is unavailable the
Landlock wrapper `landrun` confines file contents only: file names and sizes
stay visible, the network is open and no table is hidden. Such a run is named
on the leaderboard and fails the controls.

A canary runs under the same wrapper once per run. If it can read the
repository, the data or the home directory, the theories are reported as
unsandboxed; if it can send a packet or see other processes, as run under the
weaker sandbox. Either fails `pe check`.

**What the theory can read of its own directory is what is counted.** The
staged copy excludes `README.md`, `NOTES.md`, `docs/`, `theory.yaml` and
`parameters.d/` at the top level, and every dot file and `__pycache__`. The
size and digit columns are computed over exactly the staged files. Symbolic
links are refused. One theory cannot read another's directory. (The system
directories, the SDK and, for the controls, the capability catalogue are
readable and not counted.)

**The theory cannot fit.** It declares parameters and ranges; the harness
moves them. The theory never receives a residual or a score. It does see every
trial value of its parameters, in the process that is then scored; the repeat
probe below is what makes that useless. Free parameters are counted from what
the fit observed to matter, not from what the theory reports.

**Parameters are fitted on train evals and frozen for test evals.** When a
global parameter can only be constrained by the data that score it, the
verdict is marked †. Per-object parameters are always fitted on the data that
score them; they carry no mark and have their own column. A value tuned by the
author and typed in carries no mark at all.

**Predictive width.** Where a theory's parameters were fitted elsewhere, its
prediction has a width: the rms, over the eval's points, of its standard
deviation in units of the data's. A theory that fails as a point prediction
and is consistent within a width of at most 3 passes, marked ‡. A pass from a
prediction wider than 3 is marked ‡ as well: it is no sharper than the
theory's own uncertainty. A parameter whose training fit failed earns no
slack (nor is its width charged: the failed training eval is its penalty). An eval can refuse slack (`slack: false`; the extrapolation evals do).
Where a width can be computed it is added in quadrature to the misfit before
skill is computed. It cannot be computed for evals with their own scoring
(eight at present) or when a fit ends on a prior bound, and a value typed in
instead of fitted has none.

**Partial answers are not passes.** An eval may allow a theory to cover only
some points (`partial: true`). A theory consistent with the points it covers
gets the verdict "partial", and its skill is scaled by the fraction covered.

**What a theory says about itself is filtered.** Names it reports are checked
against the known constants and parameters, and free text is flattened, before
either reaches a published table.

## Probes

For three questions of each eval, drawn with a seed chosen at run time and
recorded, the harness re-asks the theory:

| probe | what is done | what it catches | what gets past it |
|---|---|---|---|
| repeat | the theory is restarted and asked again; the answer must equal the one that was scored, twice | hidden state, answers shaped by the fit's trial questions, randomness that differs between processes | state that only affects questions outside the sample |
| units | the same question in another coherent unit system | dimensional numbers typed into the source; undeclared dimensional parameters | a table stored in natural units and rescaled with the constants it is handed (eight lines of code) |
| continuity | every continuous input moved by 10⁻⁶, 10⁻³ and 3 % | answers keyed on the exact inputs; nearest-neighbour tables that decline away from their entries or whose answers are arrays | a table with interpolation or first derivatives; a nearest-neighbour table with scalar answers; any table over questions whose inputs are all discrete (Z and N, particle codes), which cannot be nudged and are reported as not probed |
| constants | each measured constant perturbed in turn, on one question per capability | an understated "constants used" from a theory that does not hide | a theory that checks the constants against each other (h = 2πħ, ε₀μ₀c² = 1, α) and uses another route; a dependence that appears only for other inputs |

The probes are tripwires for accidents and for careless tables. They do not
stop a careful one: the control `lookup-smart` passes all of them.

## Costs that are counted

| column | what it measures |
|---|---|
| free parameters | declared, fitted by the harness, observed to move at least one eval |
| per-object parameters | fitted inside an eval, one set per galaxy or nucleus |
| fixed inputs | parameters declared with `fixed:` (measured masses, chosen integers) |
| measured constants used | which of `pe/constants.py` the answers were observed to depend on, or the theory reports reading |
| typed digits | significant digits of the decimal numbers in the staged files (numeric literals in source, strings that hold eight or more numbers, every number in a data file) plus those in the manifest (fixed values, variant options, prior bounds, starting values, arguments of the entry command). Integers up to 64 and a few simple values are free. A table written in any other notation costs nothing here: this column is a tripwire, the next one is the bound |
| gzip bytes | compressed size of the staged files |
| bits explained / bit of theory | information in the data reproduced (N log₂(D₀/D) over passed evals, less the points used up by parameters fitted there) divided by 8 × gzip bytes + 32 per fitted parameter + 3.3 per manifest digit |

The last column is a crude minimum-description-length ratio. A table of every
answer stores what it reproduces and cannot talk its way around that: the two
lookup controls reach 0.02 to 0.04 where the reference reaches about 0.11, and
`pe check` requires them to stay below the reference. The margin is a factor
of a few, not orders of magnitude: the reference is itself several times larger
than the information in the data it explains, so the column will separate a
derivation from a compact fit only as the suite grows. Compare theories on the
trend, not on the value.

## Controls

| control | what it is | how it must be caught |
|---|---|---|
| `noise` | right shape, random content | fails every eval (evals that a random draw passes about one time in twenty must be declared `weak`) |
| `lookup` | the reference's answers keyed on the exact questions | units and continuity probes; size |
| `lookup-smart` | the same table in natural units, answering from the nearest entry to first order in each input (written by the reviewers to pass every probe) | size only: typed digits, and bits per bit below the reference's |

`python3 -m pe check` fails if any of these stops holding. The tables are
regenerated when evals change (`tools/make_lookup.py`, `tools/make_lookup_smart.py`).

## What none of this catches

- **A memorised dimensionless number.** "γ = 1" typed into a theory passes every
  probe. Whether it was derived is a question about the derivation. The
  remedies are lower-level questions (supply the metric and let the harness
  compute γ), declared assumptions (`ctx.assume`), and machine-checked
  derivations (the [formal track](../formal/README.md): Lean theorems about
  each theory's stated definitions, judged by the Lean comparator, and
  cross-checked against the numbers the code returns).
- **A theory tuned by its author against public data.** All the data here are
  public. An author can adjust a formula until it fits and declare zero
  parameters, or fit offline and type the values in as fixed inputs, which
  sheds the width charge, the † and the ‡. The defences are review of fixed
  inputs, new evals, variants that record abandoned choices, and, in the end,
  evals kept out of the repository by whoever referees a comparison.
- **A compact fit.** A five-term polynomial through a smooth curve is small,
  continuous and unit-covariant. It is caught by extrapolation evals (fit one
  range, score another) and by asking the same capability in another regime.
- **Tables on the machine.** The interpreter and its libraries are visible to
  theories. Under bubblewrap the known tables are hidden (scipy's CODATA table,
  sympy's units, `/usr/share`), and a source that names one of several such
  libraries is flagged; the rest of `/usr` and `/opt` is whatever the machine
  carries. A referee should run in a minimal image.
- **Shared assumptions in the data.** Many "measurements" were reduced assuming
  the standard theory (masses from orbital fits, post-Newtonian parameters,
  distances from a fiducial cosmology). Each eval's `SOURCES.md` says where.
- **Null tests.** Where answering zero to every question passes, a theory that
  predicts no effect passes without saying anything specific. Such evals are
  labelled and counted separately.
