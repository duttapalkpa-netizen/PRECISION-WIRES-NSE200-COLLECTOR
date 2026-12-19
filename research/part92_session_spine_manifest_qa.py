#!/usr/bin/env python3
"""Research-only structural QA for retained canonical 200-session manifest. Does not verify raw CSV bytes or embedded DATE1."""
import argparse,datetime as dt,hashlib,json,re,sys
from pathlib import Path
DATE_RE=re.compile(r"^(\\d{2})(\\d{2})(\\d{4})$")
SHA_RE=re.compile(r"^[0-9a-f]{64}$")
def filename_date(name):
 m=re.search(r"_(\\d{8})\\.csv$",name)
 if not m:return None
 d,mo,y=DATE_RE.match(m.group(1)).groups()
 try:return dt.date(int(y),int(mo),int(d))
 except ValueError:return None
def validate(d):
 errors=[];warnings=[];entries=d.get("session_entries")
 if not isinstance(entries,list):return ["session_entries is not a list"],warnings
 if d.get("session_count")!=len(entries):errors.append("session_count != entry count")
 if d.get("date_count")!=len(entries):errors.append("date_count != entry count")
 dates=[]
 for i,e in enumerate(entries):
  try:date=dt.date.fromisoformat(e.get("date",""))
  except Exception:errors.append(f"entry[{i}] invalid ISO date");continue
  dates.append(date);fd=filename_date(e.get("source_file",""))
  if fd is None:errors.append(f"entry[{i}] source filename date missing/invalid")
  elif fd!=date:errors.append(f"entry[{i}] manifest date != filename date")
  if not isinstance(e.get("file_bytes"),int) or e["file_bytes"]<=0:errors.append(f"entry[{i}] invalid file_bytes")
  for k in ("file_sha256","source_archive_sha256"):
   if not SHA_RE.fullmatch(str(e.get(k,""))):errors.append(f"entry[{i}] invalid {k}")
  if not e.get("source_archive"):errors.append(f"entry[{i}] missing source_archive")
  if not e.get("qa_status"):errors.append(f"entry[{i}] missing qa_status")
  if "UNKNOWN" in str(e.get("source_provenance","")).upper():warnings.append(f"entry[{i}] provenance incomplete")
 if len(set(dates))!=len(dates):errors.append("duplicate manifest dates")
 if dates and dates!=sorted(dates):errors.append("manifest dates not chronological")
 if dates:
  if d.get("first_date")!=dates[0].isoformat():errors.append("first_date header mismatch")
  if d.get("last_date")!=dates[-1].isoformat():errors.append("last_date header mismatch")
 return errors,warnings
def main():
 ap=argparse.ArgumentParser();ap.add_argument("manifest");ap.add_argument("--out");a=ap.parse_args()
 raw=Path(a.manifest).read_bytes();d=json.loads(raw);errors,warnings=validate(d)
 out={"check_scope":"manifest-structure-only; raw bytes and embedded DATE1 not verified","manifest_sha256":hashlib.sha256(raw).hexdigest(),"manifest_bytes":len(raw),"declared_sessions":d.get("session_count"),"actual_entries":len(d.get("session_entries",[])),"unique_dates":len({e.get("date") for e in d.get("session_entries",[])}),"first_date":d.get("first_date"),"last_date":d.get("last_date"),"errors":errors,"warnings_count":len(warnings),"warnings_sample":warnings[:10],"status":"PASS" if not errors else "FAIL","raw_file_hash_reconciliation":"UNKNOWN","embedded_DATE1_reconciliation":"UNKNOWN"}
 s=json.dumps(out,indent=2)+"\\n";print(s,end="")
 if a.out:Path(a.out).write_text(s)
 return 0 if not errors else 1
if __name__=="__main__":sys.exit(main())
