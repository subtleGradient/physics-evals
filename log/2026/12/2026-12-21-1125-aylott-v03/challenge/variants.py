"""Development probes for staged ablations. Run from disposable checkout."""
from pathlib import Path
import sys
import subprocess
sys.path.insert(0, str(Path(__file__).resolve().parent))
from challenge import compare

for variant in ("single","dephase","uniform","columns"):
    row = Path("theories", "_golf_ablate_" + variant)
    subprocess.run(["lake", "build", "Aylott.Medium"], check=True, cwd=row, stdout=sys.stderr)
    print(variant)
    fails = compare(row)
    if variant == "columns":
        assert not fails
    else:
        assert "W" in fails
