"""Tests for atomic persistence, recovery, daily tick planning, cheats, seat math, and fiscal math."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SIM_CLI = REPO_ROOT / "scripts" / "sim_cli.py"
STORE_SCRIPT = REPO_ROOT / "skills" / "runtime" / "sim-state-persistence" / "scripts" / "sim_store.py"
TICK_SCRIPT = REPO_ROOT / "skills" / "runtime" / "sim-time-tick" / "scripts" / "tick_planner.py"
CHEAT_SCRIPT = REPO_ROOT / "skills" / "runtime" / "sim-cheats-sandbox" / "scripts" / "cheat_audit.py"
SEAT_SCRIPT = REPO_ROOT / "skills" / "engines" / "elections-campaigns" / "scripts" / "seat_allocator.py"
FISCAL_SCRIPT = REPO_ROOT / "skills" / "engines" / "economy-finance" / "scripts" / "fiscal_check.py"


class TestSimRuntimeAndMath(unittest.TestCase):
    def test_atomic_save_backup_corruption_recovery_and_restore(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            sim = Path(td) / "simulation"
            r = subprocess.run(
                [
                    sys.executable,
                    str(STORE_SCRIPT),
                    "init",
                    str(sim),
                    "--campaign-id",
                    "test-save",
                    "--name",
                    "Save Recovery Test",
                    "--country",
                    "TEMPLATE",
                    "--start-date",
                    "2026-01-01",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(r.returncode, 0, r.stderr)

            # Create named backup at tick 0
            b = subprocess.run([sys.executable, str(STORE_SCRIPT), "backup", str(sim), "--slot", "day0"], capture_output=True, text=True)
            self.assertEqual(b.returncode, 0, b.stderr)

            # Mutate via atomic save (creates .bak)
            world_p = sim / "WORLD_STATE.json"
            data = json.loads(world_p.read_text(encoding="utf-8"))
            data["tick_day"] = 5
            data["current_date"] = "2026-01-06"
            s = subprocess.run(
                [sys.executable, str(STORE_SCRIPT), "save-json", str(world_p), "--data", json.dumps(data)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(s.returncode, 0, s.stderr)
            self.assertTrue(world_p.with_name("WORLD_STATE.json.bak").is_file())

            # Corrupt primary file and prove automatic .bak fallback works
            world_p.write_text('{"schema_version": 1, "broken', encoding="utf-8")
            rec = subprocess.run([sys.executable, str(STORE_SCRIPT), "load-json", str(world_p)], capture_output=True, text=True)
            self.assertEqual(rec.returncode, 0, rec.stderr)
            loaded = json.loads(rec.stdout)
            self.assertTrue(loaded["used_backup"])
            self.assertEqual(loaded["data"]["tick_day"], 0)

            # Restore named slot cleanly
            res = subprocess.run([sys.executable, str(STORE_SCRIPT), "restore", str(sim), "--slot", "day0"], capture_output=True, text=True)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertEqual(json.loads(world_p.read_text(encoding="utf-8"))["current_date"], "2026-01-01")

    def test_tick_planner_leap_year_interrupt_and_pause_guard(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            sim = Path(td) / "simulation"
            subprocess.run(
                [
                    sys.executable,
                    str(STORE_SCRIPT),
                    "init",
                    str(sim),
                    "--campaign-id",
                    "leap-test",
                    "--name",
                    "Leap Year Test",
                    "--country",
                    "TEMPLATE",
                    "--start-date",
                    "2028-02-27",
                ],
                check=True,
                capture_output=True,
            )
            world_p = sim / "WORLD_STATE.json"
            world = json.loads(world_p.read_text(encoding="utf-8"))
            world["scheduled_deadlines"].append(
                {
                    "id": "dl_leap_vote",
                    "date": "2028-02-29",
                    "engine": "domestic-politics",
                    "title": "Leap Day Confidence Vote",
                    "interrupt_skip": True,
                    "status": "pending",
                }
            )
            world_p.write_text(json.dumps(world, indent=2), encoding="utf-8")

            # Requesting 10 days must stop early on leap day 2028-02-29
            plan_r = subprocess.run(
                [sys.executable, str(TICK_SCRIPT), "plan", str(sim), "--days", "10", "--json"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(plan_r.returncode, 0, plan_r.stderr)
            plan = json.loads(plan_r.stdout)
            self.assertTrue(plan["stopped_early"])
            self.assertEqual(plan["effective_target_date"], "2028-02-29")
            self.assertEqual(plan["effective_days"], 2)

            # Pause guard refuses advance without --unpause
            world["paused"] = True
            world_p.write_text(json.dumps(world, indent=2), encoding="utf-8")
            paused_r = subprocess.run(
                [sys.executable, str(TICK_SCRIPT), "advance", str(sim), "--days", "2"],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(paused_r.returncode, 0)

            # Unpause and advance to leap day cleanly
            adv_r = subprocess.run(
                [sys.executable, str(TICK_SCRIPT), "advance", str(sim), "--days", "10", "--unpause", "--json"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(adv_r.returncode, 0, adv_r.stderr)
            adv = json.loads(adv_r.stdout)
            self.assertEqual(adv["effective_target_date"], "2028-02-29")
            self.assertEqual(adv["new_tick_day"], 2)

            # Backwards skip must fail
            back_r = subprocess.run(
                [sys.executable, str(TICK_SCRIPT), "plan", str(sim), "--to-date", "2028-02-25"],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(back_r.returncode, 0)

    def test_cheat_permissions_audit_log_and_undo_rollback(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            sim = Path(td) / "simulation"
            subprocess.run(
                [
                    sys.executable,
                    str(STORE_SCRIPT),
                    "init",
                    str(sim),
                    "--campaign-id",
                    "cheat-test",
                    "--name",
                    "Cheat Test",
                    "--country",
                    "TEMPLATE",
                    "--start-date",
                    "2026-01-01",
                ],
                check=True,
                capture_output=True,
            )

            # Disabled by default -> apply-set must fail
            blocked = subprocess.run(
                [
                    sys.executable,
                    str(CHEAT_SCRIPT),
                    "apply-set",
                    str(sim),
                    "--file",
                    "WORLD_STATE.json",
                    "--path",
                    "global_indicators.oil_usd_per_barrel",
                    "--value",
                    "120.0",
                    "--command",
                    "set oil 120",
                ],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(blocked.returncode, 0)

            # Enable notified mode, apply cheat, verify log, undo cleanly
            subprocess.run([sys.executable, str(CHEAT_SCRIPT), "set-mode", str(sim), "enabled_notified"], check=True, capture_output=True)
            applied = subprocess.run(
                [
                    sys.executable,
                    str(CHEAT_SCRIPT),
                    "apply-set",
                    str(sim),
                    "--file",
                    "WORLD_STATE.json",
                    "--path",
                    "global_indicators.oil_usd_per_barrel",
                    "--value",
                    "120.0",
                    "--command",
                    "set oil 120",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(applied.returncode, 0, applied.stderr)
            self.assertEqual(json.loads((sim / "WORLD_STATE.json").read_text())["global_indicators"]["oil_usd_per_barrel"], 120.0)

            undone = subprocess.run(
                [sys.executable, str(CHEAT_SCRIPT), "undo", str(sim), "--cheat-id", "last"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(undone.returncode, 0, undone.stderr)
            self.assertEqual(json.loads((sim / "WORLD_STATE.json").read_text())["global_indicators"]["oil_usd_per_barrel"], 75.0)
            audit = json.loads((sim / "cheats" / "AUDIT_LOG.json").read_text())
            self.assertEqual(len(audit["entries"]), 1)
            self.assertTrue(audit["entries"][0]["reverted"])

    def test_seat_allocator_conservation_and_fiscal_check(self) -> None:
        for system in ("pr_dhondt", "pr_sainte_lague", "mmp", "fptp", "irv_rcv", "two_round"):
            res = subprocess.run(
                [
                    sys.executable,
                    str(SEAT_SCRIPT),
                    "--system",
                    system,
                    "--seats",
                    "180",
                    "--threshold",
                    "5.0",
                    "--votes",
                    '{"A": 38.5, "B": 29.0, "C": 16.5, "D": 11.0, "E": 5.0}',
                    "--json",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            out = json.loads(res.stdout)
            self.assertEqual(out["total_allocated"], 180)
            self.assertEqual(sum(out["seats_by_party"].values()), 180)

        uk_crisis_country = REPO_ROOT / "scenarios" / "04-pm-economic-crisis" / "simulation" / "countries" / "UK.json"
        f_res = subprocess.run(
            [sys.executable, str(FISCAL_SCRIPT), str(uk_crisis_country), "--expenditure-delta", "40", "--json"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(f_res.returncode, 0, f_res.stderr)
        fout = json.loads(f_res.stdout)
        self.assertIn(fout["fiscal_stress_level"], {"elevated", "critical"})
        self.assertGreater(fout["deficit_pct_gdp"], 5.0)


if __name__ == "__main__":
    unittest.main()
