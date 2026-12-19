"""Regression tests for scripts/generate-site.py and scripts/check-site.py."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
GEN_SCRIPT = REPO_ROOT / "scripts" / "generate-site.py"
CHECK_SCRIPT = REPO_ROOT / "scripts" / "check-site.py"


class TestGenerateSite(unittest.TestCase):
    def test_generate_and_verify_full_static_site(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out_dir = Path(td) / "_site"
            base_url = "https://r1lyyyy.github.io/polis"
            gen = subprocess.run(
                [sys.executable, str(GEN_SCRIPT), "--out", str(out_dir), "--base-url", base_url, "--clean"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(gen.returncode, 0, gen.stderr)
            self.assertIn("43 HTML pages", gen.stdout)

            chk = subprocess.run(
                [sys.executable, str(CHECK_SCRIPT), str(out_dir), "--base-url", base_url],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(chk.returncode, 0, chk.stderr)
            self.assertIn("43 HTML pages verified", chk.stdout)


if __name__ == "__main__":
    unittest.main()
