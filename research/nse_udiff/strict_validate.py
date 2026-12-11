"""Research-only, fail-closed validator for NSE UDiFF CM BhavCopy ZIP files.
No downloading, timestamp inference, or production integration.
"""
from __future__ import annotations
import csv, gzip, hashlib, io, re, zipfile
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import PurePosixPath
from typing import Any

EXPECTED_HEADERS = [
 "TradDt","BizDt","Sgmt","Src","FinInstrmTp","FinInstrmId","ISIN","TckrSymb",
 "SctySrs","XpryDt","FininstrmActlXpryDt","StrkPric","OptnTp","FinInstrmNm",
 "OpnPric","HghPric","LwPric","ClsPric","LastPric","PrvsClsgPric","UndrlygPric",
 "SttlmPric","OpnIntrst","ChngInOpnIntrst","TtlTradgVol","TtlTrfVal",
 "TtlNbOfTxsExctd","SsnId","NewBrdLotQty","Rmks","Rsvd1","Rsvd2","Rsvd3","Rsvd4"]
CM_REQUIRED = [
 "TradDt","BizDt","Sgmt","Src","FinInstrmTp","FinInstrmId","ISIN","TckrSymb",
 "SctySrs","FinInstrmNm","OpnPric","HghPric","LwPric","ClsPric","LastPric","PrvsClsgPric","SttlmPric",
 "TtlTradgVol","TtlTrfVal","TtlNbOfTxsExctd","SsnId","NewBrdLotQty"]
