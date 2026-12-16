"""The reduction of Table VII of arXiv:2112.06861 to Gaussians, and the two checks of how its columns are read.

    python3 evals/dynamics/gw-graviton-mass/check_reduction.py
"""
import importlib.util
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from harness import evalspec  # noqa: E402

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("build", HERE / "build.py")
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


def main():
    ctx = evalspec.BuildContext(HERE)
    data = build.load(ctx)
    worst = 0.0
    for row in ("gwtc2", "gwtc3_43_events"):
        print(row)
        print("  alpha   mean/unit  sigma/unit   P(A<0) implied  printed  | implied with the caption's reading |  zero is at")
        for alpha, (negative, positive, quantile) in zip(data["alpha"], data["rows"][row]["bounds"]):
            mean, sigma, implied = build.gaussian_from_conditional_bounds(negative, positive)
            _, _, swapped = build.gaussian_from_conditional_bounds(positive, negative)
            worst = max(worst, abs(100 * implied - quantile))
            print(f"  {alpha:<5}  {mean:+9.3f}  {sigma:9.3f}   {100 * implied:12.0f}%  {quantile:6d}%  | {100 * swapped:30.0f}%    | {-mean / sigma:+.2f} sigma")
        mass = data["rows"][row]["graviton_mass_1e-23_ev"]
        negative, positive, _ = data["rows"][row]["bounds"][0]
        print(f"  graviton mass bound printed {mass}e-23 eV; sqrt of the '>' column {math.sqrt(positive * 1e-45) / 1e-23:.2f}e-23"
              f" (ratio {math.sqrt(positive * 1e-45) / 1e-23 / mass:.2f}); sqrt of the '<' column {math.sqrt(negative * 1e-45) / 1e-23:.2f}e-23"
              f" (ratio {math.sqrt(negative * 1e-45) / 1e-23 / mass:.2f})")
    print(f"largest difference between implied and printed P(A<0), reading used: {worst:.0f} percentage points")
    # How much of the eight offsets of GWTC-3 is one common fluctuation: spread of the eight |z|.
    z = []
    for negative, positive, _ in data["rows"]["gwtc3_43_events"]["bounds"]:
        mean, sigma, _ = build.gaussian_from_conditional_bounds(negative, positive)
        z.append(abs(mean / sigma))
    mean_z = sum(z) / len(z)
    variance = sum((v - mean_z) ** 2 for v in z) / (len(z) - 1)
    print(f"GWTC-3: the eight offsets from zero in sigma: {' '.join(f'{v:.2f}' for v in z)}; sum of squares {sum(v * v for v in z):.1f};"
          f" mean {mean_z:.2f}, sample variance {variance:.2f} (1 would be eight independent fits)")


if __name__ == "__main__":
    main()
