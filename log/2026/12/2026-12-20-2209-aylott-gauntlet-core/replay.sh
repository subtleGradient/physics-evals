#!/usr/bin/env bash
# Replay the pilots without invoking the harness or accessing the protected scan.
# The historical tests require the original order average, frozen before 0.3.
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

# Run the old Lean probes against their own row, even from a newer checkout.
root=$PWD
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
git archive a96bb25436617406227f73ea0ca88a3abad7b2c9 theories/aylott "$core/challenge" | tar -x -C "$scratch"
(
  cd "$scratch/theories/aylott"
  lake build
  lake build check
  .lake/build/bin/check
  lake env lean "$root/$pilot/raw/Stretch.lean"
  lake env lean "$root/$core/consistency/Consistency.lean"
  lake env lean --run "$root/$core/timelike/Timelike.lean"
  lake env lean --run "$root/$core/wstate/WState.lean"
)
"$python" -IB "$scratch/$core/challenge/check.py"
"$python" -IB "$core/reaxis/principal.py"
"$python" -IB "$core/spin2/check.py"
"$python" -IB "$pilot/attack/force.py"
"$python" -IB "$pilot/readout/readout.py"
"$python" -IB log/2026/12/2026-12-20-2206-aylott-one-stretch/raw/aylott-checks.py --repo .
"$python" -B "$pilot/apparatus/pilot.py" --draws "$draws"
echo "Reproduced the numerical controls and the expected counterexamples."
