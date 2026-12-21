#!/usr/bin/env bash
# No harness, network or fresh data. Build the checked-out Lean row and verify the saved comparison.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cd "$here"/../../../..
(
  cd theories/aylott
  lake build
  lake build check
  .lake/build/bin/check
  lake env lean "$here"/derivation/Midpoint.lean
  lake env lean "$here"/jensen/Grid.lean
  lake env lean "$here"/../2026-12-20-2209-aylott-gauntlet-core/consistency/Consistency.lean
)
python3 -IB "$here"/challenge/challenge.py theories/aylott --strict
python3 -IB "$here"/challenge/edges.py theories/aylott
python3 -IB "$here"/audit.py
