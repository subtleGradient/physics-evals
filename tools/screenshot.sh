#!/bin/sh
# Redraw the README pictures from the current scoreboard:
#   index.html                   the page itself (from scoreboard/scoreboard.json)
#   scoreboard/index.png         the top of the page: what the run shows, the rows this repository was built around, one
#                                question worked, the chart (elegance), the badges and the ages of discovery
#   scoreboard/index_packs.png   three cuts, one under the other: the top of the first table (one row per theory: its pass
#                                number, description length, imported share, ages), the top of the table by sector and
#                                pack, and the top of the stances
#   scoreboard/index_board.png   the full board: every eval against every theory
#   scoreboard/index_full.png    the whole page in one picture
# Needs headless Chrome (found under ~/.cache/puppeteer/chrome, or set PE_CHROME) and Pillow.
# './pe report --screenshot' does the same after rebuilding the scoreboard from results/.
set -e
cd "$(dirname "$0")/.."
exec python3 -m harness.html --screenshot "$@"
