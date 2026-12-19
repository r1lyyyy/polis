"""Tests for skills/runtime/sim-anti-slop/scripts/check_slop.py and researched databases."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SLOP_SCRIPT = REPO_ROOT / "skills" / "runtime" / "sim-anti-slop" / "scripts" / "check_slop.py"
NAMES_DB = REPO_ROOT / "skills" / "runtime" / "sim-anti-slop" / "assets" / "banned-names.json"
PHRASES_DB = REPO_ROOT / "skills" / "runtime" / "sim-anti-slop" / "assets" / "banned-phrases.json"


class TestAntiSlop(unittest.TestCase):
    def test_databases_have_complete_research_metadata(self) -> None:
        required = {"entry", "category", "reason", "source", "severity", "policy", "exceptions"}
        for db_path in (NAMES_DB, PHRASES_DB):
            data = json.loads(db_path.read_text(encoding="utf-8"))
            self.assertGreaterEqual(len(data["entries"]), 30)
            for item in data["entries"]:
                self.assertTrue(required <= item.keys(), f"Missing keys in {db_path.name}: {item}")
                self.assertIn(item["severity"], {"high", "medium", "low"})
                self.assertIn(item["policy"], {"prohibited", "discouraged"})
                self.assertIsInstance(item["exceptions"], list)

    def test_catches_ai_names_phrases_and_structural_slop(self) -> None:
        sloppy = (
            "Elias Thorne from the New Dawn Party met Elara Vance of Apex Consortium at The Daily Sentinel. "
            "The announcement sparks outrage across the shifting landscape, marking a pivotal moment for Valoria. "
            "It wasn't just a budget vote — it was a reckoning. Her knuckles turned white in a beat of silence."
        )
        proc = subprocess.run(
            [sys.executable, str(SLOP_SCRIPT), "--text", sloppy, "--json"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 1)
        out = json.loads(proc.stdout)
        self.assertFalse(out["passed"])
        self.assertGreaterEqual(out["prohibited_count"], 8)
        categories = {f["category"] for f in out["findings"]}
        self.assertIn("character_first_name", categories)
        self.assertIn("surname", categories)
        self.assertIn("political_party_name", categories)
        self.assertIn("media_outlet_name", categories)
        self.assertIn("news_headline_cliche", categories)
        self.assertIn("dialogue_and_body_tic", categories)
        self.assertIn("negative_parallelism", categories)
        self.assertIn("tailing_significance_clause", categories)

    def test_grounded_prose_and_historical_exceptions_pass(self) -> None:
        grounded = (
            "Secretary of State Cyrus Vance met British officials in London on 14 June 1978 to review "
            "NATO air-defense commitments. Treasury officials cut rail subsidies by £1.2bn after "
            "three northern backbenchers abstained in committee."
        )
        proc = subprocess.run(
            [sys.executable, str(SLOP_SCRIPT), "--text", grounded, "--allow", "Cyrus Vance", "--strict", "--json"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout)
        out = json.loads(proc.stdout)
        self.assertTrue(out["passed"])
        self.assertEqual(out["prohibited_count"], 0)
        self.assertEqual(out["discouraged_count"], 0)


if __name__ == "__main__":
    unittest.main()
