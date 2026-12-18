"""Tests for the Black Opium-inspired recipe entry."""

import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import main


class EntryTextTest(unittest.TestCase):
    def test_gate_length_and_content(self) -> None:
        text = main.ENTRY
        self.assertGreaterEqual(len(text), 1)
        self.assertLessEqual(len(text), 1000)
        self.assertTrue(text.strip())
        text.encode("utf-8")

    def test_all_public_notes_present(self) -> None:
        lowered = main.ENTRY.lower()
        for note in main.REQUIRED_NOTES:
            self.assertIn(note, lowered)

    def test_recipe_sections_present(self) -> None:
        lowered = main.ENTRY.lower()
        for phrase in ("30.00 g", "mix", "macerate", "patch-test", "safety"):
            self.assertIn(phrase, lowered)

    def test_validate_rejects_overlong_text(self) -> None:
        with self.assertRaises(ValueError):
            main.validate("x" * 1001)

    def test_main_writes_exact_entry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "entry.txt"
            with mock.patch.dict(os.environ, {"OUTPUT_PATH": str(target)}):
                main.main()
            self.assertEqual(target.read_text(encoding="utf-8"), main.ENTRY)


if __name__ == "__main__":
    unittest.main()
