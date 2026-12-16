#!/usr/bin/env python3
"""Screenshot of scoreboard.html with headless Chrome:  python3 tools/screenshot_board.py  ->  scoreboard/board.png

Chrome is looked for under ~/.cache/puppeteer/chrome/*/chrome-linux64/chrome (any user), then on PATH as
google-chrome, chromium or chromium-browser.  The picture is 1600 px wide and tall enough for the frontier, the
matrix header and the first rows of the matrix (--height to change it).
"""
import argparse
import glob
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def find_chrome():
    for candidate in sorted(glob.glob("/home/*/.cache/puppeteer/chrome/*/chrome-linux64/chrome")):
        if Path(candidate).is_file():
            return candidate
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        found = shutil.which(name)
        if found:
            return found
    return None


def screenshot(page=ROOT / "scoreboard.html", out=ROOT / "scoreboard" / "board.png", width=1600, height=2250, chrome=None):
    chrome = chrome or find_chrome()
    if chrome is None:
        raise RuntimeError("no headless Chrome found (looked under ~/.cache/puppeteer/chrome and on PATH)")
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    command = [chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
               f"--window-size={width},{height}", f"--screenshot={out}", f"file://{Path(page).resolve()}"]
    subprocess.run(command, check=True, capture_output=True, timeout=120)
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--page", default=str(ROOT / "scoreboard.html"))
    parser.add_argument("--out", default=str(ROOT / "scoreboard" / "board.png"))
    parser.add_argument("--width", type=int, default=1600)
    parser.add_argument("--height", type=int, default=2250)
    parser.add_argument("--chrome", default=None, help="path to the Chrome binary")
    arguments = parser.parse_args(argv)
    out = screenshot(arguments.page, arguments.out, arguments.width, arguments.height, arguments.chrome)
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
