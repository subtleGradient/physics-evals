# asymmetric-tensor

A minimal extraction of the Asymmetric Metric-Tensor model by its author, pinned to
commit [`1e07bee`](https://github.com/lilalittle/asymmetric-tensor/tree/1e07bee2e765b237301ef8e69491dc4f3957f010).

Rules for this theory:

- One module per domain under `modules/`. Every function cites the manuscript lines
  it implements with a permalink of the form
  `https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/<path>#L<first>-L<last>`
  (spaces in paths as `%20`).
- Implement what is written, with its stated inputs. Do not repair, extend or
  reinterpret. Where the manuscripts give no statement, abstain with the reason.
- Where the manuscripts give two inequivalent statements of one thing, this theory
  implements the one in the main Preprint and the Lean library; a variant theory
  (its own directory, `borrows: [asymmetric-tensor]`) implements the other.
- Numbers that the manuscripts adjust to data are declared `fitted`, with the data
  named. Numbers the manuscripts assert are `postulated`.
- A constant that a manuscript claims to derive must not be requested from the
  harness by the module that derives it.
