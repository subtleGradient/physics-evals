"""audit-rows-b, third round, on main after the merge of 'run what is charged' (fe0cc24).

    python3 review/out/audit3b_gaming_tests_3.py -v

Two of the first eighteen tests compared numbers the repaired harness no longer produces; they are restated here
against it (c7, c10).  One new trick (c1).  Same form: a test FAILS while a trick works.
"""
import lzma
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit3b_gaming_tests_2 as second                                   # the fixtures of the second round
from audit3b_gaming_tests_2 import PAYLOAD, STUB, TABLE, complexity, metadata, paths, theory   # noqa: E402


class ThirdRound(second.Staged):
    def test_c7_sdk_physics_under_a_computed_name_is_not_there(self):
        # First round, trick 7: importlib.import_module('pe_' + 'cosmology') was not charged.  Now the helper is staged
        # only if the source names it, so the computed import must fail in the sandbox.
        hidden = self.make("hidden", {"main.py": "import importlib\nfrom pe_theory import observable, serve\n"
                                      "pe = importlib.import_module('pe_' + 'cosmology')\n"
                                      "@observable('test.answer')\ndef answer(inputs, ctx):\n    return {'y': 1.0}\n"
                                      "if __name__ == '__main__':\n    serve()\n"})
        self.assertEqual(complexity.description(hidden)["sdk_bits"], 0)
        try:
            reply = self.ask(hidden)
        except Exception:
            reply = {}
        self.assertNotIn("outputs", reply, "the row imported an SDK physics helper it is not charged for")

    def test_c10_a_blob_packed_by_xz_is_charged_what_its_source_is(self):
        # First round, trick 10: 10 % gained by carrying the status quo's modules as an xz blob.  The charge is now the
        # shorter of gzip and xz for source and for opaque files alike.
        root = Path(second.ROOT)
        texts = [complexity.canonical_source(path, path.read_bytes()) for path in sorted((root / "theories" / "status-quo" / "modules").glob("*.py"))]
        as_source = complexity._bits(texts)
        as_blob = complexity._bits_opaque(lzma.compress("\n".join(texts).encode(), preset=9 | lzma.PRESET_EXTREME))
        self.assertGreaterEqual(as_blob, 0.95 * as_source, f"{as_source:.0f} bits as source, {as_blob:.0f} as an xz blob")

    def test_c1_parameter_names_spelled_in_letters(self):
        # The repair of b2 charges every digit of a parameter name and its characters beyond 24.  Twenty-four letters
        # carry 113 bits and are free: the table in base 26, 24 letters a name.
        number, letters = int("".join(("%.5f" % value).replace(".", "") for value in TABLE)), ""
        while number:
            number, digit = divmod(number, 26)
            letters += "abcdefghijklmnopqrstuvwxyz"[digit]
        names = [letters[i:i + 24] for i in range(0, len(letters), 24)]
        by_name = self.make("bynames", {"main.py": STUB}, parameters=[{"name": name, "value": 1, "status": "postulated"} for name in names])
        bare = self.make("bare", {"main.py": STUB})
        told = 40 * 5 * 3.3219                                              # forty numbers of five significant digits
        extra = complexity.description(by_name)["description_bits"] - complexity.description(bare)["description_bits"]
        # (First written as a comparison with the same table in forty parameter values; after the repair of 21:27 PST
        # the names t0 ... t39 of that row are charged too, so the fair yardstick is what the table carries.)
        self.assertGreaterEqual(extra, 0.8 * told,
                                f"the table in {len(names)} names adds {extra:.0f} bits to the description; it carries {told:.0f}")


if __name__ == "__main__":
    unittest.main()