MEMBER_RE = re.compile(r"^BhavCopy_NSE_(CM|FO|CD|CO|EG)_0_0_0_(\d{8})_F_0000\.csv(?:\.gz)?$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

@dataclass
class ValidationResult:
 status: str
 archive_bytes: int
 archive_sha256: str
 member_count: int
 csv_member_count: int
 total_rows: int
 cm_rows: int
 errors: list[str]
 warnings: list[str]
 members: list[dict[str, Any]]
 def to_dict(self): return asdict(self)

def _iso_date(value):
 if not DATE_RE.fullmatch(value or ""): return False
 try: date.fromisoformat(value); return True
 except ValueError: return False

def validate_udiff_cm_zip(payload: bytes, expected_date: str | None = None) -> ValidationResult:
 errors=[]; warnings=[]; members=[]; total_rows=0; cm_rows=0; csv_count=0
 digest=hashlib.sha256(payload).hexdigest()
 if expected_date is not None and not _iso_date(expected_date):
  return ValidationResult("FAIL",len(payload),digest,0,0,0,0,["invalid_expected_date"],[],[])
 expected_compact = expected_date.replace("-", "") if expected_date is not None else None
 if not payload:
  return ValidationResult("FAIL",0,digest,0,0,0,0,["empty_archive"],[],[])
 try:
  archive=zipfile.ZipFile(io.BytesIO(payload)); bad=archive.testzip()
 except (zipfile.BadZipFile,OSError) as exc:
  return ValidationResult("FAIL",len(payload),digest,0,0,0,0,[f"invalid_zip:{type(exc).__name__}"],[],[])
 if bad is not None: errors.append(f"crc_failure:{bad}")
 seen=set()
 for info in archive.infolist():
  name=info.filename
  if name in seen: errors.append(f"duplicate_member:{name}"); continue
  seen.add(name); path=PurePosixPath(name)
  if path.is_absolute() or ".." in path.parts or "\\" in name:
   errors.append(f"unsafe_member_path:{name}"); continue
  if info.is_dir(): continue
  if not name.lower().endswith((".csv",".csv.gz")):
   warnings.append(f"non_csv_member_ignored:{name}"); continue
  csv_count+=1; match=MEMBER_RE.fullmatch(path.name)
  if not match: errors.append(f"invalid_udiff_member_name:{name}"); continue
  file_segment,file_date=match.groups()
  if file_segment=="CM" and expected_compact is not None and file_date!=expected_compact:
   errors.append(f"requested_session_date_mismatch:{name}:expected={expected_compact}")
  raw=archive.read(info)
  if path.name.lower().endswith(".csv.gz"):
   try: csv_bytes=gzip.decompress(raw)
   except (OSError,EOFError): errors.append(f"invalid_gzip_member:{name}"); continue
  else:
   csv_bytes=raw
   warnings.append(f"plain_csv_member_compatibility_format:{name}")
  try: text=csv_bytes.decode("utf-8-sig")
  except UnicodeDecodeError: errors.append(f"non_utf8_csv:{name}"); continue
  reader=csv.DictReader(io.StringIO(text,newline="")); headers=reader.fieldnames or []
  if headers != EXPECTED_HEADERS: errors.append(f"header_schema_mismatch:{name}"); continue
  row_count=0; row_errors=[]
  for row_no,row in enumerate(reader,start=2):
   row_count+=1
   if None in row: row_errors.append(f"extra_columns_row_{row_no}"); continue
   if any(row.get(h) is None for h in EXPECTED_HEADERS):
    row_errors.append(f"short_row_{row_no}"); continue
   seg=(row.get("Sgmt") or "").strip()
   expected_date=f"{file_date[:4]}-{file_date[4:6]}-{file_date[6:]}"
   if (row.get("TradDt") or "").strip()!=expected_date: row_errors.append(f"trade_date_filename_mismatch_row_{row_no}")
   if not _iso_date((row.get("TradDt") or "").strip()): row_errors.append(f"invalid_trade_date_row_{row_no}")
   if not _iso_date((row.get("BizDt") or "").strip()): row_errors.append(f"invalid_business_date_row_{row_no}")
   if (row.get("Src") or "").strip()!="NSE": row_errors.append(f"unexpected_source_row_{row_no}")
   if file_segment=="CM":
    if seg!="CM": row_errors.append(f"cm_member_segment_mismatch_row_{row_no}")
    for field in CM_REQUIRED:
     if not (row.get(field) or "").strip(): row_errors.append(f"missing_{field}_row_{row_no}")
    try:
     if int((row.get("FinInstrmId") or "").strip())<0: raise ValueError
    except ValueError: row_errors.append(f"invalid_FinInstrmId_row_{row_no}")
    for field in ("OpnPric","HghPric","LwPric","ClsPric","LastPric","PrvsClsgPric","SttlmPric","TtlTrfVal"):
     try:
      if float((row.get(field) or "").strip())<0: raise ValueError
     except ValueError: row_errors.append(f"invalid_numeric_{field}_row_{row_no}")
    for field in ("TtlTradgVol","TtlNbOfTxsExctd","NewBrdLotQty"):
     try:
      if int((row.get(field) or "").strip())<0: raise ValueError
     except ValueError: row_errors.append(f"invalid_integer_{field}_row_{row_no}")
  total_rows+=row_count
  if file_segment=="CM": cm_rows+=row_count
  else: warnings.append(f"conditional_field_matrix_not_certified_for_{file_segment}:{name}")
  if row_errors:
   errors.extend(f"{name}:{item}" for item in row_errors[:100])
   if len(row_errors)>100: errors.append(f"{name}:additional_row_errors={len(row_errors)-100}")
  members.append({"name":name,"segment_from_filename":file_segment,"filename_date":file_date,
   "rows":row_count,"member_bytes":len(raw),"member_sha256":hashlib.sha256(raw).hexdigest(),
   "row_error_count":len(row_errors)})
 archive.close()
 if csv_count==0: errors.append("no_csv_members")
 if cm_rows==0: errors.append("no_cm_member_rows")
 return ValidationResult("PASS" if not errors else "FAIL",len(payload),digest,
  len(seen),csv_count,total_rows,cm_rows,errors,warnings,members)

def validate_file(path: str) -> dict[str, Any]:
 with open(path,"rb") as stream: return validate_udiff_cm_zip(stream.read()).to_dict()
