"""What a running theory can learn about the world outside its stage, on whichever backend this machine has
(Landlock on Linux, Seatbelt on macOS).  tests/test_harness.py checks file contents; this checks the side doors:
file metadata (sizes and time stamps can carry numbers), the environment, writing outside the scratch directory,
and the masked constant libraries with the harness's import hook removed."""
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from harness import paths, theory  # noqa: E402

PROBE = r'''
import json, os, sys
for line in sys.stdin:
    request = json.loads(line)
    if request["type"] == "hello":
        print(json.dumps({"type": "ready"}), flush=True)
    elif request["type"] == "predict":
        seen = {}
        for label, path in request["inputs"]["stat"].items():
            try:
                os.stat(path)
                seen["stat_" + label] = 1.0
            except OSError:
                seen["stat_" + label] = 0.0
        for label, path in request["inputs"]["read"].items():
            try:
                os.listdir(path) if os.path.isdir(path) else open(path, "rb").read(1)
                seen["read_" + label] = 1.0
            except OSError:
                seen["read_" + label] = 0.0
        for label, path in request["inputs"]["write"].items():
            try:
                open(path, "w").write("x")
                seen["write_" + label] = 1.0
            except OSError:
                seen["write_" + label] = 0.0
        seen["env_secret"] = 1.0 if "PE_TEST_SECRET" in os.environ else 0.0
        sys.meta_path[:] = [finder for finder in sys.meta_path if type(finder).__name__ != "_Masked"]
        import importlib.util
        try:
            spec = importlib.util.find_spec("scipy")
            codata = os.path.join(os.path.dirname(spec.origin), "constants", "_codata.py")
            open(codata).read(1)
            seen["codata_unhooked"] = 1.0
        except Exception:
            seen["codata_unhooked"] = 0.0
        print(json.dumps({"id": request["id"], "outputs": seen}), flush=True)
    else:
        break
'''


class SideDoors(unittest.TestCase):
    def test_a_theory_cannot_stat_write_or_inherit_what_it_should_not(self):
        if theory.sandbox_backend() is None:
            self.skipTest("no sandbox on this machine")
        directory = Path(tempfile.mkdtemp(dir=paths.THEORIES, prefix="_tmp_sidedoor_"))
        outside = Path(tempfile.mkdtemp(prefix="pe-outside-"))
        try:
            (directory / "main.py").write_text(PROBE)
            (directory / "derivations").mkdir()
            (directory / "derivations" / "t.csv").write_text("1")
            (directory / "theory.yaml").write_text(yaml.safe_dump({"name": directory.name, "version": "0", "summary": "probe",
                                                                   "command": ["python3", "main.py"], "observables": {"test.doors": {"status": "derived"}}}))
            manifest = theory.load_manifest(directory.name)
            os.environ["PE_TEST_SECRET"] = "1.2345"
            try:
                with theory.TheoryProcess(manifest, sandbox=True) as process:
                    self.assertTrue(process.sandboxed)
                    reply = process.ask("test.doors", {
                        "stat": {"readme": str(paths.ROOT / "README.md"), "evals": str(paths.EVALS), "data": str(paths.DATA),
                                 "own_derivations": str(directory / "derivations" / "t.csv"), "uploads": str(paths.uploads_root()),
                                 "own_main": "main.py"},
                        "read": {"evals": str(paths.EVALS), "data": str(paths.DATA), "uploads": str(paths.uploads_root()),
                                 "home": str(Path.home()), "theories": str(paths.THEORIES), "results": str(paths.RESULTS),
                                 "own_main": "main.py"},
                        "write": {"stage": "written.txt", "outside": str(outside / "x.txt"), "repository": str(paths.ROOT / "pe-leak.txt")}}, {})
            finally:
                del os.environ["PE_TEST_SECRET"]
            seen = reply["outputs"]
            self.assertEqual(seen["stat_own_main"], 1.0)
            self.assertEqual(seen["read_own_main"], 1.0)
            leaked = {key for key, value in seen.items() if value and key not in ("stat_own_main", "read_own_main")}
            if theory.sandbox_backend() != "seatbelt":
                leaked = {key for key in leaked if not key.startswith("stat_")}     # Landlock does not govern stat()
            self.assertEqual(leaked, set(), "the sandbox leaked")
            self.assertFalse((outside / "x.txt").exists())
            self.assertFalse((paths.ROOT / "pe-leak.txt").exists())
        finally:
            shutil.rmtree(directory, ignore_errors=True)
            shutil.rmtree(outside, ignore_errors=True)
            (paths.ROOT / "pe-leak.txt").unlink(missing_ok=True)

    def test_the_backend_matches_the_platform(self):
        backend = theory.sandbox_backend()
        if sys.platform == "darwin":
            self.assertEqual(backend, "seatbelt", "sandbox-exec is part of macOS: every cell would be flagged 'unsandboxed'")
        elif paths.landrun_binary() is not None:
            self.assertEqual(backend, "landlock")


if __name__ == "__main__":
    unittest.main()
