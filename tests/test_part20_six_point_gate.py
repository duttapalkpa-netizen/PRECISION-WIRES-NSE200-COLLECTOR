import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests" / "fixtures" / "permission_gate"

class SixPointPermissionGateTests(unittest.TestCase):
    def test_all_four_workflow_fixtures_have_gate_before_acquisition(self):
        checks = {
            "main_nse_collector.yml": ("Master NSE permission gate", "Acquire 200 NSE market sessions"),
            "main_prospective_watchlist_tracking.yml": ("Master NSE permission gate", "Acquire normalized NSE history"),
            "audit_prospective_watchlist_tracking.yml": ("Master NSE permission gate", "Acquire normalized NSE history"),
            "backfill_nse_57.yml": ("Master NSE permission gate", "Collect and verify official NSE files"),
        }
        for name, (gate, acquisition) in checks.items():
            text = (FIX / "workflows" / name).read_text(encoding="utf-8")
            self.assertIn(gate, text, name)
            self.assertIn(acquisition, text, name)
            self.assertLess(text.index(gate), text.index(acquisition), name)

    def test_all_four_workflow_refs_are_explicit_and_distinct(self):
        main = (FIX / "workflows" / "main_prospective_watchlist_tracking.yml").read_text(encoding="utf-8")
        audit = (FIX / "workflows" / "audit_prospective_watchlist_tracking.yml").read_text(encoding="utf-8")
        backfill = (FIX / "workflows" / "backfill_nse_57.yml").read_text(encoding="utf-8")
        self.assertIn("--entrypoint workflow:prospective_watchlist_tracking.yml@main", main)
        self.assertIn("--checkout-ref refs/heads/audit/prospective-selector-tracking", main)
        self.assertIn("--entrypoint workflow:prospective_watchlist_tracking.yml@audit", audit)
        self.assertIn("--checkout-ref refs/heads/audit/prospective-selector-tracking", audit)
        self.assertIn("--entrypoint workflow:nse_57_backfill.yml@research", backfill)
        self.assertIn("--checkout-ref refs/heads/research/nse-57-session-backfill", backfill)

    def test_push_triggers_do_not_target_isolated_part20_branch(self):
        nse = (FIX / "workflows" / "main_nse_collector.yml").read_text(encoding="utf-8")
        main_prospective = (FIX / "workflows" / "main_prospective_watchlist_tracking.yml").read_text(encoding="utf-8")
        audit = (FIX / "workflows" / "audit_prospective_watchlist_tracking.yml").read_text(encoding="utf-8")
        backfill = (FIX / "workflows" / "backfill_nse_57.yml").read_text(encoding="utf-8")
        self.assertIn("branches: [main]", nse)
        self.assertIn("branches: [audit/prospective-selector-tracking]", main_prospective)
        self.assertNotIn("\n  push:", audit)
        self.assertNotIn("\n  push:", backfill)

    def test_both_direct_collectors_guard_before_requests_and_output_setup(self):
        main = (ROOT / "collector" / "nse_download.py").read_text(encoding="utf-8")
        backfill = (FIX / "collectors" / "nse_backfill_57.py").read_text(encoding="utf-8")
        for name, source in (("main", main), ("backfill", backfill)):
            self.assertLess(source.index("enforce_permission("), source.index("import requests"), name)
            self.assertLess(source.index("enforce_permission("), source.index("out.mkdir"), name)
            self.assertLess(source.index("enforce_permission("), source.index("requests.Session"), name)

    def test_backfill_direct_invocation_denies_before_network_import_or_raw_write(self):
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            collector = base / "collector"
            config = base / "config" / "permissions"
            collector.mkdir(parents=True)
            config.mkdir(parents=True)
            shutil.copy2(FIX / "collectors" / "nse_backfill_57.py", collector / "nse_backfill_57.py")
            shutil.copy2(ROOT / "collector" / "permission_gate.py", collector / "permission_gate.py")
            shutil.copy2(ROOT / "config" / "permissions" / "nse_research_permission.json",
                         config / "nse_research_permission.json")
            out = base / "raw-output"
            # If the collector tries to import requests before the permission decision,
            # the import hook fails the process. A default-DENY run must exit 77 first.
            (base / "sitecustomize.py").write_text(
                "import sys\n"
                "class BlockRequests:\n"
                " def find_spec(self, fullname, path=None, target=None):\n"
                "  if fullname == 'requests' or fullname.startswith('requests.'):\n"
                "   raise RuntimeError('requests import attempted before permission denial')\n"
                "sys.meta_path.insert(0, BlockRequests())\n", encoding="utf-8")
            env = dict(os.environ)
            env["PYTHONPATH"] = str(base)
            p = subprocess.run(
                [sys.executable, str(collector / "nse_backfill_57.py"),
                 "--before", "2026-01-28", "--sessions", "1", "--out", str(out)],
                cwd=base, env=env, capture_output=True, text=True, timeout=10)
            self.assertEqual(p.returncode, 77, (p.stdout, p.stderr))
            self.assertIn('"decision": "DENY"', p.stdout + p.stderr)
            self.assertFalse(out.exists(), "raw output directory must not be created on DENY")

    def test_default_register_is_blocked(self):
        import json
        record = json.loads((ROOT / "config" / "permissions" / "nse_research_permission.json").read_text())
        self.assertEqual(record["decision"], "BLOCKED")

if __name__ == "__main__":
    unittest.main(verbosity=2)
