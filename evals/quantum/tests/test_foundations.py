"""Checks of the foundations evals of the quantum pack (Bell, GHZ, Leggett, delayed choice).

    python3 -m unittest evals/quantum/tests/test_foundations.py

They check the typed numbers against the PDFs, our reading of each formula against a number the papers print,
the recomputations from raw files against the papers' tables, and the ranking the evals exist to produce.
The ranking tests start the theories in the sandbox, as ./pe run does.
"""
import importlib.util
import math
import random
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))

from harness import evalspec, paths, run  # noqa: E402
from harness import theory as theory_module  # noqa: E402

PACK = Path(__file__).resolve().parents[1]


def module(path, name):
    import pe_theory
    pe_theory._REGISTRY.clear()          # each theory module registers its observables; here they are only imported
    spec = importlib.util.spec_from_file_location(name, path)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


QM = module(ROOT / "theories" / "status-quo" / "modules" / "quantum_foundations.py", "qf_status_quo")
LOCAL = module(ROOT / "theories" / "local-hidden-variables" / "modules" / "local_models.py", "qf_local")
LEGGETT = module(ROOT / "theories" / "leggett-nonlocal-realism" / "modules" / "leggett.py", "qf_leggett")
SHARED = evalspec.BuildContext(PACK / "bell-chsh").pack_module("_foundations")
TYPED = SHARED.load(evalspec.BuildContext(PACK / "bell-chsh"), "bell_tests")
HAVE_UPLOADS = (paths.uploads_root() / "18_arxiv-quantum-foundations-papers").exists()


def cell(theory, eval_name):
    result, _ = run.run_cell(theory_module.load_manifest(theory), evalspec.load(f"quantum/{eval_name}"), probes=False)
    return result["score"]["all"]


class TypedNumbers(unittest.TestCase):
    @unittest.skipUnless(HAVE_UPLOADS, "the PDFs are not on this machine")
    def test_every_printed_string_is_on_its_page(self):
        done = subprocess.run([sys.executable, str(ROOT / "data" / "quantum-foundations" / "check_typed_numbers.py")], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout[-2000:])


class Formulas(unittest.TestCase):
    def test_singlet_reaches_two_root_two(self):
        value = QM.chsh_combination([90.0, 0.0], [45.0, 135.0], -1.0, -1.0, 1.0, 1.0)
        self.assertAlmostEqual(abs(value), 2.0 * math.sqrt(2.0), places=12)

    def test_delft_expectation_is_the_authors(self):
        h = SHARED.numbers(TYPED, "hensen2015")
        b = 180.0 * (h["angle_b_base_over_pi"] + h["angle_epsilon_over_pi"])
        ours = abs(QM.chsh_combination([0.0, 90.0], [-b, b], -1.0, -(2.0 * h["state_fidelity"] - 1.0), h["readout_fidelity_a"], h["readout_fidelity_b"]))
        self.assertLess(abs(ours - h["expected_s"]), h["expected_s_sigma"])          # the paper prints 2.30 +- 0.07

    def test_leggett_reading_against_the_printed_values(self):
        g = SHARED.numbers(TYPED, "groeblacher2007")
        self.assertAlmostEqual(LEGGETT.leggett_bound(math.radians(18.8)), g["bound_at_18p8"], places=3)
        self.assertAlmostEqual(2.0 * (1.0 + math.cos(math.radians(18.8))), g["quantum_at_18p8"], places=3)
        self.assertAlmostEqual(-(g["e_a1_b1"] + g["e_a2_b2"] + 2.0 * g["e_a2_b3"]), g["s_nlhv"], places=3)   # the printed correlations give the printed S

    def test_nist_nominal_prediction_against_table_one(self):
        n = SHARED.numbers(TYPED, "shalm2015")
        build = module(PACK / "bell-nist-raw" / "build.py", "qf_nist_build")
        inputs = build.nominal_inputs(n)
        a, a2 = inputs["alice_angle_deg"]
        b, b2 = inputs["bob_angle_deg"]
        ratio = QM.click_probabilities(a, b, inputs)[0] / (QM.click_probabilities(a, b2, inputs)[1] + QM.click_probabilities(a2, b, inputs)[2] + QM.click_probabilities(a2, b2, inputs)[0])
        top, stop = n["table1_5pulse"]
        measured = top / (stop - top)
        sigma = measured * math.sqrt(1.0 / top + 1.0 / (stop - top))
        self.assertLess(abs(ratio - measured), 2.0 * sigma)      # 1.096 against 1.109 +- 0.020: the paper's own dataset
        self.assertGreater(ratio, 1.0)

    def test_local_model_never_exceeds_two(self):
        rng = random.Random(1998)
        worst = 0.0
        for _ in range(20000):
            a = [rng.uniform(-360, 360), rng.uniform(-360, 360)]
            b = [rng.uniform(-360, 360), rng.uniform(-360, 360)]
            zz, xx = rng.choice([-1.0, 1.0]), rng.choice([-1.0, 1.0])
            e = [[LOCAL.local_correlation(math.radians(x), math.radians(y), zz, xx) for y in b] for x in a]
            worst = max(worst, abs(e[0][0] + e[0][1] + e[1][0] - e[1][1]))
        self.assertLessEqual(worst, 2.0 + 1e-12)
        self.assertGreater(worst, 1.99)                           # and it reaches the bound

    def test_ghz_product_identity(self):
        for p1 in (-1, 1):
            for p2 in (-1, 1):
                for p3 in (-1, 1):
                    self.assertLessEqual(p1 + p2 + p3 - p1 * p2 * p3, 2)


