"""Checks of galaxies/kmos3d-peak-speed: the table, the matching rule, the thick-disc formula, the error model.

    python3 -m unittest evals/galaxies/tests/test_kmos3d.py
"""
import importlib.util
import math
import sys
import unittest
from pathlib import Path

import numpy as np
import yaml
from scipy.integrate import quad
from scipy.special import k0

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
DATA = ROOT / "data"

spec = importlib.util.spec_from_file_location("kmos3d_build", ROOT / "evals" / "galaxies" / "kmos3d-peak-speed" / "build.py")
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


class Context:
    def data(self, relative):
        return DATA / relative


VALUES = {name: entry["value"] for name, entry in yaml.safe_load((DATA / "kmos3d-ubler2017" / "peak_speed_values.yaml").read_text())["values"].items()}
ROWS = build.read_tully_fisher(DATA / "kmos3d-ubler2017" / "Ubler2017_KMOS3D_TFR.tsv")
CATALOGUE = build.read_catalogue(DATA / "kmos3d-wisnioski2019" / "Wisnioski2019_KMOS3D.tsv")
BANDS = {"z09": (0.0, 1.2), "z15": (1.2, 1.8), "z23": (1.8, 9.9)}


class Table(unittest.TestCase):
    def test_counts_against_the_paper(self):
        self.assertEqual(len(ROWS), 135)
        for band, (lo, hi) in BANDS.items():
            self.assertEqual(sum(lo <= row["z"] < hi for row in ROWS), VALUES["table1_subsample_sizes"][band])

    def test_median_speeds_against_table_1(self):
        # Table 1 prints 239, 263, 260 km/s; the table gives 239.1, 262.9, 257.1 (the last differs by 3 km/s:
        # rounding of the printed table or a later revision of a few rows; recorded, not explained).
        for band, (lo, hi) in BANDS.items():
            median = np.median([row["v_circ_max"] for row in ROWS if lo <= row["z"] < hi])
            self.assertLess(abs(median - VALUES["table1_median_peak_circular_speed_kms"][band][0]), 3.5)

    def test_every_row_is_rotation_dominated(self):
        # the sample cut v_rot,max / sigma0 > sqrt(4.4).  Our reconstruction v_rot^2 = v_circ^2 - 2 * 2.2 * sigma0^2
        # (Eq. 1 at 2.2 R_d) is approximate, because the maxima of v_rot and of v_circ lie at different radii:
        # one row (number 6) falls 4% short of the cut in this reconstruction; none falls further.
        ratios = [(row["v_circ_max"] ** 2 - VALUES["pressure_support_coefficient"] * VALUES["peak_radius_in_scale_lengths"] * row["sigma0"] ** 2)
                  / (VALUES["rotation_dominated_cut"] * row["sigma0"] ** 2) for row in ROWS]
        self.assertGreater(min(ratios), 0.95)
        self.assertEqual(sum(ratio < 1.0 for ratio in ratios), 1)


class Matching(unittest.TestCase):
    def test_tally(self):
        pairs, tally = build.match(ROWS, CATALOGUE)
        self.assertEqual(tally, {"matched": 116, "none": 13, "several": 6, "contested": 0})
        self.assertEqual(len({entry["id"] for _, entry in pairs}), 116)

    def test_chance_rate_is_small(self):
        # the same rule against the catalogue shifted in redshift: partners found by chance alone
        found = []
        for shift in (-0.012, -0.008, -0.004, 0.004, 0.008, 0.012):
            shifted = [dict(entry, z=entry["z"] + shift) for entry in CATALOGUE]
            found.append(sum(len(build.candidates(row, shifted)) > 0 for row in ROWS))
        self.assertLess(np.mean(found) / len(ROWS), 0.03)

    def test_redshifts_agree_within_the_rounding_and_a_reduction_difference(self):
        pairs, _ = build.match(ROWS, CATALOGUE)
        difference = np.array([entry["z"] - row["z"] for row, entry in pairs])
        self.assertLess(difference.std(), 0.0006)
        self.assertLess(abs(difference.mean()), 0.0003)

    def test_sizes_resemble_table_1(self):
        # Table 1 gives radii corrected to rest-frame 5000 A (4.8, 4.9, 4.0 kpc); H-band radii are expected to be
        # somewhat smaller at z < 1.8, where the H band is redder than 5000 A in the rest frame.
        cases = build.build(Context())["cases"]
        for band, (lo, hi) in BANDS.items():
            median = np.median([case["meta"]["r_eff_kpc"] for case in cases if lo <= case["inputs"]["redshift"] < hi])
            printed = VALUES["table1_median_effective_radius_5000A_kpc"][band][0]
            self.assertLess(median, printed + 0.2)
            self.assertGreater(median, 0.85 * printed)


