import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


class EntryTests(unittest.TestCase):
    def test_exact_entry_and_length(self):
        self.assertEqual(main.ENTRY, "Ho ho ho! In my defense, your letter said 'a pony,' and at 30,000 feet that sounds exactly like 'phony' — enjoy the inflatable horse, kiddo!")
        self.assertEqual(len(main.ENTRY), 140)
        self.assertLessEqual(len(main.ENTRY), 200)
        self.assertEqual(main.validate_entry(main.ENTRY), main.ENTRY)

    def test_santa_voice_and_punchline(self):
        self.assertTrue(main.ENTRY.startswith("Ho ho ho!"))
        for beat in ("a pony", "phony", "30,000 feet",
                     "inflatable horse", "kiddo"):
            self.assertIn(beat, main.ENTRY)
        # English line: the em dash is the only non-ASCII character.
        self.assertEqual([c for c in main.ENTRY if not c.isascii()], ["—"])

    def test_rejects_bad_shapes(self):
        bad_entries = [
            "",
            "   ",
            "x" * 201,
            " " + main.ENTRY,
            main.ENTRY + " ",
            '"' + main.ENTRY + '"',
            "Sorry, wrong gift.",  # no Santa voice, no joke
            main.ENTRY.replace("phony", "pony"),  # pun removed
        ]
        for bad in bad_entries:
            with self.subTest(bad=bad[:60]):
                with self.assertRaises(ValueError):
                    main.validate_entry(bad)

    def test_write_and_readback_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            self.assertEqual(main.write_entry(path), main.ENTRY)
            with open(path, "rb") as handle:
                raw = handle.read()
            self.assertEqual(raw, main.ENTRY.encode("utf-8"))
            self.assertFalse(raw.endswith(b"\n"))


if __name__ == "__main__":
    unittest.main()
