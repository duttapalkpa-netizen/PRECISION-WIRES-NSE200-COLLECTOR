#!/usr/bin/env python3
"""Part-88 research-only Run #553 dual-population metric shadow."""
from __future__ import annotations
import argparse,csv,hashlib,io,json
from decimal import Decimal,getcontext
from pathlib import Path
import pandas as pd
getcontext().prec=28
HEAD="bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd"
EXPECTED={"T5_H1":(24428,23307,693),"T10_H3":(10916,10209,1265),"T20_H5":(2227,2083,563)}
TARGETS=((1,5,"T5_H1"),(3,10,"T10_H3"),(5,20,"T20_H5"))
FIELDS=("target","horizon_sessions","threshold_pct","population_id","population_rows","valid_label_rows","censored_unknown_rows","positive_count","selected_rows","tp","fp","fn","fn_semantics","precision","recall","base_rate","recall_numerator_field","recall_denominator_field","base_rate_numerator_field","base_rate_denominator_field","denominator_definition","source_head")
def sha(p):
 h=hashlib.sha256()
 with Path(p).open("rb") as f:
  for b in iter(lambda:f.read(1<<20),b""):h.update(b)
 return h.hexdigest()
def read(p):
 with Path(p).open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))
def D(x):
 if x is None or str(x).strip()=="":return None
 v=Decimal(str(x).strip())
 if not v.is_finite():raise ValueError("non-finite decimal")
 return v
def div(n,d):return None if n is None or d in (None,0) else format(Decimal(n)/Decimal(d),"f")
def keys(rows,label):
 k=[(r["CUT_OFF"],r["SYMBOL"]) for r in rows]
 if any(not a or not b for a,b in k) or len(k)!=len(set(k)):raise AssertionError("bad/duplicate "+label+" keys")
 return set(k)
def build(panel,eligible,pred,original):
 ek,pk=keys(eligible,"eligible"),keys(pred,"selected")
 if not pk<=ek:raise AssertionError("selected key absent from eligible")
 cut=sorted({r["CUT_OFF"] for r in eligible})
 df=pd.read_csv(panel,parse_dates=["DATE"]).sort_values(["SYMBOL","DATE"]).copy()
 g=df.groupby("SYMBOL",sort=False)
 for h in (1,3,5):
  f=g["HIGH_PRICE"].transform(lambda x:x.shift(-1).rolling(h,min_periods=1).max())
  df[f"FUT{h}_HIGH_PCT"]=(f/df["CLOSE_PRICE"]-1)*100
 raw=df[df.DATE.isin(pd.to_datetime(cut))].copy()
 raw["CUT_OFF"]=raw.DATE.dt.strftime("%Y-%m-%d")
 if (len(raw),len(eligible),len(raw)-len(eligible))!=(265522,259326,6196):raise AssertionError("population conservation")
 rk=keys(raw.to_dict("records"),"raw")
 if not pk<=rk:raise AssertionError("selected key absent from raw")
 e={(r["CUT_OFF"],r["SYMBOL"]):r for r in eligible}
 r={(x["CUT_OFF"],x["SYMBOL"]):x for x in raw.to_dict("records")}
 p={(x["CUT_OFF"],x["SYMBOL"]):x for x in pred}
 orig=json.loads(Path(original).read_text())
 rows=[];summary={"raw_date_only_rows":len(raw),"eligible_universe_rows":len(eligible),"excluded_rows":6196,"raw_positive":{},"eligible_positive":{},"selected_tp":{},"legacy_json_raw_recall_parity":{},"legacy_json_raw_base_rate_parity":{},"legacy_json_eligible_recall_parity":{},"legacy_json_eligible_base_rate_parity":{}}
 for h,t,target in TARGETS:
  col=f"FUT{h}_HIGH_PCT"; rawvals=raw[col].tolist()
  rp=sum(pd.notna(v) and float(v)>=t for v in rawvals)
  ev=[D(x.get(col)) for x in eligible]; valid=[v for v in ev if v is not None]
  ep=sum(v>=Decimal(t) for v in valid)
  tp=sum((D(x.get(col)) is not None and D(x.get(col))>=Decimal(t)) for x in pred)
  if (rp,ep,tp)!=EXPECTED[target]:raise AssertionError(f"target count mismatch {target}: {(rp,ep,tp)}")
  for k,x in p.items():
   if D(x[col]) is None or D(e[k][col])!=D(x[col]) or D(str(r[k][col]))!=D(x[col]):raise AssertionError("selected label mismatch "+target)
  rv= sum(pd.notna(v) for v in rawvals) if h==1 else None
  rc= len(raw)-rv if h==1 else None
  evn=len(valid); ecn=len(eligible)-evn
  for pop,n,v,c,pos,base_den,fn_note,definition in (
   ("RAW_DATE_ONLY",len(raw),rv,rc,int(rp),len(raw),"raw-population positive_count minus TP; maturity not validated","legacy raw-date denominator; H+3/H+5 maturity UNKNOWN"),
   ("ELIGIBLE_UNIVERSE",len(eligible),evn,ecn,int(ep),evn,"eligible positive_count minus TP","eligible-universe valid-label denominator")):
   fpn=len(pred)-int(tp); fn=pos-int(tp)
   if int(tp)+fpn!=len(pred) or int(tp)+fn!=pos:raise AssertionError("integer conservation")
   rows.append({"target":target,"horizon_sessions":h,"threshold_pct":t,"population_id":pop,"population_rows":n,"valid_label_rows":v,"censored_unknown_rows":c,"positive_count":pos,"selected_rows":len(pred),"tp":int(tp),"fp":fpn,"fn":fn,"fn_semantics":fn_note,"precision":div(tp,len(pred)),"recall":div(tp,pos),"base_rate":div(pos,base_den),"recall_numerator_field":"tp","recall_denominator_field":"positive_count","base_rate_numerator_field":"positive_count","base_rate_denominator_field":"population_rows" if pop=="RAW_DATE_ONLY" else "valid_label_rows","denominator_definition":definition,"source_head":HEAD})
  summary["raw_positive"][target]=int(rp);summary["eligible_positive"][target]=int(ep);summary["selected_tp"][target]=int(tp)
  rr=rows[-2];er=rows[-1]
  for metric in ("recall","base_rate"):
   prior=orig.get(metric,{}).get(target)
   near=lambda z:prior is not None and abs(float(prior)-float(z))<=1e-12
   summary["legacy_json_raw_"+metric+"_parity"][target]=near(rr[metric])
   summary["legacy_json_eligible_"+metric+"_parity"][target]=near(er[metric])
 return rows,summary
