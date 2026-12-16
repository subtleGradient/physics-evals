#!/usr/bin/env bash
# The final-run procedure: every theory on every eval with probes, the red-team fixtures, the
# pictures and the HTML board with its screenshot, the prose check, and the commit.  Run from the
# repository root.  Takes about half an hour on four cores.
#
#     tools/final_run.sh [JOBS]      (default 4)
set -euo pipefail
cd "$(dirname "$0")/.."
jobs=${1:-4}
./pe run -j "$jobs" -q --record
./pe run -t '_cheat_*' -j "$jobs" -q
./pe report --screenshot
python3 review/readme_vs_board.py
python3 -m unittest discover -s tests
git add scoreboard scoreboard.html
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "Full run: scoreboard, pictures and HTML board regenerated" -- scoreboard scoreboard.html
git log --oneline | head -1
