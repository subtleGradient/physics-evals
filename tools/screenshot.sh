#!/bin/sh
# Redraw the README picture from the current scoreboard:
#   index.html                   the page itself (from scoreboard/scoreboard.json)
#   scoreboard/index.png         the top of the page: the Pareto frontier, the table of theories, the start of the board
#   scoreboard/index_full.png    the whole page
# Needs headless Chrome (found under ~/.cache/puppeteer/chrome, or set PE_CHROME) and Pillow.
# './pe report --screenshot' does the same after rebuilding the scoreboard from results/.
set -e
cd "$(dirname "$0")/.."
exec python3 -m harness.html --screenshot "$@"
