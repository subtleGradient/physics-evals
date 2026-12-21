"""B4 paper check. Use the repository venv from the repository root with -IB."""
import hashlib
import math
from pathlib import Path
import runpy
from types import SimpleNamespace

import numpy as np
import yaml


def transverse_traceless(h, k):
    axis = k / np.linalg.norm(k)
    plane = np.eye(3) - np.outer(axis, axis)
    transverse = plane @ h @ plane
    return transverse - plane * np.trace(transverse) / 2


def check_geometry():
    coords = np.eye(3)
    largest = 0.
    for k in [*coords, np.array([2., -3., 7.])]:
        for u in coords:
            strain = (np.outer(k, u) + np.outer(u, k)) / 2
            largest = max(largest, np.abs(transverse_traceless(strain, k)).max())
    assert largest < 1e-13
    print(f"Linear displacement, 12 basis checks: max absolute TT entry {largest:.2e}")

    # Nonzero controls. Test the separate, quadratic director map at k along z.
    z = coords[2]
    plus = np.diag([1., -1., 0.])
    cross = np.outer(coords[0], coords[1]) + np.outer(coords[1], coords[0])
    for angle in (0., math.pi / 4, .71, .71 + math.pi):
        n = np.array([math.cos(angle), math.sin(angle), 0.])
        q = 2 * np.outer(n, n) - (np.eye(3) - np.outer(z, z))
        ref = plus * math.cos(2 * angle) + cross * math.sin(2 * angle)
        assert np.max(np.abs(q - ref)) < 1e-13
        assert np.max(np.abs(transverse_traceless(q, z) - ref)) < 1e-13
    print("Director dyad: plus and cross recovered, including director reversal")


def check_encoding():
    pack = Path("evals/lorentz")
    folder = pack / "gw-polarization"
    manifest = yaml.safe_load((folder / "eval.yaml").read_text())
    for item in manifest["data"]:
        assert hashlib.sha256(Path(item["path"]).read_bytes()).hexdigest() == item["sha256"]
    shared = SimpleNamespace(**runpy.run_path(str(pack / "_shared.py")))
    ctx = SimpleNamespace(pack_module=lambda: shared, data=lambda path: Path("data") / path)
    builder = runpy.run_path(str(folder / "build.py"))
    case, = builder["build"](ctx)["cases"]
    keys = builder["OUTPUTS"]
    assert list(keys) == ["S", "V", "VS"]
    print("Class   S V VS   encoded chi-square")
    for modes in ("S", "V", "VS", "T", "TS", "TV", "TVS"):
        bits = [int(label == modes) for label in keys]
        value = sum(((bit - case["targets"][key]) / case["sigma"][key])**2
                    for bit, key in zip(bits, keys.values()))
        if "T" in modes:
            assert value == 0
        else:
            log10_b = case["meta"]["log10_bayes_factor_vs_tensor"][modes]
            assert math.isclose(value, -2 * math.log(10) * log10_b) and value > 27
        print(f"{modes:5}   {' '.join(map(str, bits))}    {value:.3f}")


if __name__ == "__main__":
    check_geometry()
    check_encoding()
