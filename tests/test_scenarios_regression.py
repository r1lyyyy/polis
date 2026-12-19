"""End-to-end regression suite across all 10 Polis example simulation scenarios."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SIM_CLI = REPO_ROOT / "scripts" / "sim_cli.py"
SCENARIOS_DIR = REPO_ROOT / "scenarios"

EXPECTED_SCENARIOS = [
    "01-citizen-democracy",
    "02-journalist-scandal",
    "03-politician-parliament",
    "04-pm-economic-crisis",
    "05-president-international-conflict",
    "06-military-officer-civil-war",
    "07-diplomat-treaty-negotiation",
    "08-historical-alternate-history",
    "09-future-political-scenario",
    "10-multi-year-stability-run",
]


class TestTenScenariosRegression(unittest.TestCase):
    def test_all_ten_scenarios_exist_and_pass_strict_state_and_slop_qa(self) -> None:
        for slug in EXPECTED_SCENARIOS:
            with self.subTest(scenario=slug):
                sdir = SCENARIOS_DIR / slug
                sim = sdir / "simulation"
                self.assertTrue((sdir / "SCENARIO.md").is_file(), f"Missing SCENARIO.md for {slug}")
                self.assertTrue((sim / "WORLD_STATE.json").is_file(), f"Missing WORLD_STATE.json for {slug}")

                # Strict state invariant check
                val = subprocess.run(
                    [sys.executable, str(SIM_CLI), "validate", str(sim), "--strict"],
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(val.returncode, 0, msg=f"{slug} state check failed:\n{val.stdout}\n{val.stderr}")

                # Strict Anti-AI-Slop check
                slop = subprocess.run(
                    [sys.executable, str(SIM_CLI), "slop-check", "--sim-dir", str(sim), "--strict", "--allow", "Reform UK"],
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(slop.returncode, 0, msg=f"{slug} anti-slop check failed:\n{slop.stdout}\n{slop.stderr}")

                # Status CLI check
                st = subprocess.run(
                    [sys.executable, str(SIM_CLI), "status", str(sim)],
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(st.returncode, 0, msg=f"{slug} status failed:\n{st.stderr}")

    def test_scenario_01_citizen_epistemic_isolation(self) -> None:
        kl = json.loads((SCENARIOS_DIR / "01-citizen-democracy" / "simulation" / "intelligence" / "KNOWLEDGE_LAYERS.json").read_text())
        self.assertIn("fact_rail_public", kl["player_known_ids"])
        self.assertNotIn("fact_treasury_cap", kl["player_known_ids"])

    def test_scenario_02_journalist_hidden_kickback_separation(self) -> None:
        kl = json.loads((SCENARIOS_DIR / "02-journalist-scandal" / "simulation" / "intelligence" / "KNOWLEDGE_LAYERS.json").read_text())
        self.assertIn("fact_pier_public", kl["player_known_ids"])
        self.assertNotIn("fact_kickback_secret", kl["player_known_ids"])

    def test_scenario_08_weimar_historical_accuracy_and_era_media(self) -> None:
        sim = SCENARIOS_DIR / "08-historical-alternate-history" / "simulation"
        deu = json.loads((sim / "countries" / "DEU_WEIMAR.json").read_text())
        media = json.loads((sim / "media" / "MEDIA_ECOSYSTEM.json").read_text())
        self.assertEqual(deu["legislature"]["total_seats"], 491)
        self.assertEqual(deu["legislature"]["seats_by_party"]["party_spd"], 153)
        self.assertEqual(deu["legislature"]["seats_by_party"]["party_nsdap"], 12)
        self.assertEqual(media["platforms"], [])  # No social media platforms in 1929!

    def test_scenario_09_future_explicit_projection_tagging(self) -> None:
        sim = SCENARIOS_DIR / "09-future-political-scenario" / "simulation"
        world = json.loads((sim / "WORLD_STATE.json").read_text())
        sources = json.loads((sim / "research" / "SOURCES.json").read_text())
        self.assertEqual(world["scenario_type"], "future")
        self.assertEqual(world["divergence_log"][0]["classification"], "future_projection")
        self.assertEqual(sources["sources"][0]["confidence"], "projection")

    def test_scenario_10_three_year_stability_and_multi_tick_advance(self) -> None:
        src_sim = SCENARIOS_DIR / "10-multi-year-stability-run" / "simulation"
        world = json.loads((src_sim / "WORLD_STATE.json").read_text())
        self.assertEqual(world["tick_day"], 1095)
        audit = json.loads((src_sim / "cheats" / "AUDIT_LOG.json").read_text())
        self.assertEqual(len(audit["entries"]), 1)
        self.assertTrue(audit["entries"][0]["reverted"])

        # Clone into temp folder and advance 45 days (must stop early at 2029-02-20 budget deadline)
        with tempfile.TemporaryDirectory() as td:
            sim = Path(td) / "simulation"
            shutil.copytree(src_sim, sim)
            adv = subprocess.run(
                [sys.executable, str(SIM_CLI), "advance-tick", str(sim), "--days", "45", "--json"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(adv.returncode, 0, adv.stderr)
            out = json.loads(adv.stdout)
            self.assertTrue(out["stopped_early"])
            self.assertEqual(out["effective_target_date"], "2029-02-20")
            self.assertEqual(out["new_tick_day"], 1095 + 37)

            # Must remain strictly valid after multi-week advance
            val = subprocess.run([sys.executable, str(SIM_CLI), "validate", str(sim), "--strict"], capture_output=True, text=True)
            self.assertEqual(val.returncode, 0, val.stdout + val.stderr)


if __name__ == "__main__":
    unittest.main()
