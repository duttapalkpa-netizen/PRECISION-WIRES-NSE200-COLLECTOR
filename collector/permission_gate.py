#!/usr/bin/env python3
"""Shared fail-closed NSE research permission gate. Standard-library only."""
from __future__ import annotations
import argparse, hashlib, json, os, re, sys, tempfile
from datetime import datetime, timezone
from pathlib import Path

REGISTER = Path(__file__).resolve().parents[1] / "config" / "permissions" / "nse_research_permission.json"
SCHEMA_VERSION = 1
HEX64 = re.compile(r"^[0-9a-f]{64}$")

def _utc(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("invalid_timestamp")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError("timezone_required")
    return parsed.astimezone(timezone.utc)

def canonical_record_hash(data):
    copy = json.loads(json.dumps(data))
    copy.setdefault("record_integrity", {})["sha256"] = None
    raw = json.dumps(copy, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()

def _deny(reason, request, data=None):
    data = data if isinstance(data, dict) else {}
    integrity = data.get("record_integrity") or {}
    return {"decision":"DENY","reason_code":reason,
        "permission_record_id":data.get("permission_record_id"),
        "schema_version":data.get("schema_version"),"record_sha256":integrity.get("sha256"),
        "requested_scope":request,"evaluated_at_utc":datetime.now(timezone.utc).isoformat(),
        "evaluator":"collector.permission_gate/1"}

def evaluate_permission(register_path, request, now=None, approval_verifier=None):
    """Fail closed. Production has no caller-supplied verifier; tests inject an isolated verifier."""
    if not isinstance(request,dict) or any(not request.get(k) for k in
        ("actor","operation","datasets","purpose","retrieval_mode","workflow_ref","checkout_ref","entrypoint")):
        return _deny("EVALUATOR_UNAVAILABLE",request if isinstance(request,dict) else {})
    try:
        path=Path(register_path)
        if not path.is_file(): return _deny("PERMISSION_REGISTER_MISSING",request)
        data=json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError: return _deny("PERMISSION_REGISTER_MISSING",request)
    except Exception: return _deny("REGISTER_PARSE_ERROR",request)
    if not isinstance(data,dict) or data.get("schema_version")!=SCHEMA_VERSION:
        return _deny("SCHEMA_UNSUPPORTED",request,data)
    required=("permission_record_id","decision","issuer","instrument","authorized_entity","effective_at","expires_at",
        "datasets","purposes","retrieval_modes","workflow_refs","checkout_refs","entrypoints","storage","outputs",
        "approval_provenance","record_integrity")
    if any(k not in data for k in required): return _deny("SCHEMA_UNSUPPORTED",request,data)
    stated=(data.get("record_integrity") or {}).get("sha256")
    if not isinstance(stated,str) or not HEX64.fullmatch(stated) or canonical_record_hash(data)!=stated:
        return _deny("RECORD_HASH_MISMATCH",request,data)
    if data.get("decision")!="APPROVED": return _deny("RECORD_NOT_APPROVED",request,data)
    instrument=data.get("instrument") or {}
    if not instrument.get("title") or not instrument.get("reference") or not isinstance(instrument.get("document_sha256"),str) or not HEX64.fullmatch(instrument["document_sha256"]):
        return _deny("SOURCE_DOCUMENT_MISSING",request,data)
    provenance=data.get("approval_provenance") or {}
    if provenance.get("status")!="VERIFIED" or not provenance.get("verified_by") or not provenance.get("verification_reference") or not provenance.get("verified_at"):
        return _deny("APPROVAL_PROVENANCE_UNVERIFIED",request,data)
    # A production trust verifier is deliberately not configured. Without one, even an APPROVED
    # text record cannot authorize collection. Offline tests inject a verifier in-memory only.
    if approval_verifier is None or not approval_verifier(data):
        return _deny("APPROVAL_PROVENANCE_UNVERIFIED",request,data)
    try:
        effective=_utc(data["effective_at"]); expires=_utc(data["expires_at"])
        current=_utc(now) if isinstance(now,str) else (now or datetime.now(timezone.utc))
        if current.tzinfo is None or expires<=effective: raise ValueError("invalid_window")
    except Exception: return _deny("SCHEMA_UNSUPPORTED",request,data)
    if current<effective: return _deny("NOT_YET_EFFECTIVE",request,data)
    if current>=expires: return _deny("PERMISSION_EXPIRED",request,data)
    if request["actor"]!=data["authorized_entity"]: return _deny("ACTOR_OUT_OF_SCOPE",request,data)
    if not set(request["datasets"]).issubset(set(data["datasets"])): return _deny("DATASET_OUT_OF_SCOPE",request,data)
    if request["purpose"] not in data["purposes"]: return _deny("PURPOSE_OUT_OF_SCOPE",request,data)
    if request["retrieval_mode"] not in data["retrieval_modes"]: return _deny("RETRIEVAL_MODE_OUT_OF_SCOPE",request,data)
    if request["workflow_ref"] not in data["workflow_refs"] or request["checkout_ref"] not in data["checkout_refs"]:
        return _deny("REF_OR_BRANCH_MISMATCH",request,data)
    if request["entrypoint"] not in data["entrypoints"]: return _deny("REF_OR_BRANCH_MISMATCH",request,data)
    storage=data.get("storage") or {}; outputs=data.get("outputs") or {}
    if storage.get("local_storage") is not True or not isinstance(storage.get("retention_days"),int) or storage["retention_days"]<1 or not storage.get("deletion_policy"):
        return _deny("STORAGE_OR_RETENTION_OUT_OF_SCOPE",request,data)
    if outputs.get("derived_outputs") is not True or outputs.get("external_sharing") is not False:
        return _deny("OUTPUT_SHARING_OUT_OF_SCOPE",request,data)
    return {"decision":"ALLOW","reason_code":"PERMISSION_SCOPE_VERIFIED",
        "permission_record_id":data["permission_record_id"],"schema_version":SCHEMA_VERSION,
        "record_sha256":stated,"requested_scope":request,
        "evaluated_at_utc":datetime.now(timezone.utc).isoformat(),"evaluator":"collector.permission_gate/1"}

def _write_receipt(receipt):
    target=Path(tempfile.gettempdir())/"precision_wires_nse_permission_decision.json"
    target.write_text(json.dumps(receipt,sort_keys=True,indent=2)+"\n",encoding="utf-8")
    return target

def enforce_permission(*,operation,datasets,purpose,retrieval_mode,workflow_ref=None,checkout_ref=None,entrypoint,actor=None,register_path=None):
    request={"actor":actor or "duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR",
        "operation":operation,"datasets":list(datasets),"purpose":purpose,"retrieval_mode":retrieval_mode,
        "workflow_ref":workflow_ref or os.environ.get("GITHUB_WORKFLOW_REF","direct"),
        "checkout_ref":checkout_ref or os.environ.get("PW_CHECKOUT_REF") or os.environ.get("GITHUB_REF","direct"),
        "entrypoint":entrypoint}
    receipt=evaluate_permission(register_path or REGISTER,request)
    try: _write_receipt(receipt)
    except Exception:
        print(json.dumps(_deny("DECISION_RECEIPT_WRITE_FAILED",request),sort_keys=True),file=sys.stderr,flush=True)
        raise SystemExit(78)
    print(json.dumps(receipt,sort_keys=True),flush=True)
    if receipt["decision"]!="ALLOW": raise SystemExit(77)
    return receipt

def main(argv=None):
    p=argparse.ArgumentParser(description="Fail-closed NSE permission gate; standard library only.")
    p.add_argument("--operation",required=True); p.add_argument("--dataset",action="append",required=True)
    p.add_argument("--purpose",required=True); p.add_argument("--retrieval-mode",required=True,choices=("manual","automated"))
    p.add_argument("--workflow-ref"); p.add_argument("--checkout-ref"); p.add_argument("--entrypoint",required=True)
    p.add_argument("--actor",default="duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR")
    a=p.parse_args(argv)
    enforce_permission(operation=a.operation,datasets=a.dataset,purpose=a.purpose,retrieval_mode=a.retrieval_mode,
        workflow_ref=a.workflow_ref,checkout_ref=a.checkout_ref,entrypoint=a.entrypoint,actor=a.actor)

if __name__=="__main__": main()
