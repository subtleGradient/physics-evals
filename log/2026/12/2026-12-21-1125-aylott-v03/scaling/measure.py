"""Time only the native Lean full joint, then validate every generated table."""
from pathlib import Path
from statistics import median
from struct import pack, unpack
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory
import argparse
import platform
import shutil

HERE = Path(__file__).resolve().parent
PARENT = "a96bb25436617406227f73ea0ca88a3abad7b2c9"
# Timed calls per block. One extra call for warmup in each process.
COUNTS = {2: 5000, 3: 1500, 4: 250, 5: 40, 6: 5, 8: 32, 10: 8, 12: 3, 14: 2, 16: 1}
BLOCKS = 7


def git(*args):
    return check_output(["git", *args], cwd=HERE, text=True).strip()


def build(folder, revision):
    commit = git("rev-parse", "--verify", "--end-of-options", revision + "^{commit}")
    print(folder.name, commit, git("show", f"{commit}:theories/aylott/lean-toolchain"), flush=True)
    (folder / "Aylott").mkdir(parents=True)
    for f in ("lean-toolchain", "lakefile.toml", "lake-manifest.json", "Aylott/Medium.lean"):
        blob = check_output(["git", "show", f"{commit}:theories/aylott/{f}"], cwd=HERE)
        (folder / f).write_bytes(blob)
    shutil.copyfile(HERE / "Scan.lean", folder / "Scan.lean")
    with (folder / "lakefile.toml").open("a") as cfg:
        cfg.write('\n[[lean_exe]]\nname = "scan"\nroot = "Scan"\n')
    run(["lake", "build", "scan"], cwd=folder, check=True, stdout=sys.stderr)
    return folder / ".lake/build/bin/scan"


def time_one(binary, n, block):
    count = COUNTS[n]
    raw = check_output([str(binary), str(n), str(count), str(block)], text=True)
    ns, bits = map(int, raw.split())
    return ns/count/1000, unpack(">d", pack(">Q", bits))[0]


def report(binaries):
    print(platform.system(), platform.release(), platform.machine(), f"{BLOCKS} blocks")
    print("n label calls_per_block median_us speedup worst_err block_means_us")
    for n, count in COUNTS.items():
        labels = list(binaries) if n <= 6 else ["candidate"]
        results = {label: [] for label in labels}
        for b in range(BLOCKS):
            for label in (labels[::-1] if b % 2 else labels):
                results[label].append(time_one(binaries[label], n, b))
        baseline = None
        for label, observations in results.items():
            us, errors = zip(*observations)
            central = median(us)
            speedup = f"{baseline/central:.2f}" if baseline else "—"
            print(n, label, count, f"{central:.3f}", speedup, f"{max(errors):.3g}",
                  *(f"{x:.3f}" for x in us), flush=True)
            baseline = central


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("candidate")
    args = parser.parse_args()
    with TemporaryDirectory() as temp:
        report({"parent": build(Path(temp)/"parent", PARENT),
                "candidate": build(Path(temp)/"candidate", args.candidate)})
