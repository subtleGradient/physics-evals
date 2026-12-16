"""Scope: what a theory claims to cover, and OUT_OF_SCOPE against ABSTAIN.  Run:  python3 -m unittest discover -s tests"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from harness import scoreboard, scoring, theory as theory_module  # noqa: E402


def cell(name, eval_id, verdict, matched=0.0, available=10.0):
    score = {"verdict": verdict, "matched_bits": matched, "available_bits": available, "cases": 3, "answered": 3 if verdict in scoring.SCORED else 0,
             "closeness": matched / available, "chi2": 1.0, "n": 3, "chi2_per_dof": 0.3, "sigma": 0.5, "dof": 3, "p_value": 0.9}
    return {"theory": name, "eval": eval_id, "score": {"all": score}, "flags": [], "probes": {}}


EVALS = ["gravity/mercury-perihelion", "gravity/solar-light-deflection", "lorentz/gw-polarization", "lorentz/light-speed-isotropy",
         "atomic/hydrogen-levels", "nuclear/charge-radii"]
OBSERVABLES = {"gravity/mercury-perihelion": "orbit.perihelion_advance", "gravity/solar-light-deflection": "light.deflection",
               "lorentz/gw-polarization": "gw.polarization_content", "lorentz/light-speed-isotropy": "lorentz.light_speed_anisotropy",
               "atomic/hydrogen-levels": "atom.level_energy", "nuclear/charge-radii": "nucleus.charge_radius"}


class ScopeMatching(unittest.TestCase):
    def test_pack_eval_glob_observable_and_all(self):
        scope = {"items": ["gravity", "lorentz/gw-*", "atom.level_energy"]}
        self.assertTrue(scoring.in_scope(scope, "gravity/mercury-perihelion"))
        self.assertTrue(scoring.in_scope(scope, "lorentz/gw-polarization"))
        self.assertFalse(scoring.in_scope(scope, "lorentz/light-speed-isotropy", "lorentz.light_speed_anisotropy"))
        self.assertTrue(scoring.in_scope(scope, "atomic/hydrogen-levels", "atom.level_energy"))
        self.assertFalse(scoring.in_scope(scope, "nuclear/charge-radii", "nucleus.charge_radius"))
        self.assertTrue(scoring.in_scope({"items": "all"}, "nuclear/charge-radii"))
        self.assertEqual(scoring.declared_scope({"scope": "all"}), "all")
        self.assertEqual(scoring.declared_scope({"scope": ["gravity", " cosmology "]}), ["gravity", "cosmology"])
        self.assertIsNone(scoring.declared_scope({}))

    def test_default_scope_is_the_packs_answered(self):
        scope = scoring.effective_scope({}, ["gravity/mercury-perihelion", "lorentz/gw-polarization"])
        self.assertFalse(scope["declared"])
        self.assertEqual(scope["items"], ["gravity", "lorentz"])
        self.assertTrue(scoring.in_scope(scope, "lorentz/light-speed-isotropy"))     # same pack: an abstention there stays ABSTAIN
        self.assertFalse(scoring.in_scope(scope, "atomic/hydrogen-levels"))

    def test_only_abstentions_outside_the_scope_change(self):
        scope = {"items": ["gravity"]}
        self.assertEqual(scoring.scope_verdict("ABSTAIN", scope, "atomic/hydrogen-levels"), scoring.OUT_OF_SCOPE)
        self.assertEqual(scoring.scope_verdict("ABSTAIN", scope, "gravity/mercury-perihelion"), "ABSTAIN")
        self.assertEqual(scoring.scope_verdict("PASS", scope, "atomic/hydrogen-levels"), "PASS")     # an answer is an answer
        self.assertEqual(scoring.scope_verdict("ERROR", scope, "atomic/hydrogen-levels"), "ERROR")


class ScopeOnTheBoard(unittest.TestCase):
    def results_for(self, name):
        return {(name, "gravity/mercury-perihelion"): cell(name, "gravity/mercury-perihelion", "PASS", 9.0),
                (name, "gravity/solar-light-deflection"): cell(name, "gravity/solar-light-deflection", "ABSTAIN"),
                (name, "lorentz/gw-polarization"): cell(name, "lorentz/gw-polarization", "PASS", 8.0),
                (name, "lorentz/light-speed-isotropy"): cell(name, "lorentz/light-speed-isotropy", "ABSTAIN"),
                (name, "atomic/hydrogen-levels"): cell(name, "atomic/hydrogen-levels", "ABSTAIN"),
                (name, "nuclear/charge-radii"): cell(name, "nuclear/charge-radii", "ABSTAIN")}

    def test_declared_scope_gives_out_of_scope_cells_and_coverage(self):
        manifest = dict(theory_module.load_manifest("newton"), scope=["gravity", "lorentz/gw-polarization"])
        results = self.results_for("newton")
        scope = scoreboard.apply_scope("newton", manifest, results, EVALS, OBSERVABLES)
        self.assertTrue(scope["declared"])
        self.assertEqual(scope["evals"], ["gravity/mercury-perihelion", "gravity/solar-light-deflection", "lorentz/gw-polarization"])
        verdict = lambda eval_id: results[("newton", eval_id)]["score"]["all"]["verdict"]
        self.assertEqual(verdict("gravity/solar-light-deflection"), "ABSTAIN")              # inside the scope: still an abstention
        self.assertEqual(verdict("lorentz/light-speed-isotropy"), scoring.OUT_OF_SCOPE)     # same pack, but not claimed
        self.assertEqual(verdict("atomic/hydrogen-levels"), scoring.OUT_OF_SCOPE)
        self.assertEqual(verdict("gravity/mercury-perihelion"), "PASS")
        row = scoreboard.theory_summary("newton", manifest, results, EVALS, set(EVALS), {eval_id: 10.0 for eval_id in EVALS}, scope)
        self.assertEqual(row["OUT_OF_SCOPE"], 3)
        self.assertEqual(row["ABSTAIN"], 1)
        self.assertEqual(row["coverage"]["in_scope"], 3)
        self.assertEqual(row["coverage"]["answered"], 2)
        self.assertAlmostEqual(row["coverage"]["scope"], 0.5)
        self.assertAlmostEqual(row["coverage"]["answered_share"], 2 / 6)
        # An out-of-scope cell is zero in closeness, exactly as an abstention: the denominator is every counted eval.
        self.assertAlmostEqual(row["coverage_closeness"], (9.0 + 8.0) / 60.0)
        self.assertEqual(scoreboard.cell_text(results[("newton", "atomic/hydrogen-levels")]), "out of scope")
        self.assertEqual(scoreboard.cell_text(results[("newton", "gravity/solar-light-deflection")]), "abstain")

    def test_without_a_declaration_the_packs_answered_are_the_scope(self):
        manifest = {key: value for key, value in theory_module.load_manifest("newton").items() if key != "scope"}
        results = self.results_for("newton")
        scope = scoreboard.apply_scope("newton", manifest, results, EVALS, OBSERVABLES)
        self.assertFalse(scope["declared"])
        self.assertEqual(scope["items"], ["gravity", "lorentz"])
        verdict = lambda eval_id: results[("newton", eval_id)]["score"]["all"]["verdict"]
        self.assertEqual(verdict("lorentz/light-speed-isotropy"), "ABSTAIN")               # a pack it answers in
        self.assertEqual(verdict("atomic/hydrogen-levels"), scoring.OUT_OF_SCOPE)          # a pack it never answers in
        row = scoreboard.theory_summary("newton", manifest, results, EVALS, set(EVALS), {eval_id: 10.0 for eval_id in EVALS}, scope)
        self.assertEqual((row["ABSTAIN"], row["OUT_OF_SCOPE"]), (2, 2))
        self.assertAlmostEqual(row["coverage"]["scope"], 4 / 6)

    def test_scope_all_has_no_out_of_scope_cells(self):
        manifest = dict(theory_module.load_manifest("newton"), scope="all")
        results = self.results_for("newton")
        scope = scoreboard.apply_scope("newton", manifest, results, EVALS, OBSERVABLES)
        self.assertEqual(scope["items"], "all")
        self.assertTrue(all(result["score"]["all"]["verdict"] != scoring.OUT_OF_SCOPE for result in results.values()))
        row = scoreboard.theory_summary("newton", manifest, results, EVALS, set(EVALS), {eval_id: 10.0 for eval_id in EVALS}, scope)
        self.assertEqual(row["ABSTAIN"], 4)
        self.assertAlmostEqual(row["coverage"]["scope"], 1.0)


class EveryTheoryDeclaresItsScope(unittest.TestCase):
    def test_every_non_fixture_theory_declares_scope(self):
        # A theory lands with a statement of what it claims to cover, so that 'out of scope' and 'no answer'
        # mean different things across the whole board (docs/WRITING_A_THEORY.md).  Fixtures are exempt.
        # theories/asymmetric-tensor is the collaborator's manifest, frozen at its commit; it keeps the default
        # (the packs it answers) until its author declares one.  Remove it from FROZEN when that happens.
        frozen = {"asymmetric-tensor"}
        missing = [name for name in theory_module.discover(include_fixtures=False)
                   if name not in frozen and scoring.declared_scope(theory_module.load_manifest(name)) is None]
        self.assertEqual(missing, [], f"theories without a 'scope:' line in theory.yaml: {missing}")


if __name__ == "__main__":
    unittest.main()
