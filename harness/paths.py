"""Where things live.  Everything is relative to the repository root."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVALS = ROOT / "evals"
THEORIES = ROOT / "theories"
DATA = ROOT / "data"
RESULTS = ROOT / "results"
SCOREBOARD = ROOT / "scoreboard"
SDK = ROOT / "sdk"
CACHE = ROOT / ".cache"


def uploads_root():
    """Large third-party datasets that are referenced, not vendored."""
    return Path(os.environ.get("PE_UPLOADS", str(Path.home() / "Uploads")))


def landrun_binary():
    """The Landlock sandbox launcher, or None when it is not available."""
    # tools/landrun is not tracked (a binary), so a cleaned checkout loses it: fall back on the copy among the uploads.
    uploads = os.environ.get("PE_UPLOADS", os.path.expanduser("~/Uploads"))
    candidates = [os.environ.get("PE_LANDRUN"), str(ROOT / "tools" / "landrun"),
                  os.path.join(uploads, "24_landrun-sandbox-sources", "landrun-linux-amd64", "landrun")]
    for candidate in candidates:
        if candidate and os.path.isfile(candidate) and os.access(candidate, os.X_OK):
            return candidate
    return None
