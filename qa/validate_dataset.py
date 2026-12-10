from pathlib import Path
import json
import pandas as pd

try:
    from collector.raw_session_dates import resolve_embedded_session_date
except ModuleNotFoundError:
    from raw_session_dates import resolve_embedded_session_date

RAW=Path("data/raw"); PROC=Path("data/processed"); QA=Path("data/qa")

def main():
    QA.mkdir(parents=True,exist_ok=True); issues=[]
    files=list(RAW.glob("sec_bhavdata_full_*.csv"))
    manifest_path=RAW/"acquisition_manifest.json"
    manifest_requested=None
    if manifest_path.exists():
        try: manifest_requested=json.loads(manifest_path.read_text()).get("requested_sessions")
        except Exception: issues.append("raw acquisition manifest is unreadable")

    embedded_dates=set(); filename_date_mismatches=[]
    for f in sorted(files):
        try:
            raw=pd.read_csv(f,dtype=str)
            raw.columns=[str(c).strip().upper() for c in raw.columns]
            embedded, filename_date, mismatch=resolve_embedded_session_date(raw,f.name)
            embedded_dates.add(embedded.strftime("%Y-%m-%d"))
            if mismatch:
                filename_date_mismatches.append({"file":f.name,"filename_date":filename_date.strftime("%Y-%m-%d"),
                    "embedded_DATE1":embedded.strftime("%Y-%m-%d")})
        except Exception as e:
            issues.append(f"raw date integrity failure {f.name}: {e}")

    sessions=len(embedded_dates)
    if filename_date_mismatches:
        issues.append(f"{len(filename_date_mismatches)} raw filename dates disagree with embedded DATE1")
    if sessions<200:
        issues.append(f"only {sessions} unique embedded DATE1 sessions; 200 required")

    f=PROC/"nse_eq_200_sessions.csv"; dates=symbols=0
    delivery_qty_coverage=delivery_pct_coverage=0.0; delivery_ready=False
    panel_dates=set()
    if not f.exists(): issues.append("processed dataset missing")
    else:
        df=pd.read_csv(f)
        req={"SYMBOL","DATE","OPEN_PRICE","HIGH_PRICE","LOW_PRICE","CLOSE_PRICE","TTL_TRD_QNTY","DELIV_QTY","DELIV_PER"}
        miss=req-set(df.columns)
        if miss: issues.append("missing columns: "+",".join(sorted(miss)))
        if df.empty: issues.append("dataset empty")
        if not miss and df.duplicated(["SYMBOL","DATE"]).any(): issues.append("duplicate SYMBOL+DATE")
        if not miss and df[["OPEN_PRICE","HIGH_PRICE","LOW_PRICE","CLOSE_PRICE"]].le(0).any().any(): issues.append("non-positive OHLC")
        if not miss and (df["HIGH_PRICE"] < df["LOW_PRICE"]).any(): issues.append("HIGH < LOW")
        if not miss and (df["DELIV_QTY"] < 0).any(): issues.append("negative delivery")
        if not miss:
            dp=df["DELIV_PER"].dropna()
            if ((dp<0)|(dp>100)).any(): issues.append("DELIV_PER outside 0..100")
            parsed=pd.to_datetime(df["DATE"],errors="coerce")
            if parsed.isna().any(): issues.append("processed DATE contains invalid values")
            panel_dates=set(parsed.dropna().dt.strftime("%Y-%m-%d"))
            dates=len(panel_dates); symbols=int(df["SYMBOL"].nunique())
            unsupported=sorted(panel_dates-embedded_dates)
            missing_panel=sorted(embedded_dates-panel_dates)
            if unsupported: issues.append(f"{len(unsupported)} processed dates are not supported by any raw embedded DATE1")
            if missing_panel: issues.append(f"{len(missing_panel)} embedded raw dates are missing from processed panel")
            delivery_qty_coverage=float(round(100*df["DELIV_QTY"].notna().mean(),2))
            delivery_pct_coverage=float(round(100*df["DELIV_PER"].notna().mean(),2))
            delivery_ready=bool(delivery_qty_coverage>=95 and delivery_pct_coverage>=95)
    result={"status":"PASS" if sessions>=200 and not issues else "FAIL",
            "raw_files":len(files),"manifest_requested_sessions":manifest_requested,
            "unique_embedded_DATE1_sessions":sessions,"raw_filename_date_mismatch_files":len(filename_date_mismatches),
            "raw_filename_date_mismatch_details":filename_date_mismatches,
            "processed_unique_dates":dates,"processed_symbols":symbols,
            "processed_dates_not_supported_by_raw_DATE1":sorted(panel_dates-embedded_dates),
            "embedded_raw_dates_missing_from_processed":sorted(embedded_dates-panel_dates),
            "delivery_qty_coverage_pct":delivery_qty_coverage,"delivery_pct_coverage_pct":delivery_pct_coverage,
            "delivery_ready_for_final_selection":delivery_ready,
            "final_selection_data_ready":bool(f.exists() and delivery_ready and sessions>=200 and not issues),
            "issues":issues}
    (QA/"qa_report.json").write_text(json.dumps(result,indent=2,default=str)); print(json.dumps(result,indent=2))
    if result["status"]!="PASS": raise SystemExit(1)

if __name__=="__main__": main()
