import json, os, subprocess, sys, tempfile, unittest
from pathlib import Path
from datetime import datetime, timezone
from unittest import mock

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from collector.permission_gate import evaluate_permission, canonical_record_hash

def fixture():
    d={
      "schema_version":1,"permission_record_id":"TEST-ONLY","decision":"APPROVED","issuer":"Test issuer",
      "instrument":{"title":"Offline fixture only","reference":"TEST-NOT-A-REAL-PERMISSION","document_sha256":"a"*64,"provenance_reference":"in-memory"},
      "authorized_entity":"duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR",
      "effective_at":"2026-01-01T00:00:00Z","expires_at":"2027-01-01T00:00:00Z",
      "datasets":["nse_cm_bhavcopy"],"purposes":["trading_oriented_research"],"retrieval_modes":["automated"],
      "workflow_refs":["workflow:test"],"checkout_refs":["refs/heads/main"],"entrypoints":["collector/nse_download.py"],
      "storage":{"local_storage":True,"retention_days":30,"deletion_policy":"test deletion policy"},
      "outputs":{"derived_outputs":True,"external_sharing":False},
      "approval_provenance":{"status":"VERIFIED","verified_by":"offline-test-only","verification_reference":"test fixture","verified_at":"2026-01-01T00:00:00Z"},
      "record_integrity":{"sha256":None}}
    d["record_integrity"]["sha256"]=canonical_record_hash(d)
    return d

def request(**kw):
    d={"actor":"duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR","operation":"historical_collection",
       "datasets":["nse_cm_bhavcopy"],"purpose":"trading_oriented_research","retrieval_mode":"automated",
       "workflow_ref":"workflow:test","checkout_ref":"refs/heads/main","entrypoint":"collector/nse_download.py"}
    d.update(kw); return d

