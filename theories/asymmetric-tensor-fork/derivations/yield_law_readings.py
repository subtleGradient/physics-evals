"""What the printed plateau law gives in the fork, beside the smooth function the fork is scored with.

The scored fork uses a smooth function between the Newtonian and the deep
regime (fork change F1: McGaugh, Lelli and Schombert's function, which is an
import, charged 10 bits).  The author prints three zones and no function
between them (preprint L1679-L1717): Newtonian inside the transition radius
r_t = sqrt(G M_bar / a0), where M_bar is the whole baryonic mass; a plateau
v^4 = a0 G M_bar in the annulus from r_t to R_max = v/H0; decoupling outside.
That law is global.  The frozen original implements it so, with the author's
two indices for light.

This script swaps the fork's smooth function for nu(y) = max(1, 1/sqrt(y)),
y = g_N/a0, in a scratch copy of the harness (the tracked modules are not
touched), and prints the result beside the scored fork, the frozen original,
MOND and the status quo, on every galaxy eval and the solar-system bound.

What the swapped law is, eval by eval:
  * On galaxies/kmos3d-peak-speed (one speed at 2.2 scale lengths per galaxy)
    it is Newtonian wherever g_N > a0(z), which is what the author says of
    high-redshift discs (preprint L1702), and the plateau term elsewhere.
  * For a point-mass lens beyond r_t it IS the printed plateau,
    g = sqrt(a0 G M)/r.  All 29 KiDS points lie beyond r_t, so the KiDS line
    is "the author's printed plateau with the fork's single index (F3)".
  * On SPARC it is the two regimes applied at every radius with the enclosed
    mass.  That is not printed anywhere; it is a reading made on 15 December
    2026 after the data were seen.

A further column takes the acceleration as it is printed at step 5 of the
same section (preprint L1658-L1661): in the annulus the gradients of the
Newtonian well and of the logarithmic shear well ADD, a = G M/r^2 +
c^2 k/(2 alpha P_c r), and the matching at r_t sets the second term to
sqrt(a0 G M)/r.  Step 6 then equates the second term alone to v^2/r.  Read
as the sum, nu(y) = 1 + 1/sqrt(y) below a0 and 1 above it, with a jump from
a0 to 2 a0 at the transition.

Nothing here is scored on the board.  The reviewer ruled on 15 December (and
the lead agreed) that the scored row keeps F1: the row was defined before this
table existed, and a change of the galaxy law made now would be made knowing
its outcome on every one of these evals.

Run:  python3 theories/asymmetric-tensor-fork/derivations/yield_law_readings.py
"""
import json
import pathlib
import shutil
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[3]
EVALS = ["galaxies/sparc-rotation-curves", "galaxies/kids-lensing-rar",
         "galaxies/sparc-rar-binned", "galaxies/sparc-outer-from-inner",
         "galaxies/sparc-btfr", "galaxies/lensing-btfr",
         "galaxies/lensing-circular-velocity", "galaxies/lensing-rar-deprojected",
         "galaxies/slacs-light-vs-matter", "galaxies/kmos3d-peak-speed",
         "dynamics/solar-system-extra-acceleration"]

POINTWISE = '''def nu(y):
    return np.maximum(1.0, 1.0 / np.sqrt(np.asarray(y, dtype=float)))


def excess(g_newton, a0):
    g_newton = np.asarray(g_newton, dtype=float)
    return g_newton * (nu(g_newton / a0) - 1.0)


def apparent_mass_slope(x):
    x = np.asarray(x, dtype=float)
    return np.where(x > 1.0, 1.0, 0.0)


'''


SUM = POINTWISE.replace(
    "return np.maximum(1.0, 1.0 / np.sqrt(np.asarray(y, dtype=float)))",
    "y = np.asarray(y, dtype=float)\n    return np.where(y < 1.0, 1.0 + 1.0 / np.sqrt(y), 1.0)")
