#!/usr/bin/env python3
"""Static fail-closed ordering checks for the Part-18 main-branch surfaces."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
collector = (ROOT / "collector/nse_download.py").read_text(encoding="utf-8")
workflow = (ROOT / ".github/workflows/nse_collector.yml").read_text(encoding="utf-8")
prospective = (ROOT / ".github/workflows/prospective_watchlist_tracking.yml").read_text(encoding="utf-8")
register = (ROOT / "config/permissions/nse_research_permission.json").read_text(encoding="utf-8")
gate = (ROOT / "collector/permission_gate.py").read_text(encoding="utf-8")
assert '"decision": "BLOCKED"' in register or '"decision":"BLOCKED"' in register
assert "approval_verifier is None" in gate
assert collector.index("enforce_permission(") < collector.index("import requests")
assert workflow.index("Master NSE permission gate") < workflow.index("Acquire 200 NSE market sessions")
assert prospective.index("Master NSE permission gate") < prospective.index("Acquire normalized NSE history")
assert "workflow_dispatch" in workflow and "workflow_dispatch" in prospective
print("PART18_MAIN_STATIC_GATE_ORDERING=PASS")
