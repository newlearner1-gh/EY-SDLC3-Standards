import tempfile
import unittest
from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.validate_framework import REQUIRED_FILES, FrameworkValidationError, validate_framework


class ValidateFrameworkTests(unittest.TestCase):
    def create_framework(self, root: Path) -> None:
        for relative in REQUIRED_FILES:
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("# Valid\n", encoding="utf-8")

    def test_valid_framework(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.create_framework(root)
            self.assertEqual(list(REQUIRED_FILES), validate_framework(root))

    def test_missing_required_file(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.create_framework(root)
            (root / REQUIRED_FILES[0]).unlink()
            with self.assertRaises(FrameworkValidationError) as context:
                validate_framework(root)
            self.assertEqual("REQUIRED_FILES_MISSING", context.exception.code)

    def test_empty_required_file(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.create_framework(root)
            (root / REQUIRED_FILES[0]).write_text("  \n", encoding="utf-8")
            with self.assertRaises(FrameworkValidationError) as context:
                validate_framework(root)
            self.assertEqual("EMPTY_REQUIRED_FILE", context.exception.code)


if __name__ == "__main__":
    unittest.main()