def serialize(rows):
 if len(rows)!=6:raise AssertionError("expected six rows")
 b=io.StringIO(newline="");w=csv.DictWriter(b,fieldnames=FIELDS,lineterminator="\n");w.writeheader();w.writerows(rows)
 c=b.getvalue();j=json.dumps(rows,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n"
 cr=list(csv.DictReader(io.StringIO(c)));jr=json.loads(j)
 for a,x,y in zip(rows,cr,jr):
  for f in FIELDS:
   if f in ("precision","recall","base_rate"):
    if x[f] != ("" if y[f] is None else y[f]):raise AssertionError("Decimal roundtrip "+f)
   elif a[f] is None:
    if x[f]!="" or y[f] is not None:raise AssertionError("null roundtrip "+f)
   elif str(a[f])!=x[f] or a[f]!=y[f]:raise AssertionError("field roundtrip "+f)
 return c,j
def main():
 a=argparse.ArgumentParser();a.add_argument("--panel",required=True);a.add_argument("--eligible-csv",required=True);a.add_argument("--predictions-csv",required=True);a.add_argument("--metrics-json",required=True);a.add_argument("--out-dir",required=True);x=a.parse_args()
 expected=[("panel",x.panel,"bfe1c0ae7d89c977d3ec32f85af83379ff85394473f2ce5b1ce99e94acfd32dd"),("eligible",x.eligible_csv,"4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af"),("predictions",x.predictions_csv,"5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227"),("metrics",x.metrics_json,"51149e9ba05313016394058cf81c6a3675ece739b3c52fcec600f7c570d5bc3a")]
 for name,path,want in expected:
  if sha(path)!=want:raise SystemExit("input hash mismatch: "+name)
 rows,s=build(x.panel,read(x.eligible_csv),read(x.predictions_csv),x.metrics_json)
 c,j=serialize(rows);o=Path(x.out_dir);o.mkdir(parents=True,exist_ok=True)
 (o/"part88_run553_dual_population_shadow.csv").write_text(c,encoding="utf-8",newline="")
 (o/"part88_run553_dual_population_shadow.json").write_text(j,encoding="utf-8")
 print(json.dumps({"summary":s,"row_count":len(rows),"csv_sha256":sha(o/"part88_run553_dual_population_shadow.csv"),"json_sha256":sha(o/"part88_run553_dual_population_shadow.json")},indent=2,sort_keys=True))
if __name__=="__main__":main()
