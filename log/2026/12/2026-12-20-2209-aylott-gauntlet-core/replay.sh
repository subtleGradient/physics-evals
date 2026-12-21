#!/usr/bin/env bash
# Replay the pilots without invoking the harness or accessing the protected scan.
# Run from any directory. Builds the row's normal local .lake/ cache.
set -euo pipefail
cd "$(dirname "$0")"/../../../..
core=log/2026/12/2026-12-20-2209-aylott-gauntlet-core
pilot=log/2026/12/2026-12-20-2207-aylott-r01
python=.venv/bin/python
case "${1:-}" in
  "") draws=0 ;;
  --bootstrap) draws=9999 ;;
  *) echo "usage: bash $0 [--bootstrap]" >&2; exit 2 ;;
esac

(
  cd theories/aylott
  lake build
  lake build check
  .lake/build/bin/check
  lake env lean "../../$pilot/raw/Stretch.lean"
  lake env lean "../../$core/consistency/Consistency.lean"
  lake env lean --run "../../$core/timelike/Timelike.lean"
  lake env lean --run "../../$core/wstate/WState.lean"
)
"$python" -IB "$core/challenge/check.py"
"$python" -IB "$core/reaxis/principal.py"
"$python" -IB "$core/spin2/check.py"
"$python" -IB "$pilot/attack/force.py"
"$python" -IB "$pilot/readout/readout.py"
"$python" -IB log/2026/12/2026-12-20-2206-aylott-one-stretch/raw/aylott-checks.py --repo .
"$python" -B "$pilot/apparatus/pilot.py" --draws "$draws"
echo "Reproduced the numerical controls and the expected counterexamples."
