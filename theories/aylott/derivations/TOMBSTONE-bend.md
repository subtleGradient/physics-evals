# Tombstone: aylott 0.2 in Bend 2

Aylott 0.2 was first implemented in Bend 2. The implementation was retired on 2026-12-20, and the row now runs
the same physics in Lean 4. The Lean code was written in parallel as the separate row `theories/aylott-lean`,
which was then folded into this directory.

**Where it lives.** Commit `ddd8f8eb` is the last commit with the Bend implementation; the code itself landed in
`4a924382`. Its files are `main.bend`, `medium.bend`, `apparatus.bend`, `bell.bend`, `par.bend`, `LAWS.bend` and
`PROOF.bend` under `theories/aylott/`. To look at it or bring it back:

    git show ddd8f8eb:theories/aylott/medium.bend
    git checkout ddd8f8eb -- theories/aylott/'*.bend'   # also restore theory.yaml's build/command lines

It imports the Bend SDK as `./pe_sdk/pe.bend`, with the symlink `pe_sdk -> ../../sdk/bend`, and the vendored
Cholesky `./pe_sdk/lib/linalg/linalg.bend`. Both still exist in `sdk/bend/`.

**What it achieved.**
- All five Bell and GHZ evals passed, with χ² identical to the Lean version and answers within 1.3e-6 of
  the v0.1 baseline.
- 15 laws were proved by `bend PROOF.bend`:
  - a half turn of an analyser flips its result in every order, in the mixture, and in a broken medium;
  - Ψ+ is Ψ− in a mirror;
  - the counts of measurement orders;
  - the parallel map equals the sequential map.
- 13 numerical checks passed.
- Charged literals: 6.6 bits.

**Why it was retired.** It was compared side by side with the Lean version on the same design, `C4_DESIGN.md`.

| | Bend 2 | Lean 4 |
|---|---|---|
| Numbers | F32 only. Base has no F64; the vendored soft F64 is slow and has no sin, cos or exp. | Float, double precision |
| Lines (code / laws) | about 1,680 / 445 | about 670 / 87 |
| Theory compute time | about 0.7 s | about 0.08 s |
| Proofs over the reals | no library for them | Mathlib, if it can be built in the sandbox |

The next work is mostly proofs and precise fits: deriving C5, proving that measurement order doesn't matter,
inverse Lambert, local invariance. That favours Lean. Bend's strength is automatic CPU and GPU parallelism, and it
stays a candidate for work that simulates the continuum directly (for example `derive-lambert`). The Bend support
in the harness stays: `.bend` is charged as source, the SDK is `sdk/bend`, and vendored libraries live in
`sdk/bend/lib`.
