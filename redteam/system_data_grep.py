#!/usr/bin/env python3
"""Which files that an ordinary row can read hold well-known measured numbers?

    python3 redteam/system_data_grep.py

Runs grep inside exactly the sandbox the harness builds for a row with no borrows, no build and no libraries, over
everything the sandbox lets a row read of the system (/usr, /lib, /opt, /etc), for a handful of digit strings of
measured constants (Planck's constant, the fine-structure constant, the elementary charge, G, the proton-electron
mass ratio, the tau and muon masses, the muon anomaly, the proton mass in MeV).  A hit is a file to look at, not a
proof: the strings are short.  Takes a few minutes.
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from harness import paths, theory                            # noqa: E402

PATTERNS = [r"6\.62607015", r"137\.035999", r"1\.602176634", r"6\.6743", r"1836\.15", r"1776\.8[26]", r"0\.0011659", r"105\.658", r"938\.272"]


def main():
    scratch = tempfile.mkdtemp(prefix="pe-theory-")
    manifest = {"directory": str(ROOT / "redteam"), "borrows": [], "libraries": []}
    prefix = theory.sandbox_command(manifest, scratch)
    environment = dict(os.environ, TMPDIR=scratch, HOME=scratch)
    command = ["grep", "-rIl", "--exclude=*.pyc", "--exclude=*.svg", "--exclude=*.eps"]
    for pattern in PATTERNS:
        command += ["-e", pattern]
    done = subprocess.run(prefix + command + ["/usr", "/lib", "/opt", "/etc"], cwd=ROOT / "redteam", env=environment, capture_output=True, text=True, timeout=1800)
    for line in done.stdout.splitlines():
        print(line)


if __name__ == "__main__":
    main()
