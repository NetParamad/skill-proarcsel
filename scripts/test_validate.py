"""Unit tests for the static validator."""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))

import validate


class TestDSHBoolean(unittest.TestCase):
    def test_truthy_forms(self):
        for value in (True, 1, "true", "TRUE", "yes", "On", "1"):
            with self.subTest(value=value):
                self.assertIs(validate.parse_dsh_boolean(value), True)

    def test_falsey_forms(self):
        for value in (False, 0, "false", "FALSE", "no", "Off", "0"):
            with self.subTest(value=value):
                self.assertIs(validate.parse_dsh_boolean(value), False)

    def test_invalid_forms(self):
        for value in (None, "", "maybe", 2, 1.0, []):
            with self.subTest(value=value):
                self.assertIsNone(validate.parse_dsh_boolean(value))


class TestInvocationFlags(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name) / "repo"
        shutil.copytree(
            REPO,
            self.root,
            ignore=shutil.ignore_patterns(".git", "__pycache__"),
        )
        self.skill_path = self.root / "SKILL.md"
        self.original = self.skill_path.read_text(encoding="utf-8")

    def tearDown(self):
        self.temp_dir.cleanup()

    def set_flag(self, key: str, value: str):
        lines = self.original.splitlines(keepends=True)
        closing = lines.index("---\n", 1)
        lines.insert(closing, f"{key}: {value}\n")
        self.skill_path.write_text("".join(lines), encoding="utf-8")

    def test_baseline_is_valid(self):
        self.assertEqual(validate.validate(self.root), [])

    def test_truthy_disable_flags_are_rejected(self):
        for value in ("true", '"true"', "yes", "on", "1", "TRUE"):
            with self.subTest(value=value):
                self.set_flag("disable-model-invocation", value)
                errors = validate.validate(self.root)
                self.assertTrue(
                    any("must stay model-invocable" in error for error in errors),
                    errors,
                )

    def test_falsey_user_invocable_flags_are_rejected(self):
        for value in ("false", '"false"', "no", "off", "0", "FALSE"):
            with self.subTest(value=value):
                self.set_flag("user-invocable", value)
                errors = validate.validate(self.root)
                self.assertTrue(
                    any("must stay user-invocable" in error for error in errors),
                    errors,
                )

    def test_allowed_flag_values_pass(self):
        self.set_flag("disable-model-invocation", "false")
        self.assertEqual(validate.validate(self.root), [])
        self.set_flag("user-invocable", "true")
        self.assertEqual(validate.validate(self.root), [])

    def test_invalid_flag_value_is_rejected(self):
        self.set_flag("disable-model-invocation", "sometimes")
        errors = validate.validate(self.root)
        self.assertTrue(any("must be a boolean" in error for error in errors), errors)

    def test_broken_image_link_is_rejected(self):
        readme = self.root / "README.md"
        readme.write_text(
            readme.read_text(encoding="utf-8") + "\n![missing](missing.png)\n",
            encoding="utf-8",
        )
        errors = validate.validate(self.root)
        self.assertTrue(
            any("missing link target: missing.png" in error for error in errors),
            errors,
        )

    def test_broken_reference_link_is_rejected(self):
        readme = self.root / "README.md"
        readme.write_text(
            readme.read_text(encoding="utf-8")
            + "\n[missing][ref]\n\n[ref]: missing.md\n",
            encoding="utf-8",
        )
        errors = validate.validate(self.root)
        self.assertTrue(
            any("missing link target: missing.md" in error for error in errors),
            errors,
        )

    def test_pycache_files_are_ignored(self):
        cache = self.root / "scripts" / "__pycache__"
        cache.mkdir()
        (cache / "validate.cpython-312.pyc").write_bytes(b"\x80\x04\x95\x00")
        self.assertEqual(validate.validate(self.root), [])


if __name__ == "__main__":
    unittest.main()
