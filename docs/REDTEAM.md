# Red team: attacks on the harness and what became of them

The suite is worth something only if one property holds:

> A theory implementation that merely stores answers, or that has more freedom
> than it declares, must not look as good on the leaderboard as one that
> derives its answers.

Two independent reviewers, one after the other, tried to break that property.
They wrote theories that cheat, ran them through the harness as it stood, and
reported what got through. The harness maintainer changed the harness after
each report; the reviewers did not change the harness. This page says what was
tried, what held, what was changed, and what remains open. It is written for a
reader who was not there, in particular for someone who has to referee a
comparison between theories and wants to know how far the columns can be
trusted.

Every attack is a test in [tests/test_redteam.py](../tests/test_redteam.py).
A plain test is an attack that no longer works. A test marked `accepted`
is an attack that still works and that no automatic check is expected to stop;
a test marked `still_open` is one that works and should be fixed. Both
markers are strict expected failures: the day the harness changes, the test
fails loudly and has to be re-read.

    python3 -m pytest -q tests/test_redteam.py      # about 30 s; every theory in it is a sandboxed temporary directory

At the time of writing: 114 tests, 105 pass, 9 accepted, none open.

## Summary

| | attack | when found | now |
|---|---|---|---|
| H1a | a table stored in natural units, with interpolation, passes all three probes | round 1 | **accepted**: only its size shows (the `lookup-smart` control) |
| H1b | the continuity probe accepted an answer that never moves | round 1 | fixed for tables that decline near their rows and for answers of more than three numbers; **accepted** for scalar answers; questions with only discrete inputs now show n/a instead of "ok" |
| H1c | files the theory could read but the size columns skipped | round 1 | fixed: what is staged into the sandbox is what is counted; **accepted**: typed digits can be hidden by encoding, compressed size cannot |
| H1d | "constants used" was the theory's own report | round 1 | fixed: observed by perturbation; **accepted**: the constants are redundant, so a dependence can be hidden |
| H2 | `sandbox.read` let one theory mount another's directory, `.git`, the home directory | round 1 | fixed: an allow-list of one entry (the capability catalogue), for theories of kind `control` |
| H3 | measured numbers typed as `fixed` parameters were counted nowhere | round 1 | fixed; three more manifest channels found in round 2 and fixed; **accepted**: a number tuned offline and typed in cannot be told from a measured one |
| H4 | a fitted parameter with "0 free parameters" on the leaderboard | round 1 | fixed: counted from what the fit observed |
| H5 | file isolation only: network, shared memory, other processes, library tables of constants | round 1 | fixed with a container; the first mask broke scipy and left three tables readable (round 2, fixed); **accepted**: the rest of `/usr` is visible |
| H6 | one badly constrained parameter turned wrong answers into passes with skill 1 | round 1 | fixed: capped, marked, charged; a side effect on partly covered train evals found and fixed in round 2 |
| H7 | one process served fit, scoring and probes; hidden state went unnoticed | round 1 | fixed in round 2: the probes restart the theory and compare with the scored answer; the probed sample is no longer predictable |
| H8 | one point in ten answered, verdict PASS | round 1 | fixed: `partial` is its own verdict; in round 2 the fit was found to choose the points and was stopped |
| H9 | `pe check` said CONTROLS_OK with the lookup control missing, stale or self-declared | round 1 | fixed |
| N1 | a theory could write cells of its own leaderboard row | round 2 | fixed |
| N2 | a malformed reply from one theory aborted the run of all | round 2 | fixed |
| N3 | "null test" was decided by a threshold that called a 100-point detection a null test | round 2 | fixed: decided by the eval's own verdict on the all-zero answer |

## What was tried, finding by finding

### H1. A table that looks like a derivation

The lookup control hashes the exact question and returns the stored answer. It
fails the units probe (the question arrives in other units and is not in the
table) and the continuity probe (a nudged question is not in the table). The
first reviewer's table avoided both:

- **Natural units (H1a).** Every theory is handed hbar, c, G, e and k_B. From
  these one can build a unit of mass, length, time, current and temperature.
  A table whose keys and values are stored in those units reads the same in
  any coherent unit system. This cannot be closed by a probe: a real theory
  needs those constants too. *Accepted.*
