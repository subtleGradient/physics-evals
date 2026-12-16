#!/bin/sh
# Redraw the README pictures from the current scoreboard:
#   index.html                   the page itself (from scoreboard/scoreboard.json)
#   scoreboard/index.png         the top of the page: what the run shows, one question worked, the two charts (elegance;
#                                beyond the status quo), the badges, the ages of discovery, and one row per theory (own
#                                passes, description length, eras; the rows with no pass of their own folded)
#   scoreboard/index_packs.png   one row per theory by sector and pack, and the stances
#   scoreboard/index_board.png   the full board: every eval against every theory
#   scoreboard/index_full.png    the whole page in one picture
# Needs headless Chrome (found under ~/.cache/puppeteer/chrome, or set PE_CHROME) and Pillow.
# './pe report --screenshot' does the same after rebuilding the scoreboard from results/.
set -e
cd "$(dirname "$0")/.."
exec python3 -m harness.html --screenshot "$@"