class PermissionGateTests(unittest.TestCase):
    def evaluate(self,d,req=None,verifier=lambda _:True,now="2026-12-23T00:00:00Z"):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"register.json"
            if d is not None: p.write_text(json.dumps(d),encoding="utf-8")
            return evaluate_permission(p,req or request(),now=now,approval_verifier=verifier)
    def test_01_missing_register_denies(self):
        self.assertEqual(self.evaluate(None)["reason_code"],"PERMISSION_REGISTER_MISSING")
    def test_02_malformed_json_denies(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"r.json"; p.write_text("{")
            self.assertEqual(evaluate_permission(p,request())["reason_code"],"REGISTER_PARSE_ERROR")
    def test_03_unknown_schema_denies(self):
        d=fixture(); d["schema_version"]=99; d["record_integrity"]["sha256"]=canonical_record_hash(d)
        self.assertEqual(self.evaluate(d)["reason_code"],"SCHEMA_UNSUPPORTED")
    def test_04_blocked_register_denies(self):
        d=fixture(); d["decision"]="BLOCKED"; d["record_integrity"]["sha256"]=canonical_record_hash(d)
        self.assertEqual(self.evaluate(d)["reason_code"],"RECORD_NOT_APPROVED")
    def test_05_missing_original_document_denies(self):
        d=fixture(); d["instrument"]["document_sha256"]=None; d["record_integrity"]["sha256"]=canonical_record_hash(d)
        self.assertEqual(self.evaluate(d)["reason_code"],"SOURCE_DOCUMENT_MISSING")
    def test_06_hash_mismatch_denies(self):
        d=fixture(); d["record_integrity"]["sha256"]="0"*64
        self.assertEqual(self.evaluate(d)["reason_code"],"RECORD_HASH_MISMATCH")
    def test_07_unverified_provenance_denies(self):
        d=fixture(); d["approval_provenance"]["status"]="UNVERIFIED"; d["record_integrity"]["sha256"]=canonical_record_hash(d)
        self.assertEqual(self.evaluate(d)["reason_code"],"APPROVAL_PROVENANCE_UNVERIFIED")
    def test_08_expired_permission_denies(self):
        d=fixture(); d["expires_at"]="2026-12-01T00:00:00Z"; d["record_integrity"]["sha256"]=canonical_record_hash(d)
        self.assertEqual(self.evaluate(d)["reason_code"],"PERMISSION_EXPIRED")
    def test_09_future_permission_denies(self):
        d=fixture(); d["effective_at"]="2026-12-24T00:00:00Z"; d["record_integrity"]["sha256"]=canonical_record_hash(d)
        self.assertEqual(self.evaluate(d)["reason_code"],"NOT_YET_EFFECTIVE")
    def test_10_dataset_scope_denies(self):
        d=fixture(); self.assertEqual(self.evaluate(d,request(datasets=["nse_security_master"]))["reason_code"],"DATASET_OUT_OF_SCOPE")
    def test_11_purpose_scope_denies(self):
        d=fixture(); self.assertEqual(self.evaluate(d,request(purpose="personal_use"))["reason_code"],"PURPOSE_OUT_OF_SCOPE")
    def test_12_retrieval_mode_scope_denies(self):
        d=fixture(); self.assertEqual(self.evaluate(d,request(retrieval_mode="manual"))["reason_code"],"RETRIEVAL_MODE_OUT_OF_SCOPE")
    def test_13_workflow_ref_scope_denies(self):
        d=fixture(); self.assertEqual(self.evaluate(d,request(workflow_ref="workflow:other"))["reason_code"],"REF_OR_BRANCH_MISMATCH")
    def test_14_checkout_ref_scope_denies(self):
        d=fixture(); self.assertEqual(self.evaluate(d,request(checkout_ref="refs/heads/other"))["reason_code"],"REF_OR_BRANCH_MISMATCH")
    def test_15_entrypoint_scope_denies(self):
        d=fixture(); self.assertEqual(self.evaluate(d,request(entrypoint="collector/other.py"))["reason_code"],"REF_OR_BRANCH_MISMATCH")
    def test_16_actor_scope_denies(self):
        d=fixture(); self.assertEqual(self.evaluate(d,request(actor="other"))["reason_code"],"ACTOR_OUT_OF_SCOPE")
    def test_17_storage_scope_denies(self):
        d=fixture(); d["storage"]["local_storage"]=False; d["record_integrity"]["sha256"]=canonical_record_hash(d)
        self.assertEqual(self.evaluate(d)["reason_code"],"STORAGE_OR_RETENTION_OUT_OF_SCOPE")
    def test_18_output_scope_denies(self):
        d=fixture(); d["outputs"]["external_sharing"]=True; d["record_integrity"]["sha256"]=canonical_record_hash(d)
        self.assertEqual(self.evaluate(d)["reason_code"],"OUTPUT_SHARING_OUT_OF_SCOPE")
    def test_19_caller_environment_cannot_promote_blocked(self):
        d=fixture(); d["decision"]="BLOCKED"; d["record_integrity"]["sha256"]=canonical_record_hash(d)
        with mock.patch.dict(os.environ,{"PERMISSION_OK":"true","NSE_PERMISSION_APPROVED":"1"}):
            self.assertEqual(self.evaluate(d)["reason_code"],"RECORD_NOT_APPROVED")
    def test_20_positive_fixture_only_when_test_verifier_injected(self):
        d=fixture(); self.assertEqual(self.evaluate(d)["decision"],"ALLOW")
        self.assertEqual(self.evaluate(d,verifier=None)["reason_code"],"APPROVAL_PROVENANCE_UNVERIFIED")
    def test_21_direct_collector_denies_before_output_or_network(self):
        candidates = [
          ("collector/nse_download.py",["--sessions","1"]),
          ("collector/nse_backfill_57.py",["--before","2026-01-01","--sessions","1"])
        ]
        available = [(script,args) for script,args in candidates if (ROOT/script).is_file()]
        self.assertTrue(available, "No direct collector entrypoint is present in this checkout")
        for script,args in available:
            with tempfile.TemporaryDirectory() as td:
                out=Path(td)/"raw"
                env=dict(os.environ); env["PYTHONPATH"]=str(ROOT)
                p=subprocess.run([sys.executable,str(ROOT/script),*args,"--out",str(out)],
                    cwd=ROOT,env=env,capture_output=True,text=True,timeout=10)
                self.assertEqual(p.returncode,77,(script,p.stdout,p.stderr))
                self.assertFalse(out.exists(),script)
    def test_22_missing_request_field_denies(self):
        r=request(); r["entrypoint"]=""
        self.assertEqual(self.evaluate(fixture(),r)["reason_code"],"EVALUATOR_UNAVAILABLE")

if __name__=="__main__": unittest.main(verbosity=2)