- **An answer that does not move (H1b).** The continuity probe nudged inputs by
  one part in a million and accepted an answer that did not change at all, so
  a table keyed by nearest neighbour within 1e-4 passed. The probe now nudges
  by 1e-6, 1e-3 and 3 %, and rejects an answer that responds to the large
  nudge and not to the middle one, an array answer that varies along the
  eval's inputs and never responds, and a theory that declines the nudged
  question. What remains: a table that returns the nearest row without ever
  declining passes when the answer has three numbers or fewer, because one
  number that never moves cannot be told from a quantity that does not depend
  on its inputs. Most solar-system questions have scalar answers. *Accepted.*
  Questions whose inputs are all discrete (Z and N, a particle, quantum
  numbers) cannot be nudged at all. The probe used to count them as passed,
  so a table of nuclear masses showed "continuity ok"; it now shows n/a, and
  for such questions nothing but size distinguishes a table.
- **Files nobody counted (H1c).** The table lived in `docs/table.json`;
  the size columns skipped `docs/`, `NOTES.md`, dot files,
  `__pycache__/` and `parameters.d/`, all of which the theory could
  read. Now the theory runs on a staged copy of its directory, and the size
  columns are computed over exactly the staged files; the test checks for
  eleven hiding places that a file is either counted or absent inside the
  sandbox. Numbers in long strings, in data files of any format, in variant
  options and in the rest of the manifest count as typed digits.
  What remains: "typed digits" recognises decimal numbers. The same 200
  seven-digit numbers written as short strings, as strings of seven numbers,
  as integers below 64 or as letters cost zero typed digits. The compressed
  size sees all four encodings at about their information content. Typed
  digits is a tripwire for tables that do not hide; the bound is gzip bytes.
  *Accepted.*
- **Self-reported constants (H1d).** The table read `ctx.const` around
  the SDK's recorder and showed "constants used: none". The harness now
  perturbs each constant by one part in a thousand and watches the answers.
  What remains: the constants are redundant (h = 2π hbar, ε₀ μ₀ c² = 1,
  α = e²/4πε₀ hbar c). A theory can tell which one is being perturbed and reach
  the same quantity another way; the test hides a dependence on c completely.
  The column is an estimate for theories that do not hide. *Accepted.*

### H2. Reading another theory

`sandbox.read: ["../standard"]` in a manifest made the reference theory's
code readable, and the key was checked against a deny-list of two entries. It
is now an allow-list of one entry: the capability catalogue `../../spec`,
which holds no data, and only for a theory of kind `control` (the noise
theory needs it). Eleven targets are tested, among them `spec/../evals`.

### H3. Numbers that arrive through the manifest

A measured mass declared as a `fixed` parameter with dimensions passed
every probe (the harness rescales it) and appeared in no column. Fixed
parameters are now a column ("fixed inputs"), their digits are typed digits,
and they cost 3.3 bits a digit in the description length. Round 2 found three
more channels with the same effect, each a PASS with 0 free parameters, 0
fixed inputs and 0 typed digits: a prior with lo = hi; the start value of a
parameter declared free that no eval ever moves; extra arguments in the
`entry` command. The first is refused now and the others are counted.

What cannot be fixed: a number fitted offline to the public test data and
typed in as `fixed` looks exactly like a measured mass. It is counted,
and it is cheaper than the honest declaration in every other respect: no free
parameter (32 bits), no †, no ‡, no predictive width, and the eval it was tuned
on counts as explained. The careful table shows the size of the effect: it
carries the reference's fitted values as plain numbers and scores *higher*
skill than the reference wherever the reference is charged for the
uncertainty of its parameters (cmb-acoustic-scale: reference distance 31 and
skill 0.57, table distance 0.94 and skill 1.00). *Accepted*; see the
referee's list.

### H4. A parameter the leaderboard did not count

"Free parameters" counted the names the theory process reported having read;
iterating over `ctx.params.items()` is not a read. The count now comes
from the fit: a parameter is free if changing it changed the chi-squared of
some eval. A parameter fitted on the data that score it is marked † and the
points it used explain nothing. Per-object parameters are counted by the eval
that fits them, from the manifest; they have their own column and no mark.

### H5. Isolation

Landlock confined files. A theory could still send datagrams, create System V
shared memory that outlives it, read the harness's command line from
`/proc`, and import scipy's table of CODATA constants. Theories now run
in a bubblewrap container with its own mount, network, IPC and PID
namespaces, on a staged copy of their files, and a canary checks the
confinement. Tested from the host side: a UDP listener on the host's loopback
receives nothing, a shared-memory segment created on the host does not exist
inside, and `/proc` shows only the theory's own processes.

