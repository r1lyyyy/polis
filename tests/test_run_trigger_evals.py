"""Regression tests for scripts/run-trigger-evals.py and evals/triggers.json."""

from __future__ import annotations

import importlib.util
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
EVAL_SCRIPT = REPO_ROOT / "scripts" / "run-trigger-evals.py"


def _load_runner():
    spec = importlib.util.spec_from_file_location("run_trigger_evals", EVAL_SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class TestTriggerEvals(unittest.TestCase):
    def test_repo_trigger_evals_check_passes(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(EVAL_SCRIPT), "--check"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}")
        self.assertIn("29 skills", proc.stdout)

    def test_check_evals_catches_router_and_near_miss_bugs(self) -> None:
        mod = _load_runner()
        bad_data = [
            {"id": "alpha.s1", "prompt": "p1", "expected": ["polis"], "kind": "should"},
            {"id": "alpha.nm", "prompt": "p2", "expected": ["alpha"], "kind": "near-miss"},
            {"id": "none.1", "prompt": "p3", "expected": ["alpha"], "kind": "none"},
        ]
        schema_errs, catalog_errs = mod.check_evals(bad_data, {"alpha"})
        joined = "\n".join(schema_errs + catalog_errs)
        self.assertIn("do not expect 'polis'", joined)
        self.assertIn("must not expect its own skill", joined)
        self.assertIn("empty 'expected' list", joined)
        self.assertIn("needs at least 3", joined)


if __name__ == "__main__":
    unittest.main()
