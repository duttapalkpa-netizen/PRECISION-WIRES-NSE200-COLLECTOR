#!/usr/bin/env python3
"""Research-only gate: official NSE CM circular evidence and raw security-EOD hash are separate gates."""
from __future__ import annotations
import argparse, json
from pathlib import Path
from urllib.parse import urlparse

REQUIRED = {
    "2026-02-01": {"circular_ref":"NSE/CMTR/72349","circular_date":"2026-01-16"},
    "2026-11-08": {"circular_ref":"NSE/CMTR/76941","circular_date":"2026-10-19"},
}
OFFICIAL_HOSTS={"nsearchives.nseindia.com","archives.nseindia.com","www.nseindia.com"}

def audit(registry: dict) -> dict:
    errors=[]
    if registry.get("calendar_scope")!="CAPITAL_MARKET_EQUITY":
        errors.append("calendar_scope must be CAPITAL_MARKET_EQUITY; index observation calendars are insufficient")
    if registry.get("source_type")!="OFFICIAL_NSE_CIRCULAR_REGISTER":
        errors.append("source_type must be OFFICIAL_NSE_CIRCULAR_REGISTER")
    sessions=registry.get("special_sessions")
    if not isinstance(sessions,list):
        sessions=[]; errors.append("special_sessions must be a list")
    by_date={}
    for row in sessions:
        d=row.get("date")
        if d in by_date: errors.append(f"duplicate special-session record: {d}")
        by_date[d]=row
        host=urlparse(row.get("source_url","")).hostname or ""
        if host not in OFFICIAL_HOSTS: errors.append(f"{d}: source URL is not an official NSE host")
        if row.get("segment")!="CAPITAL MARKET SEGMENT": errors.append(f"{d}: evidence is not for Capital Market Segment")
        if row.get("session_type")!="SPECIAL_LIVE_TRADING_SESSION": errors.append(f"{d}: special live trading session type missing")
        if row.get("evidence_status")!="CIRCULAR_VERIFIED": errors.append(f"{d}: circular verification status missing")
    for d, expected in REQUIRED.items():
        row=by_date.get(d)
        if not row:
            errors.append(f"missing official special-session evidence for {d}")
            continue
        for key,val in expected.items():
            if row.get(key)!=val: errors.append(f"{d}: {key} mismatch")
    raw=registry.get("security_eod_raw_files",{})
    for d in REQUIRED:
        if raw.get(d,{}).get("status")!="PRESENT_HASH_VERIFIED":
            errors.append(f"{d}: security EOD raw bytes are not hash-verified")
    return {
        "status":"PASS" if not errors else "FAIL",
        "calendar_scope":registry.get("calendar_scope"),
        "official_special_sessions_verified":sum(1 for d in REQUIRED if d in by_date and by_date[d].get("evidence_status")=="CIRCULAR_VERIFIED"),
        "security_eod_raw_files_hash_verified":sum(1 for d in REQUIRED if raw.get(d,{}).get("status")=="PRESENT_HASH_VERIFIED"),
        "errors":errors,
        "policy":"NIFTY index observation calendar cannot alone establish security-level EOD coverage. Official NSE circular evidence and exact raw security EOD bytes with hash are separate mandatory gates."
    }

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--registry",required=True); p.add_argument("--output",required=True); a=p.parse_args()
    result=audit(json.loads(Path(a.registry).read_text(encoding="utf-8")))
    Path(a.output).write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2))
    if result["status"]!="PASS": raise SystemExit(1)
if __name__=="__main__": main()
