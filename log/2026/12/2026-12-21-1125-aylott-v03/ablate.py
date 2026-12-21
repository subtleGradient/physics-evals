"""Stage single-mechanism variants in a disposable checkout. No scoring on import."""
from pathlib import Path
import sys
import subprocess as sp

OLD = "a96bb25436617406227f73ea0ca88a3abad7b2c9"
NEW = "4d8ef752a805b56651a7a9b97c13703fdac876da"
VARIANTS = ["oldproof", "noProof", "single", "dephase", "uniform", "columns"]
sys.path.insert(0, str(Path.cwd()))
from harness import complexity, theory


def source(ref, name):
    return sp.check_output(["git", "show", f"{ref}:theories/aylott/{name}"], text=True)


def replace(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old, new)


def between(s, start, end, change):
    return replace(s, s[s.index(start):s.index(end, s.index(start))], change)


def medium(s, variant):
    if variant == "single":
        return between(s, "  let all := orders", "/-- A1,", """  chainOrder ports (List.range ports.size) pats 1 0 (Array.replicate (2 ^ ports.size) 0)

""")
    if variant == "dephase":
        # Discard only H/V off-diagonal terms on non-final steps.
        return replace(s, "let cross := xs.foldl", "let cross := if xs.size > 1 then Complex.real 0 else xs.foldl")
    if variant == "uniform":
        # Normalized uniform half, with its port derivative away from kinks.
        s = replace(s, "mass Float.sin (overlap halfPi (offset anchor port s)) / 2",
                    "mass id (overlap halfPi (offset anchor port s)) / pi")
        return replace(s, "if d >= 0 then -Float.cos (d - halfPi) / 2 else Float.cos (d + halfPi) / 2",
                       "if d == 0 || d == -pi then 0 else if d > 0 then -1/pi else 1/pi")
    if variant == "columns":
        # Each H/V completion gives an anchor, no principal axes. The orthogonal
        # phasor to e is (-conj(e.v),conj(e.h)). Zero columns do not vote.
        return between(s, "/-- Form the principal", "/-- A joint law", """def splitMass (xs : Array Phasor) (e : Phasor) : Float :=
  let weight (x : Phasor) := x.h.norm2 + x.v.norm2
  let vote (x : Phasor) :=
    let a := (e.inner x).norm2
    let b := (e.h * x.v + Complex.real (-1) * e.v * x.h).norm2
    weight x * lambertMass 0 (2 * Float.atan2 (Float.sqrt b) (Float.sqrt a)) .plus
  xs.foldl (fun s x => s + vote x) 0 / xs.foldl (fun s x => s + weight x) 0

""")
    return s


def stage(key):
    name = "_golf_ablate_" + key.lower()
    path = Path("theories", name)
    assert not path.exists() and not Path("results",name).exists()
    old = key in ("oldproof","single")
    ref = OLD if old else NEW
    (path/"Aylott").mkdir(parents=True)
    files = ["Main.lean", "lakefile.toml", "lean-toolchain", "lake-manifest.json", "theory.yaml",
             "Aylott/Apparatus.lean", "Aylott/Bell.lean", "Aylott/Medium.lean"]
    proofs = key not in ("oldproof", "noProof")
    if proofs:
        files += ["Aylott/Laws.lean", "Aylott/Balance.lean"]
    for f in files:
        s = source(ref, f)
        if f == "theory.yaml":
            s = replace(s, "name: aylott", "name: " + name)
        if f == "Main.lean" and not proofs:
            s = replace(s, "import Aylott.Laws\nimport Aylott.Balance\n", "")
        if f == "Aylott/Medium.lean":
            s = medium(s,key)
        (path/f).write_text(s)
    print(name, ref, int(complexity.description(theory.load_manifest(name))["description_bits"]), "bits")


if __name__ == "__main__":
    assert sys.argv[1:] == ["--stage-in-disposable-checkout"]
    for key in VARIANTS:
        stage(key)
