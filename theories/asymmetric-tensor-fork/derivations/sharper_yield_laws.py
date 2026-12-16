"""What it would take in the galaxy sector: is there a yield law sharp enough for Cassini and smooth enough for SPARC?

The fork's galaxy law F1 is nu(y) = 1/(1 - exp(-sqrt(y))), McGaugh's function.  Completed to a field equation (F7)
it fails Cassini's bound on the quadrupole that the Galaxy's field induces in the Sun's (8.4 sigma).  The author's
printed law is abrupt; it passes Cassini and fails the binned acceleration relation of SPARC (10.2 sigma).  This
script walks a one-parameter family between the two,

    nu_d(y) = [1 - exp(-y^(d/2))]^(-1/d),        d = 1: F1;   d -> infinity: nu = max(1, 1/sqrt(y)), the abrupt law,

(the exponential family of the MOND literature, from memory: Famaey & McGaugh 2012) and scores each member, in a
scratch copy of the harness, on the evals that pull in opposite directions.  Nothing is fitted and nothing in the
repository is touched; no member of the family is adopted.  The table is an exploration made on 15 December 2026
after all of these numbers for d = 1 were known; it says what a repair of F1 would have to achieve, not that one
exists in the model.

Run:  python3 theories/asymmetric-tensor-fork/derivations/sharper_yield_laws.py
"""
import json
import pathlib
import shutil
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[3]
EVALS = ["galaxies/sparc-rar-binned", "galaxies/sparc-rotation-curves", "galaxies/kids-lensing-rar",
         "dynamics/saturn-external-field-quadrupole", "galaxies/wide-binaries-banik2024", "galaxies/wide-binaries-chae2023",
         "dynamics/solar-system-extra-acceleration"]
SHARPNESS = [1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 10.0, 30.0]

FAMILY = '''SHARPNESS = %r


def nu(y):
    y = np.asarray(y, dtype=float)
    with np.errstate(over="ignore", under="ignore", divide="ignore", invalid="ignore"):
        value = (-np.expm1(-y ** (SHARPNESS / 2.0))) ** (-1.0 / SHARPNESS)
    return np.where(np.isfinite(value), value, 1.0)


def excess(g_newton, a0):
    g_newton = np.asarray(g_newton, dtype=float)
    return g_newton * (nu(g_newton / a0) - 1.0)


def apparent_mass_slope(x):
    """d/dx of nu(1/x^2), numerically (central difference in ln x)."""
    x = np.asarray(x, dtype=float)
    step = 1e-4
    return (nu(1.0 / (x * (1.0 + step)) ** 2) - nu(1.0 / (x * (1.0 - step)) ** 2)) / (2.0 * step * x)


'''


def cell(scratch, name):
    path = scratch / "results" / "asymmetric-tensor-fork" / (name.replace("/", "__") + ".json")
    if not path.exists():
        return "no result"
    s = (json.loads(path.read_text()).get("score") or {}).get("all") or {}
    text = (s.get("verdict") or "?") + (" marginal" if s.get("marginal") else "")
    if (s.get("cases") or 1) > 1 and s.get("median_case_chi2_per_n") is not None and name.endswith("rotation-curves"):
        return text + ", median chi2/n %.2f" % s["median_case_chi2_per_n"]
    if s.get("chi2") is not None and s.get("dof"):
        text += ", chi2 %.4g on %d" % (s["chi2"], s["dof"])
    if s.get("sigma") is not None and s.get("dof", 9) <= 2:
        text += " (%.1f sigma)" % s["sigma"]
    return text


def main():
    with tempfile.TemporaryDirectory(prefix="sharper-") as scratch:
        scratch = pathlib.Path(scratch)
        for name in ("harness", "sdk"):
            shutil.copytree(ROOT / name, scratch / name, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy(ROOT / "pe", scratch / "pe")
        for name in ("evals", "data", "tools"):
            (scratch / name).symlink_to(ROOT / name)
        shutil.copytree(ROOT / "theories" / "asymmetric-tensor-fork", scratch / "theories" / "asymmetric-tensor-fork",
                        ignore=shutil.ignore_patterns("__pycache__"))
        medium = scratch / "theories/asymmetric-tensor-fork/modules/medium.py"
        original = medium.read_text()
        a, b = original.index("def nu(y):"), original.index("U = np.arange")
        for sharpness in SHARPNESS:
            medium.write_text(original[:a] + FAMILY % sharpness + original[b:])
            args = ["python3", "pe", "run", "-t", "asymmetric-tensor-fork", "--no-probes", "--no-board", "-q", "-j", "1"]
            for name in EVALS:
                args += ["-e", name]
            out = subprocess.run(args, cwd=scratch, capture_output=True, text=True)
            if out.returncode:
                print(out.stderr[-600:])
            print("d = %g%s" % (sharpness, "   (F1, the scored row)" if sharpness == 1.0 else ""))
            for name in EVALS:
                print("    %-46s %s" % (name, cell(scratch, name)))
    assert "def nu(y):" in (ROOT / "theories/asymmetric-tensor-fork/modules/medium.py").read_text()


if __name__ == "__main__":
    main()
