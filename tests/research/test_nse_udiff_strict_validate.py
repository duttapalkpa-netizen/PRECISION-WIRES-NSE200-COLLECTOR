import csv, gzip, io, sys, unittest, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from research.nse_udiff.strict_validate import EXPECTED_HEADERS,validate_udiff_cm_zip

def row(**updates):
 r={h:"" for h in EXPECTED_HEADERS}
 r.update({"TradDt":"2023-12-07","BizDt":"2023-12-07","Sgmt":"CM","Src":"NSE",
 "FinInstrmTp":"STK","FinInstrmId":"123","ISIN":"INE000A01000","TckrSymb":"TEST",
 "SctySrs":"EQ","FinInstrmNm":"Test Company","OpnPric":"10.00","HghPric":"12.00","LwPric":"9.00","ClsPric":"11.00",
 "LastPric":"11.00","PrvsClsgPric":"10.00","SttlmPric":"11.00","TtlTradgVol":"100","TtlTrfVal":"1100.00",
 "TtlNbOfTxsExctd":"10","SsnId":"1","NewBrdLotQty":"1"})
 r.update(updates); return r

def archive(member="BhavCopy_NSE_CM_0_0_0_20231207_F_0000.csv",data=None,headers=None):
 b=io.BytesIO()
 with zipfile.ZipFile(b,"w",zipfile.ZIP_DEFLATED) as z:
  f=headers or EXPECTED_HEADERS; s=io.StringIO(newline="")
  w=csv.DictWriter(s,fieldnames=f,extrasaction="ignore"); w.writeheader(); w.writerow(data or row())
  payload=s.getvalue().encode()
  if member.endswith(".csv.gz"): payload=gzip.compress(payload)
  z.writestr("Bhavcopy/"+member,payload)
 return b.getvalue()

class StrictUDiFFTests(unittest.TestCase):
 def test_valid_cm_pass(self): self.assertEqual(validate_udiff_cm_zip(archive()).status,"PASS")
 def test_requested_date_match_pass(self): self.assertEqual(validate_udiff_cm_zip(archive(),expected_date="2023-12-07").status,"PASS")
 def test_requested_date_mismatch_fail(self):
  result=validate_udiff_cm_zip(archive(),expected_date="2023-12-08")
  self.assertEqual(result.status,"FAIL")
  self.assertTrue(any("requested_session_date_mismatch" in e for e in result.errors))
 def test_invalid_expected_date_fail(self): self.assertEqual(validate_udiff_cm_zip(archive(),expected_date="2023-02-30").status,"FAIL")
 def test_documented_gzip_member_pass(self):
  name="BhavCopy_NSE_CM_0_0_0_20231207_F_0000.csv.gz"
  result=validate_udiff_cm_zip(archive(member=name),expected_date="2023-12-07")
  self.assertEqual(result.status,"PASS")
  self.assertGreater(result.members[0]["member_bytes"],0)
 def test_missing_instrument_name_fail(self):
  self.assertEqual(validate_udiff_cm_zip(archive(data=row(FinInstrmNm=""))).status,"FAIL")
 def test_missing_settlement_price_fail(self):
  self.assertEqual(validate_udiff_cm_zip(archive(data=row(SttlmPric=""))).status,"FAIL")
 def test_invalid_gzip_member_fail(self):
  b=io.BytesIO()
  with zipfile.ZipFile(b,"w") as z:
   z.writestr("BhavCopy_NSE_CM_0_0_0_20231207_F_0000.csv.gz",b"not gzip")
  result=validate_udiff_cm_zip(b.getvalue())
  self.assertEqual(result.status,"FAIL")
  self.assertTrue(any("invalid_gzip_member" in e for e in result.errors))
 def test_invalid_zip_fail(self): self.assertEqual(validate_udiff_cm_zip(b"not zip").status,"FAIL")
 def test_empty_fail(self): self.assertEqual(validate_udiff_cm_zip(b"").status,"FAIL")
 def test_wrong_schema_fail(self): self.assertEqual(validate_udiff_cm_zip(archive(headers=EXPECTED_HEADERS[:-1])).status,"FAIL")
 def test_date_filename_mismatch_fail(self): self.assertEqual(validate_udiff_cm_zip(archive(data=row(TradDt="2023-12-08"))).status,"FAIL")
 def test_missing_isin_fail(self): self.assertEqual(validate_udiff_cm_zip(archive(data=row(ISIN=""))).status,"FAIL")
 def test_wrong_cm_segment_fail(self): self.assertEqual(validate_udiff_cm_zip(archive(data=row(Sgmt="FO"))).status,"FAIL")
 def test_negative_volume_fail(self): self.assertEqual(validate_udiff_cm_zip(archive(data=row(TtlTradgVol="-1"))).status,"FAIL")
 def test_unsafe_path_fail(self): self.assertEqual(validate_udiff_cm_zip(archive(member="../BhavCopy_NSE_CM_0_0_0_20231207_F_0000.csv")).status,"FAIL")
 def test_extra_header_fail(self): self.assertEqual(validate_udiff_cm_zip(archive(headers=EXPECTED_HEADERS+["EXTRA"])).status,"FAIL")

 def test_backslash_path_fail(self):
  result=validate_udiff_cm_zip(archive(member=r"..\\BhavCopy_NSE_CM_0_0_0_20231207_F_0000.csv"))
  self.assertEqual(result.status,"FAIL")
  self.assertTrue(any("unsafe_member_path" in e for e in result.errors))

if __name__=="__main__": unittest.main()
