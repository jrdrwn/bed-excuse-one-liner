"""Tests for the bed-excuse one-liner entry."""

import os
import tempfile
import unittest

import main


class TestBedExcuse(unittest.TestCase):
    def test_length_within_gate(self):
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 280)

    def test_single_line(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)
        self.assertEqual(main.validate(main.LINE), main.LINE)

    def test_validate_rejects_bad_input(self):
        with self.assertRaises(ValueError):
            main.validate("")
        with self.assertRaises(ValueError):
            main.validate("x" * 281)
        with self.assertRaises(ValueError):
            main.validate("two\nlines")

    def test_deterministic_output_via_entry_out(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "nested", "entry.txt")
            old = os.environ.get("ENTRY_OUT")
            os.environ["ENTRY_OUT"] = out
            try:
                self.assertEqual(main.main([]), 0)
                with open(out, encoding="utf-8") as handle:
                    first = handle.read()
                self.assertEqual(main.main([]), 0)
                with open(out, encoding="utf-8") as handle:
                    second = handle.read()
            finally:
                if old is None:
                    os.environ.pop("ENTRY_OUT", None)
                else:
                    os.environ["ENTRY_OUT"] = old
            self.assertEqual(first, second)
            self.assertEqual(first, main.LINE + "\n")
            self.assertEqual(len(first.strip().splitlines()), 1)


if __name__ == "__main__":
    unittest.main()