assert SUM != POINTWISE
# With the sum the apparent mass of a point mass M is M for r < r_t and M (1 + r/r_t) beyond: its slope is the
# plateau's, plus a shell of mass M at r_t.  For a line of sight outside r_t the shell is already in m(R); inside
# r_t it adds 1 - sqrt(1 - x^2) to the mass in the cylinder and x^2 / (2 sqrt(1 - x^2)) to pi R^2 Sigma.
RETURN = "    return (4.0 / math.pi) * (inside - column)"
SHELL = '''    xs = x[:, 0]
    with np.errstate(invalid="ignore", divide="ignore"):
        root = np.sqrt(np.where(xs < 1.0, 1.0 - xs ** 2, 1.0))
        inside = inside + np.where(xs < 1.0, 1.0 - root, 0.0)
        column = column + np.where(xs < 1.0, xs ** 2 / (2.0 * root), 0.0)
''' + RETURN


def cell(scratch, theory, name):
    path = scratch / "results" / theory / (name.replace("/", "__") + ".json")
    if not path.exists():
        return "no result"
    d = json.loads(path.read_text())
    s = (d.get("score") or {}).get("all") or {}
    verdict = s.get("verdict") or d.get("verdict") or "?"
    if verdict == "ABSTAIN":
        return "ABSTAIN"
    bits = [verdict + (" marginal" if s.get("marginal") else "")]
    n_cases = s.get("cases") or 1
    if s.get("chi2") is not None and s.get("dof"):
        bits.append("chi2 %.2f on %d" % (s["chi2"], s["dof"]))
    if n_cases > 1 and s.get("median_case_chi2_per_n") is not None:
        bits.append("median chi2/n over %d cases %.2f" % (n_cases, s["median_case_chi2_per_n"]))
    if s.get("p_value"):
        bits.append("p %.3g" % s["p_value"])
    return ", ".join(bits)


def run(scratch, theory):
    args = ["python3", "pe", "run", "-t", theory, "--no-probes", "--no-board", "-q", "-j", "1"]
    for e in EVALS:
        args += ["-e", e]
    out = subprocess.run(args, cwd=scratch, capture_output=True, text=True)
    if out.returncode:
        print(out.stderr[-800:])
    return {e: cell(scratch, theory, e) for e in EVALS}


def main():
    with tempfile.TemporaryDirectory(prefix="yield-law-") as scratch:
        scratch = pathlib.Path(scratch)
        for name in ("harness", "sdk"):
            shutil.copytree(ROOT / name, scratch / name, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy(ROOT / "pe", scratch / "pe")
        for name in ("evals", "data", "tools"):
            (scratch / name).symlink_to(ROOT / name)
        for name in ("asymmetric-tensor", "asymmetric-tensor-fork", "mond", "status-quo", "newton"):
            shutil.copytree(ROOT / "theories" / name, scratch / "theories" / name,
                            ignore=shutil.ignore_patterns("__pycache__"))
        medium = scratch / "theories/asymmetric-tensor-fork/modules/medium.py"
        original = medium.read_text()
        a, b = original.index("def nu(y):"), original.index("U = np.arange")
        abrupt = original[:a] + POINTWISE + original[b:]
        printed = 'return ctx.constants["c"] ** 2 / (2.0 * math.pi * hubble_radius * (1.0 + redshift))'
        assert printed in abrupt, "medium.py changed: update this script"
        constant = abrupt.replace(printed, printed.replace(" * (1.0 + redshift))", ")"))

        columns = []
        columns.append(("fork as scored (F1: smooth function, a0/(1+z))", run(scratch, "asymmetric-tensor-fork")))
        medium.write_text(abrupt)
        columns.append(("fork with the printed plateau law (with F3), a0/(1+z)", run(scratch, "asymmetric-tensor-fork")))
        medium.write_text(constant)
        columns.append(("the same, a0 constant", run(scratch, "asymmetric-tensor-fork")))
        assert RETURN in original[b:], "medium.py changed: update this script"
        medium.write_text(original[:a] + SUM + original[b:].replace(RETURN, SHELL))
        columns.append(("fork with the printed sum of step 5 (with F3), a0/(1+z)", run(scratch, "asymmetric-tensor-fork")))
        medium.write_text(original)
        columns.append(("frozen original (three zones as printed, two indices)", run(scratch, "asymmetric-tensor")))
        columns.append(("mond (the same smooth function, a0 fitted)", run(scratch, "mond")))
        columns.append(("status quo", run(scratch, "status-quo")))
        columns.append(("newton (visible matter only)", run(scratch, "newton")))
        for e in EVALS:
            print(e)
            for label, col in columns:
                print("    %-56s %s" % (label, col[e]))


if __name__ == "__main__":
    main()
