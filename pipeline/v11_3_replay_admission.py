"""Fail-closed admission gates for V11.3 replay; no acquisition or replay."""
from datetime import date, datetime
import re
_SHA256 = re.compile(r"^[0-9a-f]{64}$")

def _date(v, field):
    if not isinstance(v, str): raise ValueError(f"{field} must be ISO YYYY-MM-DD")
    try: d = date.fromisoformat(v)
    except ValueError as e: raise ValueError(f"{field} must be ISO YYYY-MM-DD") from e
    if d.isoformat() != v: raise ValueError(f"{field} must be canonical YYYY-MM-DD")
    return d

def _dt(v, field):
    if not isinstance(v, str): raise ValueError(f"{field} must be timezone-aware ISO-8601")
    try: d = datetime.fromisoformat(v.replace("Z", "+00:00"))
    except ValueError as e: raise ValueError(f"{field} must be timezone-aware ISO-8601") from e
    if d.tzinfo is None or d.utcoffset() is None: raise ValueError(f"{field} must include timezone offset")
    return d

def validate_session_spine(observed_sessions, official_sessions, start_date, end_date):
    start, end = _date(start_date,"start_date"), _date(end_date,"end_date")
    if start > end: raise ValueError("start_date must be <= end_date")
    obs = [_date(x,"observed_session") for x in observed_sessions]
    off = [_date(x,"official_session") for x in official_sessions]
    if len(obs) != len(set(obs)): raise ValueError("duplicate observed session dates")
    if len(off) != len(set(off)): raise ValueError("duplicate official session dates")
    expected = sorted(d for d in off if start <= d <= end)
    actual = sorted(d for d in obs if start <= d <= end)
    missing = sorted(set(expected)-set(actual)); unexpected = sorted(set(actual)-set(expected))
    outside = sorted(d for d in obs if d < start or d > end)
    if missing or unexpected or outside:
        raise ValueError(f"session spine mismatch: missing={[d.isoformat() for d in missing]}, unexpected={[d.isoformat() for d in unexpected]}, outside_window={[d.isoformat() for d in outside]}")
    if not expected: raise ValueError("official calendar has no sessions in declared window")
    return {"status":"PASS","sessions":len(expected),"start_date":expected[0].isoformat(),"end_date":expected[-1].isoformat()}

def validate_pit_identity(signal, pit_rows):
    keys=("cutoff_date","symbol","series","isin")
    if any(not signal.get(k) for k in keys): raise ValueError("signal requires cutoff_date, symbol, series and isin")
    cutoff=_date(signal["cutoff_date"],"cutoff_date"); matches=[]
    for row in pit_rows:
        if all(row.get(k)==signal[k] for k in ("symbol","series","isin")):
            start=_date(row.get("effective_from"),"effective_from")
            end=_date(row["effective_to"],"effective_to") if row.get("effective_to") else None
            if start <= cutoff and (end is None or cutoff <= end): matches.append(row)
    if len(matches)!=1: raise ValueError(f"PIT identity requires exactly one effective row; found {len(matches)}")
    row=matches[0]
    if row.get("active") is not True or row.get("eligible") is not True: raise ValueError("PIT row is not explicitly active and eligible")
    if row.get("identity_source_status")!="VERIFIED_PRIMARY": raise ValueError("PIT identity source is not VERIFIED_PRIMARY")
    if not _SHA256.fullmatch(str(row.get("source_sha256",""))): raise ValueError("PIT source_sha256 must be lowercase 64-character SHA-256")
    return {"status":"PASS","symbol":signal["symbol"],"series":signal["series"],"isin":signal["isin"],"cutoff_date":cutoff.isoformat()}

def validate_signal_lineage(signal, feature_lineage):
    if not signal.get("cutoff_date"): raise ValueError("signal cutoff_date is required")
    cutoff=_date(signal["cutoff_date"],"cutoff_date"); signal_ts=_dt(signal.get("signal_timestamp"),"signal_timestamp")
    if signal_ts.date()!=cutoff: raise ValueError("signal_timestamp date must equal cutoff_date")
    if not isinstance(feature_lineage,list) or not feature_lineage: raise ValueError("feature_lineage must be a non-empty list")
    names=[]
    for item in feature_lineage:
        name=item.get("feature_name")
        if not isinstance(name,str) or not name.strip(): raise ValueError("every feature requires feature_name")
        names.append(name)
        source_ts=_dt(item.get("max_source_timestamp"),f"{name}.max_source_timestamp")
        available=_dt(item.get("available_at"),f"{name}.available_at")
        if source_ts>signal_ts: raise ValueError(f"look-ahead: {name} source timestamp after signal")
        if available>signal_ts: raise ValueError(f"look-ahead: {name} availability after signal")
        if not _SHA256.fullmatch(str(item.get("source_sha256",""))): raise ValueError(f"{name} source_sha256 invalid")
        if not item.get("source_ref"): raise ValueError(f"{name} source_ref required")
    if len(names)!=len(set(names)): raise ValueError("duplicate feature_name lineage entries")
    return {"status":"PASS","cutoff_date":cutoff.isoformat(),"signal_timestamp":signal_ts.isoformat(),"features":len(names)}

