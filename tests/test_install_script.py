"""Tests for scripts/install.sh idempotent instruction-file wiring."""

from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
INSTALL_SCRIPT = REPO_ROOT / "scripts" / "install.sh"


class TestInstallScript(unittest.TestCase):
    def test_creates_agents_md_and_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            target = Path(td)
            # Pre-create CLAUDE.md so script should update both CLAUDE.md and AGENTS.md
            claude_md = target / "CLAUDE.md"
            claude_md.write_text("# Existing project rules\n", encoding="utf-8")

            r1 = subprocess.run(
                ["bash", str(INSTALL_SCRIPT), "--dir", str(target), "--skip-skills"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(r1.returncode, 0, r1.stderr)
            agents_text = (target / "AGENTS.md").read_text(encoding="utf-8")
            claude_text = claude_md.read_text(encoding="utf-8")
            self.assertIn("load the `polis` skill first", agents_text)
            self.assertIn("load the `polis` skill first", claude_text)
            self.assertIn("# Existing project rules", claude_text)

            # Re-run: must not duplicate boot line
            r2 = subprocess.run(
                ["bash", str(INSTALL_SCRIPT), "--dir", str(target), "--skip-skills"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(r2.returncode, 0, r2.stderr)
            self.assertEqual((target / "AGENTS.md").read_text(encoding="utf-8").count("load the `polis` skill first"), 1)
            self.assertEqual(claude_md.read_text(encoding="utf-8").count("load the `polis` skill first"), 1)


if __name__ == "__main__":
    unittest.main()