@unittest.skipUnless(HAVE_UPLOADS and (paths.uploads_root() / "17_zenodo-quantum-foundations-data").exists(), "the data files are not on this machine")
class RawFiles(unittest.TestCase):
    def test_munich_events_reproduce_the_printed_tables(self):
        build = module(PACK / "bell-munich-raw" / "build.py", "qf_munich_build")
        r = SHARED.numbers(TYPED, "rosenfeld2017")
        ctx = evalspec.BuildContext(PACK / "bell-munich-raw")
        for run_id, key in (("2016-04-15", "s_2016_04_15"), ("2016-06-14", "s_2016_06_14")):
            table = build.read_counts(ctx.uploads(f"{build.DIRECTORY}/{build.RUNS[run_id]}"))
            values = [build.chsh(table[state], state)[0] for state in ("Psi-", "Psi+")]
            self.assertEqual(sum(sum(cell) for state in table.values() for cell in state.values()), 10000)
            self.assertAlmostEqual(0.5 * sum(values), r[key], places=2)        # event-based S of the run, as printed

    def test_nist_tables_are_labelled_and_above_one(self):
        build = module(PACK / "bell-nist-raw" / "build.py", "qf_nist_build2")
        ctx = evalspec.BuildContext(PACK / "bell-nist-raw")
        for name, _, _ in build.RUNS:
            ratio, sigma = build.ch_ratio(build.read_counts(ctx.uploads(f"{build.DIRECTORY}/{name}")))
            self.assertGreater(ratio, 1.0)
            self.assertLess(sigma, 0.03)


class Ranking(unittest.TestCase):
    def test_quantum_mechanics_passes_and_local_realism_fails(self):
        self.assertEqual(cell("status-quo", "bell-chsh")["verdict"], "PASS")
        self.assertEqual(cell("local-hidden-variables", "bell-chsh")["verdict"], "FAIL")
        self.assertEqual(cell("local-hidden-variables", "ghz-mermin")["verdict"], "FAIL")
        self.assertEqual(cell("local-hidden-variables", "bell-human-choices")["verdict"], "FAIL")

    def test_borrowers_give_the_status_quo_answers(self):
        reference = cell("status-quo", "bell-chsh")["chi2"]
        for row in ("quantum-theory", "pilot-wave", "superdeterminism"):
            self.assertAlmostEqual(cell(row, "bell-chsh")["chi2"], reference, places=9)

    def test_leggett_bound_is_below_the_measurement(self):
        score = cell("leggett-nonlocal-realism", "leggett-inequality")
        self.assertIn(score["verdict"], ("TENSION", "FAIL"))


if __name__ == "__main__":
    unittest.main()
