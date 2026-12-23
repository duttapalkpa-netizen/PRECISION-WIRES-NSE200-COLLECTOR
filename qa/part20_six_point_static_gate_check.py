#!/usr/bin/env python3
"""Static six-point fail-closed permission-gate checker; offline only."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests" / "fixtures" / "permission_gate"

workflows = {
    "EP1_main_collector_workflow": FIX / "workflows/main_nse_collector.yml",
    "EP2_main_prospective_workflow": FIX / "workflows/main_prospective_watchlist_tracking.yml",
    "EP3_audit_prospective_workflow": FIX / "workflows/audit_prospective_watchlist_tracking.yml",
    "EP4_backfill_workflow": FIX / "workflows/backfill_nse_57.yml",
}
acquisition_markers = {
    "EP1_main_collector_workflow": "Acquire 200 NSE market sessions",
    "EP2_main_prospective_workflow": "Acquire normalized NSE history",
    "EP3_audit_prospective_workflow": "Acquire normalized NSE history",
    "EP4_backfill_workflow": "Collect and verify official NSE files",
}
for point, path in workflows.items():
    text = path.read_text(encoding="utf-8")
    assert "Master NSE permission gate" in text, point
    assert text.index("Master NSE permission gate") < text.index(acquisition_markers[point]), point

main_collector = (ROOT / "collector/nse_download.py").read_text(encoding="utf-8")
backfill_collector = (FIX / "collectors/nse_backfill_57.py").read_text(encoding="utf-8")
for point, source in (("EP5_main_direct_collector", main_collector),
                      ("EP6_backfill_direct_collector", backfill_collector)):
    gate = source.index("enforce_permission(")
    assert gate < source.index("import requests"), point
    assert gate < source.index("out.mkdir"), point
    assert gate < source.index("requests.Session"), point

register = (ROOT / "config/permissions/nse_research_permission.json").read_text(encoding="utf-8")
evaluator = (ROOT / "collector/permission_gate.py").read_text(encoding="utf-8")
assert '"decision": "BLOCKED"' in register or '"decision":"BLOCKED"' in register
assert "approval_verifier is None" in evaluator
print("PART20_SIX_POINT_STATIC_GATE_CHECK=PASS")
