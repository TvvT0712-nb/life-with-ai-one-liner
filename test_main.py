import os
import tempfile
import unittest

import main


class TestEntry(unittest.TestCase):
    def test_winner_within_gate(self):
        line = main.choose()
        self.assertTrue(1 <= len(line) <= 140)
        self.assertNotIn("\n", line)
        self.assertTrue(line.strip())

    def test_all_candidates_within_gate(self):
        self.assertGreaterEqual(len(main.CANDIDATES), 14)
        for line, scores in main.CANDIDATES:
            self.assertTrue(1 <= len(line) <= 140, line)
            self.assertEqual(len(scores), 5)

    def test_winner_is_top_scored(self):
        best = max(main.score(s) for _, s in main.CANDIDATES)
        winner = [s for line, s in main.CANDIDATES if line == main.choose()]
        self.assertEqual(main.score(winner[0]), best)

    def test_write_entry_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            line = main.write_entry(path)
            with open(path, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), line + "\n")


if __name__ == "__main__":
    unittest.main()
