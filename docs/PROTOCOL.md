# Protocol (version 1)

A theory is any executable. The harness starts it, writes one JSON object per line
to its standard input and reads one JSON object per line from its standard output.
Standard error is free for logging. Nothing else is shared: the process runs in a
sandbox (Landlock on Linux, Seatbelt on macOS) that can read the language runtime, `sdk/` and the theory's own
run-time files (its directory without `derivations/`, `tests/`, `docs/`, Markdown
notes (`*.md`), hidden entries and the manifest), and cannot read `data/`, `evals/`, other theories or
the network. Whatever it can read is charged to it as knob bits.

## Messages

**hello** (harness → theory), once:

```json
{"type": "hello", "protocol": 1,
 "constants": {"c": 299792458.0, "G": 6.6743e-11},
 "parameters": {"a0_m_s2": 1.2e-10}}
```

`constants` holds the measured constants listed in `theory.yaml` and no others.
`parameters` holds the values declared there, so that the implementation needs no
magic numbers of its own.

**ready** (theory → harness): `{"type": "ready"}`

**predict** (harness → theory), many:

```json
{"type": "predict", "id": "q7", "observable": "galaxy.rotation_curve",
 "inputs": {"radius_kpc": [0.5, 1.0], "v_gas_kms": [3.1, 5.0], "...": "..."},
 "outputs": {"v_circ_kms": {"unit": "km/s", "n": 2}},
 "calibration": {"inputs": {"...": "..."}, "targets": {"v_circ_kms": [40.1]},
                 "sigma": {"v_circ_kms": [2.0]}}}
```

- `inputs` is everything the theory is told. Units are in the field names.
- `outputs` names what to return, how many values and in which unit. The
  eval's ignorance prior is not sent: it would give away the answer to a null
  test. (Only the noise fixture, which has to sample the prior, receives it.)
- `calibration` is present only for evals that offer data to fit (same input
  names, with measured targets). Using it is allowed and measured.

**reply** (theory → harness), one per predict, same `id`:

```json
{"id": "q7", "outputs": {"v_circ_kms": [41.2, 55.0]}}
{"id": "q7", "outputs": {"v_circ_kms": [41.2, 55.0]}, "sigma": {"v_circ_kms": [2.0, 2.5]}, "fitted": 2}
{"id": "q7", "abstain": "this theory says nothing about galaxies"}
{"id": "q7", "error": "integration did not converge"}
```

- `sigma` (optional) is the theory's own 1σ uncertainty. It is added in quadrature
  to the measurement error, so honesty about approximations is rewarded and
  vagueness earns nothing (closeness ignores it).
- `fitted` (optional) is the number of parameters fitted to the calibration data.
  The harness measures this independently.
- Abstaining is legitimate and is counted as a gap in coverage, not as a failure.

**bye** (harness → theory): `{"type": "bye"}`, then standard input closes.

## Rules

1. Answers must depend only on the request. The harness asks some questions twice
   and asks perturbed versions of others (see [SCORING.md](SCORING.md), probes).
2. A reply must arrive within the eval's `timeout_s` (default 120 s).
3. Scalars may be sent as a number or a one-element list.
4. A theory must not open files outside its directory or use the network. The
   sandbox enforces this where Landlock is available; results obtained without it
   are flagged `unsandboxed`.

The smallest complete implementation is [theories/_noise/main.py](../theories/_noise/main.py)
(30 lines, standard library only). Python theories can use
[sdk/python/pe_theory.py](../sdk/python/pe_theory.py) and write one decorated
function per observable. Bend theories use [sdk/bend/pe.bend](../sdk/bend/pe.bend)
([WRITING_A_THEORY.md](WRITING_A_THEORY.md#bend-theories)), which hands them typed
requests and writes their replies.
