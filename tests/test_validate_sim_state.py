"""Regression tests proving check_sim_state.py detects every major state contradiction."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CHECK_SCRIPT = REPO_ROOT / "skills" / "runtime" / "sim-consistency-qa" / "scripts" / "check_sim_state.py"
CLEAN_FIXTURE = REPO_ROOT / "scenarios" / "05-president-international-conflict" / "simulation"


class TestValidateSimState(unittest.TestCase):
    def _clone_fixture(self, td: str) -> Path:
        dest = Path(td) / "simulation"
        shutil.copytree(CLEAN_FIXTURE, dest)
        return dest

    def _run_checker(self, sim: Path) -> dict:
        proc = subprocess.run(
            [sys.executable, str(CHECK_SCRIPT), str(sim), "--json"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertIn(proc.returncode, (0, 1), proc.stderr)
        return json.loads(proc.stdout)

    def test_clean_fixture_has_zero_issues(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            sim = self._clone_fixture(td)
            report = self._run_checker(sim)
            self.assertEqual(report["error_count"], 0)
            self.assertEqual(report["warning_count"], 0)

    def test_catches_broken_seats_dead_minister_desync_territory_and_orphan_facts(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            sim = self._clone_fixture(td)

            # 1. Break legislature seat sum + duplicate cabinet portfolio + economic desync
            mon_p = sim / "countries" / "MONTALVO.json"
            mon = json.loads(mon_p.read_text(encoding="utf-8"))
            mon["legislature"]["seats_by_party"]["party_civic_democrats"] += 7  # breaks total_seats=180
            mon["executive"]["cabinet"].append(mon["executive"]["cabinet"][0])  # duplicate portfolio
            mon["economy"]["inflation_pct"] = 99.0  # desyncs from WORLD_STATE.json
            mon_p.write_text(json.dumps(mon, indent=2), encoding="utf-8")

            # 2. Mark Prime Minister deceased while still in office
            pm_p = sim / "characters" / "char_ines_delgado.json"
            pm = json.loads(pm_p.read_text(encoding="utf-8"))
            pm["alive"] = False
            pm_p.write_text(json.dumps(pm, indent=2), encoding="utf-8")

            # 3. Break territorial control sum + self bilateral relation + future divergence date
            world_p = sim / "WORLD_STATE.json"
            world = json.loads(world_p.read_text(encoding="utf-8"))
            world["active_conflicts"][0]["territorial_control"] = {"MONTALVO": 60, "CALDERA": 60}
            world["bilateral_relations"].append({"country_a": "MONTALVO", "country_b": "MONTALVO", "trust": 0, "hostility": 0, "status": "neutral"})
            world["divergence_log"].append({"date": "2099-01-01", "summary": "Future leak", "classification": "divergent_sim"})
            world_p.write_text(json.dumps(world, indent=2), encoding="utf-8")

            # 4. Orphan fact_id in player_known_ids
            kl_p = sim / "intelligence" / "KNOWLEDGE_LAYERS.json"
            kl = json.loads(kl_p.read_text(encoding="utf-8"))
            kl["player_known_ids"].append("fact_does_not_exist")
            kl_p.write_text(json.dumps(kl, indent=2), encoding="utf-8")

            # 5. Unknown outlet_id + future story date
            media_p = sim / "media" / "MEDIA_ECOSYSTEM.json"
            media = json.loads(media_p.read_text(encoding="utf-8"))
            media["active_stories"].append(
                {
                    "story_id": "st_bad",
                    "date": "2099-05-01",
                    "outlet_id": "out_nonexistent",
                    "headline": "Bad story",
                    "epistemic_accuracy": "verified_fact",
                    "underlying_event_id": None,
                    "public_impact": 10,
                }
            )
            media_p.write_text(json.dumps(media, indent=2), encoding="utf-8")

            report = self._run_checker(sim)
            msgs = "\n".join(e["message"] for e in report["errors"])
            self.assertGreaterEqual(report["error_count"], 8)
            self.assertIn("seats_by_party sums", msgs)
            self.assertIn("Duplicate cabinet portfolio", msgs)
            self.assertIn("diverges from WORLD_STATE", msgs)
            self.assertIn("Deceased character", msgs)
            self.assertIn("territorial_control sums", msgs)
            self.assertIn("Self bilateral relation", msgs)
            self.assertIn("divergence_log entry dated", msgs)
            self.assertIn("unknown fact_id", msgs)
            self.assertIn("unknown outlet_id", msgs)


if __name__ == "__main__":
    unittest.main()
