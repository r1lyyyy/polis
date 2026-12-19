"""Regression tests for scripts/validate-skills.py and Agent Skills spec compliance."""

from __future__ import annotations

import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
VALIDATOR_PATH = REPO_ROOT / "scripts" / "validate-skills.py"


def _load_validator():
    spec = importlib.util.spec_from_file_location("validate_skills", VALIDATOR_PATH)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class TestValidateSkills(unittest.TestCase):
    def test_repo_passes_strict_validation(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(VALIDATOR_PATH), "--strict"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}")
        self.assertIn("Validated 30 skill file(s)", proc.stdout)
        self.assertIn("All checks passed.", proc.stdout)

    def test_catches_non_portable_frontmatter_and_missing_not_for_and_gotchas(self) -> None:
        val = _load_validator()
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            skill_dir = root / "skills" / "engines" / "bad-skill"
            skill_dir.mkdir(parents=True)
            skill_md = skill_dir / "SKILL.md"
            skill_md.write_text(
                "---\n"
                "name: wrong-name\n"
                "description: Handles generic stuff with <angle> brackets.\n"
                "license: MIT\n"
                "---\n\n"
                "# Bad Skill\n\nNo gotchas here.\n",
                encoding="utf-8",
            )
            errors, warnings = val.validate_file(skill_md, root)
            joined_e = "\n".join(errors)
            joined_w = "\n".join(warnings)
            self.assertIn("non-portable frontmatter", joined_e)
            self.assertIn("must equal folder name", joined_e)
            self.assertIn("angle brackets", joined_e)
            self.assertIn("Not for", joined_w)
            self.assertIn("## Gotchas", joined_w)

    def test_catches_bad_openai_yaml(self) -> None:
        val = _load_validator()
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            skill_dir = root / "skills" / "runtime" / "sample-skill"
            (skill_dir / "agents").mkdir(parents=True)
            (skill_dir / "agents" / "openai.yaml").write_text(
                'interface:\n'
                '  display_name: "Sample"\n'
                '  short_description: "Too short"\n'
                '  default_prompt: "Missing dollar skill ref"\n',
                encoding="utf-8",
            )
            errs = val.validate_openai_yaml(skill_dir, "sample-skill", root)
            joined = "\n".join(errs)
            self.assertIn("25-64", joined)
            self.assertIn("$sample-skill", joined)


if __name__ == "__main__":
    unittest.main()
