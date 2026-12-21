# Vendored Bend libraries

Bend rows import these without paying for them, the way a Python row imports numpy
(harness/vendored.py). They are general mathematics or infrastructure only. A measured
constant or a table of physical results is never allowed here. `tools/vendor_bend.py add`
copies a package in and writes its line below and its `PROVENANCE` file (upstream,
commit, files and their sha256, the BendHub packages it pulls into `hub/`).
`tools/vendor_bend.py check` and `tests/test_bend.py` scan the whole tree.

`hub/` holds the BendHub packages the vendored code imports, in Bend's own cache
layout (`0x<hash>/` is a package addressed by content hash; `names/<pkg>@<ver>`
maps a name to a hash). The harness gives this directory to every build as
`$HOME/.bend/lib`. A hub package published without a `LICENSE` file is MIT-0 under
BendHub's terms. Today `hub/` holds bend-kit-f32array 0.2.1.0 (MIT, its LICENSE is
kept), bend-kit-bytes 0.3.3.0 and bend-kit-int (paymog/bend-kit; published without a
LICENSE), all pulled in by `linalg`.

| package | source | licence | provides | import |
|---|---|---|---|---|
| `linalg` | https://github.com/robinmarin/bend-quant.git @ `017091286290`, `linalg` | MIT | dense F32 linear algebra on row lists: matmul, Cholesky, triangular solves, Householder QR, least squares (OLS/WLS/constrained), Jacobi eigen, SVD, pseudoinverse | `import ./pe_sdk/lib/linalg/linalg.bend as X` |
