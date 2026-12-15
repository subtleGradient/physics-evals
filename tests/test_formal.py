"""The implementations agree with what is proved about them in Lean.

formal/crosscheck.py compares the numbers each theory's code returns through the harness
with the claims file that Lean prints from proved theorems (formal/claims.json).  It needs no
Lean toolchain.  Rebuilding and re-judging the proofs is formal/run.sh (minutes, and Lean).
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_implementations_agree_with_the_proved_claims():
    done = subprocess.run([sys.executable, str(ROOT / "formal" / "crosscheck.py")], capture_output=True, text=True,
                          cwd=str(ROOT), timeout=600)
    assert done.returncode == 0, done.stdout[-3000:] + done.stderr[-2000:]


def test_a_tampered_claim_is_caught():
    done = subprocess.run([sys.executable, str(ROOT / "formal" / "crosscheck.py"), "--selftest"],
                          capture_output=True, text=True, cwd=str(ROOT), timeout=600)
    assert done.returncode == 0, done.stdout[-3000:] + done.stderr[-2000:]
