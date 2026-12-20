# Turn 5: decompose everything

Tom's rule for this turn: no row on the board may be several theories used together. Every row is one real theory
(or one engineering library, or one harness fixture), and rows are organised by **tags**, not by stapling them into
combinations. The theories that today's scientific community accepts are tagged `blessed`, so the board says which
ones are the consensus whatever their scores.

## What changes

1. **`status-quo` is removed.** It was a patchwork. Its modules move into the parts that already existed as rows
   (`general-relativity`, `lambda-cdm`, `standard-model`, `maxwell-electrodynamics`, `quantum-theory`,
   `thermodynamics`, `strong-phenomenology`, `stellar-structure`, `quantum-hydrodynamics`, ...). Each part owns
   its code (copied in, not borrowed from a status-quo directory) and is charged for it. The generator
   `theories/general-relativity/derivations/sync_from_status_quo.py` and the generated parts tables go.
2. **The harness reads against the `blessed` set, not against one reference row.** Where the harness said "the
   status quo" (identical answers, "the status quo also passes", the reference column on the board, "= status
   quo" counts), it now says "a blessed row": the answers of every row tagged `blessed`. No virtual combined row
   is ranked or drawn on the Pareto chart; the per-eval view of what the blessed rows answer is a reference column
   only, and each of its cells names the blessed theory that gave it.
3. **No bolt-ons.** A row may borrow code only from a row it is a version or a direct extension of, declared with
   `extends: <row>` (for example `einstein-aether-2008` extends `einstein-aether`; `sm-hvp-lattice-2025` extends
   `standard-model`). Borrowing another theory to answer questions outside the row's own idea is removed and the
   row narrows to what its core concept covers; the cells it gave up read "out of scope" with a one-line reason.
   Hybrids that exist only as combinations (`asymmetric-tensor-fork-plus-gr`, the fixture `_patchwork`) are deleted.
4. **Scope is the theory's own.** Each manifest names the packs it claims (`scope:`). A row widens its scope only
   where its core concept earns it. (Enforcing "a claimed pack cannot opt out of its hard evals; a failure may be
   marked TODO" is the next step, not this one.)

## Tags

`tags:` is a list in `theory.yaml`. The vocabulary is in [TAGS.md](TAGS.md). In short:

- standing: `blessed` (accepted consensus within its stated domain), `superseded` (was the consensus), `research`
  (an active mainstream programme, not established: strings, loop quantum gravity, supersymmetry, ...), `fringe`
  (outside the mainstream), `built-here` (written in this repository), `engineering`, `fixture`;
- `domain:<pack>` for each pack the theory claims;
- `era:<board era>` for when the theory was proposed (`era:pre-1800`, `era:1800-1899`, `era:1900-1929`,
  `era:1930-1974`, `era:1975-today`).

`kind` stays for what the harness does with a row (`engineering`, `fixture`, ...); `status-quo` and
`status-quo-part` are retired as kinds.

## Cross-sector evals

Three evals were answered only by the patchwork (`cosmology/cmb-spectrum-firas`, `cross/primordial-helium`,
`cross/big-g-matter-wave`). A blessed row answers one only where its own core concept covers it (the hot big bang
of `lambda-cdm` covers the first two). An eval no single blessed theory answers is left that way and listed: it is
exactly where a unified theory can earn a pass of its own.
