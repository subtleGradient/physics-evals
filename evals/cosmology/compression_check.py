#!/usr/bin/env python3
"""Is the node compression lossless for smooth theories?

    python3 evals/cosmology/compression_check.py

For each supernova compilation: the node grid, the chi2 of the interpolant
against the full compilation (chi2_min), and, for parameter-free reference
curves spanning deceleration parameters from +1/2 to -1, the chi2 against all
light curves next to chi2_min + chi2 against the nodes.  If the compression
loses nothing the two agree.  The reference curves are kinematic extremes, not
candidates; flat Lambda-CDM with Omega_m = 0.3 is shown because it is the
reference model of the published Union3 compression.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "sdk" / "python")]

from harness.evalspec import BuildContext  # noqa: E402
from pe_cosmology import Background  # noqa: E402

REFERENCES = {
    "Einstein-de Sitter (q0 = +1/2)": Background(lambda z: (1 + z) ** 1.5),
    "Milne, empty (q0 = 0)": Background(lambda z: 1 + z, omega_k=1.0),
    "flat LCDM, Omega_m = 0.3": Background(lambda z: np.sqrt(0.3 * (1 + z) ** 3 + 0.7)),
    "de Sitter (q0 = -1)": Background(lambda z: np.ones_like(z)),
}


def main():
    ctx = BuildContext(Path(__file__).resolve().parent / "pantheonplus")
    shared = ctx.pack_module()
    for loader, first in ((shared.pantheonplus, shared.PANTHEONPLUS_Z_MIN), (shared.des_sn5yr, shared.DES_Z_MIN),
                          (shared.des_dovekie, shared.DES_Z_MIN)):
        sample = loader(ctx)
        nodes = shared.compress_to_nodes_cached(sample, first)
        print(f"\n{sample['name']}: {sample['mu'].size} light curves -> {nodes['mu'].size} nodes")
        print("  nodes z:", " ".join(f"{value:.4g}" for value in nodes["z_cmb"]))
        print("  light curves per interval:", " ".join(str(count) for count in nodes["counts"]))
        print("  node sigma (mag):", " ".join(f"{value:.3f}" for value in np.sqrt(np.diag(nodes["cov"]))))
        print(f"  chi2_min of the interpolant: {nodes['chi2_min']:.2f} on {sample['mu'].size - nodes['mu'].size} dof")
        print(f"  {'reference curve':34s} {'chi2 full':>10s} {'chi2 nodes':>11s} {'nodes + min - full':>19s}")
        for name, model in REFERENCES.items():
            full = shared.profiled_chi2(sample["mu"] - model.distance_modulus(sample["z_cmb"], sample["z_hel"]), sample["cov"])
            reduced = shared.profiled_chi2(nodes["mu"] - model.distance_modulus(nodes["z_cmb"]), nodes["cov"])
            print(f"  {name:34s} {full:10.2f} {reduced:11.2f} {reduced + nodes['chi2_min'] - full:19.2f}")

    # The distance ladder: absolute moduli, nothing profiled on the node side; on the full side the
    # absolute magnitude is profiled over Hubble-flow and calibrator rows together.
    ladder = shared.distance_ladder_nodes(ctx)
    rows = ladder["rows"]
    print(f"\nSH0ES distance ladder: {ladder['hubble_flow']} Hubble-flow + {ladder['calibrators']} calibrator light curves -> {ladder['mu'].size} nodes")
    print("  nodes z:", " ".join(f"{value:.4g}" for value in ladder["z_cmb"]))
    print("  light curves per interval:", " ".join(str(count) for count in ladder["counts"]))
    print("  node sigma (mag):", " ".join(f"{value:.3f}" for value in np.sqrt(np.diag(ladder["cov"]))))
    print(f"  absolute magnitude M = {ladder['absolute_magnitude']:.4f} +- {ladder['absolute_magnitude_sigma']:.4f}")
    print(f"  chi2_min of the interpolant: {ladder['chi2_min']:.2f}")
    print(f"  {'reference curve':34s} {'chi2 full':>10s} {'chi2 nodes':>11s} {'nodes + min - full':>19s}")
    speed_of_light = 299792.458
    for label, expansion, curvature in (("flat LCDM 0.3", lambda z: np.sqrt(0.3 * (1 + z) ** 3 + 0.7), 0.0),
                                        ("Einstein-de Sitter", lambda z: (1 + z) ** 1.5, 0.0), ("Milne", lambda z: 1 + z, 1.0)):
        for h0 in (65.0, 70.0, 75.0):
            model = Background(expansion, omega_k=curvature, h0_km_s_mpc=h0, c_km_s=speed_of_light)
            stacked = np.concatenate([rows["m_flow"] - model.absolute_distance_modulus(rows["z_cmb"], rows["z_hel"]), rows["calibrator_offset"]])
            full = shared.profiled_chi2(stacked, rows["cov"])
            difference = ladder["mu"] - model.absolute_distance_modulus(ladder["z_cmb"])
            reduced = float(difference @ np.linalg.solve(ladder["cov"], difference))
            print(f"  {label + ', H0 = ' + format(h0, '.0f'):34s} {full:10.2f} {reduced:11.2f} {reduced + ladder['chi2_min'] - full:19.2f}")


if __name__ == "__main__":
    main()