def validate_replay_admission(admission, observed_sessions, signal_keys):
    """Validate the complete replay admission manifest before any trade simulation."""
    if not isinstance(admission, dict): raise ValueError("admission manifest must be an object")
    if admission.get("schema_version") != "1.0": raise ValueError("unsupported admission schema_version")
    if admission.get("use_authorization_status") != "VERIFIED_WRITTEN_PERMISSION":
        raise ValueError("written permission for this exact research/simulation use is not verified")
    permission=admission.get("permission_evidence")
    if not isinstance(permission,dict):
        raise ValueError("permission_evidence is required; a status string alone is not evidence")
    if permission.get("verification_status") != "VERIFIED_PRIMARY_DOCUMENT":
        raise ValueError("permission document is not independently verified")
    if permission.get("scope") != "SPECULATIVE_RESEARCH_SIMULATION":
        raise ValueError("permission scope does not explicitly cover speculative research/simulation")
    if not permission.get("issuer") or not permission.get("document_ref") or not _SHA256.fullmatch(str(permission.get("document_sha256",""))):
        raise ValueError("permission evidence requires issuer, document_ref and document SHA-256")
    permission_start=_date(permission.get("valid_from"),"permission.valid_from")
    permission_end=_date(permission.get("valid_to"),"permission.valid_to")
    if permission_start > permission_end:
        raise ValueError("permission validity window is inverted")
    receipt=admission.get("official_calendar_receipt")
    if not isinstance(receipt,dict) or receipt.get("verification_status") != "VERIFIED_PRIMARY_BYTES":
        raise ValueError("official calendar must have independently verified primary bytes")
    if not receipt.get("source_ref") or not receipt.get("source_url") or not _SHA256.fullmatch(str(receipt.get("source_sha256",""))):
        raise ValueError("official calendar receipt requires source_ref, source_url and SHA-256")
    if receipt.get("byte_count",0) <= 0:
        raise ValueError("official calendar receipt requires positive byte_count")
    window=admission.get("date_window")
    if not isinstance(window,dict): raise ValueError("date_window is required")
    window_start=_date(window.get("start_date"),"date_window.start_date")
    window_end=_date(window.get("end_date"),"date_window.end_date")
    if permission_start > window_start or permission_end < window_end:
        raise ValueError("written permission validity does not cover the complete replay date window")
    session_result=validate_session_spine(observed_sessions, admission.get("official_sessions",[]),
                                          window.get("start_date"), window.get("end_date"))
    session_dates=set(admission.get("official_sessions",[]))
    records=admission.get("signals")
    if not isinstance(records,list) or not records: raise ValueError("admission signals must be a non-empty list")
    indexed={}
    for rec in records:
        if not isinstance(rec,dict): raise ValueError("each admission signal must be an object")
        sig=rec.get("signal")
        if not isinstance(sig,dict): raise ValueError("each admission record requires signal object")
        key=(str(sig.get("cutoff_date","")),str(sig.get("symbol","")),str(sig.get("series","")),str(sig.get("isin","")))
        _date(key[0],"signal.cutoff_date")
        if any(not part for part in key[1:]):
            raise ValueError("signal identity key requires non-empty symbol, series and isin")
        cutoff_day=_date(key[0],"signal.cutoff_date")
        if cutoff_day < window_start or cutoff_day > window_end:
            raise ValueError(f"signal cutoff is outside the declared replay date window: {key[0]}")
        if key[0] not in session_dates:
            raise ValueError(f"signal cutoff is not an official session: {key[0]}")
        if key in indexed: raise ValueError(f"duplicate admission signal: {key}")
        indexed[key]=rec
    expected=set()
    for item in signal_keys:
        if not isinstance(item,(tuple,list)) or len(item)!=4:
            raise ValueError("signal_keys must contain (cutoff_date, symbol, series, isin) tuples")
        key=tuple(str(x) for x in item)
        _date(key[0],"expected signal cutoff_date")
        if any(not x for x in key[1:]):
            raise ValueError("expected signal identity requires non-empty symbol, series and isin")
        if key in expected:
            raise ValueError(f"duplicate expected signal identity: {key}")
        expected.add(key)
    if set(indexed)!=expected:
        raise ValueError(f"admission signal-key mismatch: missing={sorted(expected-set(indexed))}, extra={sorted(set(indexed)-expected)}")
    for key,rec in indexed.items():
        sig=rec["signal"]
        validate_pit_identity(sig,rec.get("pit_rows",[]))
        validate_signal_lineage(sig,rec.get("feature_lineage",[]))
    return {"status":"PASS","sessions":session_result["sessions"],"signals":len(indexed),
            "authorization":"VERIFIED_WRITTEN_PERMISSION"}

