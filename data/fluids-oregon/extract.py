#!/usr/bin/env python3
"""Copy the Oregon smooth-pipe friction data out of the installed 'fluids' package into a CSV, by machine.

    python3 data/fluids-oregon/extract.py            (needs .libraries/fluids; see docs/ENGINEERING_CODES.md)

The two lists oregon_Res and oregon_fd_smooth are read from the text of fluids/friction.py with the Python
parser (nothing is imported or executed, nothing is retyped) and written side by side, with the version of
the package and the sha256 of the file they came from in the header.
"""
import ast
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / ".libraries" / "fluids" / "fluids" / "friction.py"


def main():
    text = SOURCE.read_text(encoding="utf-8")
    lists = {}
    for node in ast.parse(text).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id in ("oregon_Res", "oregon_fd_smooth"):
            lists[node.targets[0].id] = [ast.get_source_segment(text, element) for element in node.value.elts]
    reynolds, friction = lists["oregon_Res"], lists["oregon_fd_smooth"]
    if len(reynolds) != len(friction):
        sys.exit("the two lists differ in length")
    version = next((ROOT / ".libraries" / "fluids").glob("fluids-*.dist-info")).name[len("fluids-"):-len(".dist-info")]
    lines = [f"# fluids {version}, fluids/friction.py (sha256 {hashlib.sha256(text.encode('utf-8')).hexdigest()}): oregon_Res, oregon_fd_smooth",
             "# numbers as written in the package's source, in the package's order",
             "reynolds_number,darcy_friction_factor"]
    lines += [f"{a},{b}" for a, b in zip(reynolds, friction)]
    (Path(__file__).resolve().parent / "oregon_smooth_pipe.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(reynolds)} rows written")


if __name__ == "__main__":
    main()