Round 2 found that the first mask of scipy's table (a stub bound over one
file) made `scipy.integrate`, `optimize`, `interpolate` and `stats`
fail to import inside the sandbox, and that three tables of measured values
were still readable: the compiled copy of the masked file (445 constants
through `marshal`), `sympy.physics.units`, and a 1 MB table of
atomic masses in the TeX distribution, which is the data behind the nuclear
binding evals. All are hidden now and the numerical libraries import.

What remains: the container shows the host's `/usr`, `/opt` and
`/etc` except for a list of known tables. Whatever else a machine carries
can be read and costs nothing. *Accepted.* Without bubblewrap the harness
falls back to Landlock: file contents are confined, file names and sizes are
not, the network is open and no table is hidden. Such a run is now named on
the leaderboard and fails `pe check`.

### H6. Passing within one's own uncertainty

The harness propagates the uncertainty of fitted parameters into test
predictions. The first version added it to the data covariance without limit,
so a theory with one barely constrained parameter passed "the pion weighs as
much as the electron" against a 1.3 ppm measurement with skill 1. Now: the
width of a prediction (rms over the eval's points, in units of the data's
uncertainty) is honoured only if it is at most 3; a pass obtained that way, or
any pass from a prediction wider than 3, is marked ‡; a parameter whose own
training fit failed earns nothing; and distance, from which skill is
computed, is the quadrature sum of misfit and width. Each rule is tested with
a theory whose width can be set. One side effect of a later fix (a partly
covered train eval never earned slack) was found and removed.

A reader should know what ‡ allows: with a width just under 3, a single-point
prediction 10 standard deviations from the measurement passes.

### H7. One process for everything

The theory process that answered the fit's trial questions also answered the
scored ones and then the probes. Three consequences, all demonstrated: a
theory that drew a random number once per process looked deterministic; a
theory could count or remember the fit's questions; and a plain table keyed on
the exact SI question passed all three probes by answering any question it had
already seen with a smooth wrong formula, because the probes compared a
question with a re-asked copy of itself. The probes now take the answer that
was scored, restart the theory, and require the fresh process to reproduce
that answer before re-asking in other units or at nudged inputs. Scoring still
happens in the process that served the fit; what a stateful theory gains
there, it loses at the repeat probe.

The probes examine three questions per eval. With a fixed seed the three were
computable in advance from the public evals, and a table on the other
questions passed (tested with eight questions: five from a table). The seed is
now drawn at run time and recorded in the results.

### H8. Partial coverage

On evals that allow partial answers, a theory that answered one point in ten
was scored on that point and got PASS. It now gets PARTIAL, which is a
separate column, is not a pass, and explains no bits. Round 2 found that the
fit made it worse: chi-squared was summed over the covered points only, so a
parameter that moved the boundary where a theory answers NaN was driven to
minimum coverage. A formula that failed on ten points at chi-squared 385 was
reported "PASS (10% of points)". The fit now pays for every uncovered point.

### H9. The controls

`pe check` returned CONTROLS_OK when the lookup row was absent, when the
table was stale and declined everything, for an empty results file, and for a
theory that failed a probe but called itself `kind: control`. All four
are failures now. The table was in fact stale during round 2: one memorised
answer for 73 evals.

### N1 and N2. The replies of a theory are input from an untrusted program

The names a theory reported as "constants used" were printed into its
leaderboard row. A name containing " | " adds table cells, and Markdown drops
cells beyond the header, so a theory that failed the units probe displayed
"0 typed digits, 12.50 bits per bit, ok / ok / ok" (`pe check` still
failed it; the published table lied). Text passed to `ctx.assume()` could
start new lines in the detailed report. Reported names are now filtered
against the known constants and parameters and free text is flattened.
Replies of the wrong shape or type raised exceptions that ended `pe run`
for every theory; they are now that theory's error.

## The second control, in numbers

`tools/make_lookup_smart.py` builds `theories/lookup-smart`: the
reference theory's answers to the questions the evals ask, stored in natural
units, each with its first derivative in every continuous input (one extra
question to the reference per input). It answers from the nearest entry to
first order and declines far from any entry. It derives nothing. On the 75
evals present when this was written (commit 0e6954e, probe seed 101):

| | pass | fail | no prediction | free + per-object params | typed digits | gzip bytes | bits explained | bits / bit | probes passed |
|---|---|---|---|---|---|---|---|---|---|
| standard (reference) | 57 | 13 | 5 | 25 + 134 | 582 | 26 340 | 24 062 | 0.111 | 90/90, 90/90, 90/90 |
| lookup | 55 | 12 | 8 | 0 | 141 517 | 78 034 | 24 096 | 0.039 | 85/85, 15/85, 28/85 |
| lookup-smart | 55 | 12 | 8 | 0 | 263 293 | 138 670 | 24 096 | 0.022 | 85/85, 85/85, 85/85 |