class ThickDisc(unittest.TestCase):
    def test_thin_limit_is_freeman(self):
        for x in (0.5, 1.0, 2.2, 4.0):
            self.assertAlmostEqual(build.thick_disc_speed_squared(x, 0.002) / build.freeman_speed_squared(x), 1.0, delta=0.004)

    def test_sphere_is_enclosed_mass_over_radius(self):
        for x in (1.0, 3.0):
            enclosed = 2.0 / math.pi * quad(lambda t: float(k0(t)) * t * t, 0.0, x)[0]
            self.assertAlmostEqual(build.thick_disc_speed_squared(x, 1.0 - 1e-9), enclosed / x, delta=1e-5)

    def test_projection_of_the_density_is_exponential(self):
        # face-on: Sigma(R) = 2 q Int_R^inf rho(m) m dm / sqrt(m^2 - R^2) with rho = K0(m) / (pi q), Sigma0 = R_d = 1
        for radius in (0.5, 2.0):
            column = 2.0 / math.pi * quad(lambda u: float(k0(radius * math.cosh(u))) * radius * math.cosh(u), 0.0, 30.0 / radius)[0]
            self.assertAlmostEqual(column, math.exp(-radius), delta=1e-6)

    def test_peak_is_lower_than_freeman_by_the_papers_range(self):
        grid = np.linspace(1.5, 3.5, 201)
        thick = max(build.thick_disc_speed_squared(x, VALUES["intrinsic_axis_ratio_q0"]) for x in grid)
        thin = max(build.freeman_speed_squared(x) for x in grid)
        deficit = 100.0 * (1.0 - math.sqrt(thick / thin))
        lo, hi = VALUES["thick_disc_peak_below_freeman_percent"]
        self.assertTrue(lo <= deficit <= hi, deficit)
        at_22 = build.thick_disc_speed_squared(VALUES["peak_radius_in_scale_lengths"], VALUES["intrinsic_axis_ratio_q0"])
        self.assertGreater(math.sqrt(at_22 / thick), 0.998)         # the curve is flat near its peak: 2.2 R_d is as good as the peak


class Cases(unittest.TestCase):
    def test_inputs_are_consistent(self):
        cases = build.build(Context())["cases"]
        self.assertEqual(len(cases), 116)
        for case in cases:
            inputs = case["inputs"]
            self.assertAlmostEqual(inputs["radius_outer_kpc"] / inputs["disk_scale_length_kpc"], 2.2, places=9)
            mass = inputs["stellar_mass_msun"] + inputs["gas_mass_msun"]
            point = math.sqrt(build.GM_SUN * mass / (inputs["radius_outer_kpc"] * build.KPC)) / 1e3
            self.assertAlmostEqual(inputs["v_baryon_outer_kms"] / point, 0.850, delta=0.002)    # sqrt(0.3282 x 2.2): less than the point mass, part of the disc lies outside
            terms = case["meta"]["sigma_log10_terms"]
            self.assertAlmostEqual(terms["total"], math.sqrt(sum(terms[key] ** 2 for key in ("velocity", "mass", "size", "pressure", "bulge"))))
            self.assertTrue(0.07 < terms["total"] < 0.13)


if __name__ == "__main__":
    unittest.main()