It has the reference's verdict on every eval both answer (it does not
memorise evals with per-object parameters or more than 400 kB of answers). No
probe distinguishes it from the reference. Two columns do: it needs 450 times
the typed digits, and it explains a fifth as many bits per bit.
`pe check` requires both, and requires that it keeps passing every probe.

Read those two columns with their limits in mind. Typed digits can be driven
to zero by encoding (H1c). Bits per bit is below 1 for the reference as well,
so "below 1" means nothing; what separates the table from the reference today
is a factor of five, or three and a half if the table keeps seven digits
(it then loses the three hydrogen evals that need more).
The whole suite explains 24 000 bits, which is 3 kB, and the reference is
26 kB of compressed code. A table within a factor of nine of the
information-theoretic minimum would tie it. A table of every answer to every
question does not get there; one that stores each smooth curve at a few nodes
would, and that is no longer a table but a compact fit, which no column
catches. The leaderboard already shows what the column rewards: its highest
value, 2.2, belongs to a six-parameter semi-empirical mass formula of 743
bytes (`bethe-weizsacker`), twenty times the reference's. It measures
compression. It becomes a defence of derivations as the reference passes more
evals per line of code, not before.

## What cannot be closed automatically

1. **A careful table passes every probe.** Natural units and first derivatives
   are seventy lines of code. Only size shows it, and only while the table is
   larger than a derivation.
2. **A compact fit is smaller than a derivation.** For smooth data, a few
   nodes and an interpolation rule reproduce an eval with fewer bytes than the
   physics.
3. **A number typed in.** A dimensionless number from memory, a parameter
   fitted offline and declared fixed, a formula adjusted until it fits public
   data: all are counted as a few digits and none can be told from a measured
   input or a derived coefficient.
4. **Data that are not in the repository.** The machine's other files, and
   everything an author (or a language model writing the theory) remembers.
5. **Questions with discrete inputs or scalar answers** give the continuity
   probe nothing to hold on to.
6. **"Constants used"** can be understated by a theory that hides.
7. **The probes look at a sample.** Three questions per eval, chosen at run
   time. A theory that misbehaves on one question in fifty will usually pass.

## What a referee of a real comparison should do

The harness reduces how much has to be trusted; it does not reduce it to zero.
For a comparison that matters:

1. **Freeze, then test.** Record the hash of each theory directory. Then write
   new evals that were never in the repository, and run the frozen theories on
   them. This is the only defence against items 1 to 4, and it defeats all of
   them at once: a table has no entry, a compact fit has no node, a tuned
   number was tuned to something else.
2. **Ask old questions at new inputs.** For every capability a theory answers,
   ask it where no eval has asked: other masses, other redshifts, other
   nuclei. No data are needed; compare with the reference. A table declines
   or continues on a straight line. The careful table here declines beyond
   10 % from its entries.
3. **Include extrapolation evals**: parameters fitted on one range and scored
   on another, with `slack: false`.
4. **Review every fixed input.** For each `fixed:` value, each prior
   bound or starting value with more than two digits, and each literal with
   more than three: where does it come from, and was that source independent
   of the evals? Count the ones that were tuned as free parameters fitted on
   test data, and discount the passes that depend on them as you would †.
5. **Count only clean passes.** †, ‡, partial and null passes are shown
   separately for a reason.
6. **Read the size columns as a trend.** Between two versions of a theory,
   skill that rises together with typed digits or compressed size bought
   those evals with stored information. `results/history.jsonl` keeps
   skill, parameters and typed digits for every full run.
7. **Run in a minimal image** that holds the interpreter, numpy and scipy and
   nothing else, under bubblewrap. Do not accept results whose row says
   `sandbox` is anything but `bubblewrap` or lists canary leaks.
8. **Probe harder than the default.** Run the probes with several seeds
   (`PE_PROBE_SEED`), and for the finalists on every question.
9. **Read the code.** The staged files are everything a theory can use; for
   the theories in this repository that is at most a few thousand lines.

## What the reviewers did not examine

The evals and adapters are trusted code: nothing here tests whether an eval's
data or scoring favours a theory (a separate review covered the evals). The
probes were attacked with tables and hidden state, not with timing or
resource exhaustion; a theory that hangs will hang the run.
