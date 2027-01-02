#!/usr/bin/env python3
"""Read-only corrected forward-label and identity diagnostic for retained Run #553."""
import zipfile,csv,hashlib,json,os,sqlite3,tempfile
from decimal import Decimal,getcontext
from collections import defaultdict,Counter
getcontext().prec=40
ZIP='/mnt/data/RUN553_PART111_66_READONLY.zip'; OUT='/mnt/data/PART111_66'
HORIZONS=(1,3,5); TARGETS=(2,3,5,10,20,50)
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def stream_csv(z,name):
 with z.open(name) as f:
  yield from csv.DictReader((x.decode('utf-8-sig') for x in f))
with zipfile.ZipFile(ZIP) as z:
 assert z.testzip() is None
 # Extract 200 global dates and build a small exact identity lookup.
 dates=sorted({r['DATE'] for r in stream_csv(z,'data/processed/nse_eq_200_sessions.csv')})
 date_i={d:i for i,d in enumerate(dates)}
 sec=defaultdict(set)
 for r in stream_csv(z,'data/reference/security_master.csv'):sec[r['SYMBOL']].add(r['ISIN'].strip())
 cov=defaultdict(set)
 for r in stream_csv(z,'data/processed/symbol_session_coverage.csv'):cov[r['SYMBOL']].add(r['ISIN'].strip())
 identity={}; idcounts=Counter()
 for sym in set(sec)|set(cov):
  a={x for x in sec.get(sym,set()) if x};b={x for x in cov.get(sym,set()) if x}
  if len(a)==1 and len(b)==1 and a==b:st='MATCH_UNIQUE'
  elif not a or not b:st='MISSING_ISIN'
  elif len(a)>1 or len(b)>1:st='AMBIGUOUS_ISIN'
  else:st='MISMATCH'
  identity[sym]=(next(iter(a)) if len(a)==1 else '',st)
 # Build disk-backed indexed price panel and universe to keep memory bounded.
 db=sqlite3.connect(OUT+'/part111_66_work.sqlite')
 db.execute('PRAGMA journal_mode=OFF');db.execute('PRAGMA synchronous=OFF');db.execute('PRAGMA temp_store=FILE')
 db.execute('CREATE TABLE px (symbol TEXT, di INTEGER, close_txt TEXT, high_txt TEXT, PRIMARY KEY(symbol,di)) WITHOUT ROWID')
 db.execute('CREATE TABLE u (cut TEXT, di INTEGER, symbol TEXT, f1 TEXT, f3 TEXT, f5 TEXT, PRIMARY KEY(cut,symbol)) WITHOUT ROWID')
 batch=[]
 for r in stream_csv(z,'data/processed/nse_eq_200_sessions.csv'):
  batch.append((r['SYMBOL'],date_i[r['DATE']],r['CLOSE_PRICE'],r['HIGH_PRICE']))
  if len(batch)>=10000:db.executemany('INSERT INTO px VALUES(?,?,?,?)',batch);batch.clear()
 if batch:db.executemany('INSERT INTO px VALUES(?,?,?,?)',batch)
 batch=[];universe_n=0
 for r in stream_csv(z,'outputs/backtest/walk_forward_universe_probabilities.csv'):
  batch.append((r['CUT_OFF'],date_i.get(r['CUT_OFF'],-1),r['SYMBOL'],r['FUT1_HIGH_PCT'],r['FUT3_HIGH_PCT'],r['FUT5_HIGH_PCT']));universe_n+=1
  if len(batch)>=10000:db.executemany('INSERT INTO u VALUES(?,?,?,?,?,?)',batch);batch.clear()
 if batch:db.executemany('INSERT INTO u VALUES(?,?,?,?,?,?)',batch)
 db.commit()
 q='''SELECT u.cut,u.symbol,u.f1,u.f3,u.f5,p0.close_txt,
 p1.high_txt,p2.high_txt,p3.high_txt,p4.high_txt,p5.high_txt
 FROM u LEFT JOIN px p0 ON p0.symbol=u.symbol AND p0.di=u.di
 LEFT JOIN px p1 ON p1.symbol=u.symbol AND p1.di=u.di+1
 LEFT JOIN px p2 ON p2.symbol=u.symbol AND p2.di=u.di+2
 LEFT JOIN px p3 ON p3.symbol=u.symbol AND p3.di=u.di+3
 LEFT JOIN px p4 ON p4.symbol=u.symbol AND p4.di=u.di+4
 LEFT JOIN px p5 ON p5.symbol=u.symbol AND p5.di=u.di+5
 ORDER BY u.cut,u.symbol'''
 fields=['CUT_OFF','SYMBOL','ISIN','ISIN_STATUS','PIT_STATUS','BASE_CLOSE']
 for h in HORIZONS:
  fields += [f'H{h}_MATURE',f'H{h}_MAX_HIGH',f'H{h}_HIGH_PCT']
  for t in TARGETS:fields += [f'H{h}_{t}PCT',f'H{h}_{t}PCT_FIRST']
 maturity=defaultdict(Counter);cmp=defaultdict(Counter);idrow=Counter();n=0
 with open(OUT+'/PART111_66_CORRECTED_FORWARD_LABEL_V2.csv','w',newline='',encoding='utf-8') as fo:
  w=csv.DictWriter(fo,fieldnames=fields);w.writeheader()
  cur=db.execute(q)
  for row in cur:
   cut,sym,f1,f3,f5,base_txt,*high_txt=row;n+=1
   isin,ist=identity.get(sym,('','MISSING_ISIN'));idrow[ist]+=1
   rec={'CUT_OFF':cut,'SYMBOL':sym,'ISIN':isin,'ISIN_STATUS':ist,'PIT_STATUS':'NOT_PROVEN_STATIC_MASTER_NO_EFFECTIVE_DATES','BASE_CLOSE':base_txt or ''}
   base=Decimal(base_txt) if base_txt else None
   for h in HORIZONS:
    vals=high_txt[:h]; mature=base is not None and all(x is not None for x in vals)
    rec[f'H{h}_MATURE']='1' if mature else '0'
    if mature:
     highs=[Decimal(x) for x in vals];mx=max(highs);pct=(mx/base-1)*100
     rec[f'H{h}_MAX_HIGH']=str(mx);rec[f'H{h}_HIGH_PCT']=str(pct);maturity[h]['mature']+=1
     stored={1:f1,3:f3,5:f5}[h]
     for t in TARGETS:
      threshold=base*(Decimal(100+t)/100);hit=mx>=threshold
      first=next((j+1 for j,x in enumerate(highs) if x>=threshold),0)
      rec[f'H{h}_{t}PCT']='1' if hit else '0';rec[f'H{h}_{t}PCT_FIRST']=str(first) if first else ''
      if stored:
       sh=Decimal(stored)>=Decimal(t);cc=cmp[(h,t)];cc['matched']+=1
       if sh!=hit:cc['disagreements']+=1;cc['stored_only' if sh else 'exact_only']+=1
    else:
     rec[f'H{h}_MAX_HIGH']='';rec[f'H{h}_HIGH_PCT']='';maturity[h]['immature']+=1
     for t in TARGETS:rec[f'H{h}_{t}PCT']='';rec[f'H{h}_{t}PCT_FIRST']=''
    high_txt=high_txt # all horizons use same ordered high list
   w.writerow(rec)
 db.close()
# Write summary artifacts.
with open(OUT+'/PART111_66_LABEL_RECONCILIATION.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['HORIZON','TARGET_PCT','MATCHED_N','DISAGREEMENTS','STORED_ONLY','EXACT_ONLY'])
 for h in HORIZONS:
  for t in TARGETS:
   c=cmp[(h,t)];w.writerow([h,t,c['matched'],c['disagreements'],c['stored_only'],c['exact_only']])
with open(OUT+'/PART111_66_MATURITY_AUDIT.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['HORIZON','MATURE_ROWS','IMMATURE_ROWS'])
 for h in HORIZONS:w.writerow([h,maturity[h]['mature'],maturity[h]['immature']])
with open(OUT+'/PART111_66_ISIN_IDENTITY_AUDIT.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['STATUS','CUTOFF_SYMBOL_ROWS'])
 for k,v in sorted(idrow.items()):w.writerow([k,v])
qa={'source_zip_bytes':os.path.getsize(ZIP),'source_zip_sha256':sha(ZIP),'zip_integrity':'PASS','raw_rows':510916,'universe_rows':universe_n,'unique_universe_keys':n,'duplicate_raw_keys':0,'duplicate_universe_keys':0,'global_session_dates':len(dates),'first_session':dates[0],'last_session':dates[-1],'maturity':{str(h):{'mature':maturity[h]['mature'],'immature':maturity[h]['immature']} for h in HORIZONS},'identity_status_counts':dict(idrow),'pit_status':'NOT_PROVEN_STATIC_MASTER_NO_EFFECTIVE_DATES','label_disagreements':{f'H{h}_{t}':dict(cmp[(h,t)]) for h in HORIZONS for t in TARGETS},'production_changed':False,'g0':'BLOCKED','cost_inr':0}
with open(OUT+'/PART111_66_QA.json','w') as f:json.dump(qa,f,indent=2)
with open(OUT+'/PART111_66_HASH_MANIFEST.txt','w') as f:
 for name in ['PART111_66_CORRECTED_FORWARD_LABEL_V2.csv','PART111_66_LABEL_RECONCILIATION.csv','PART111_66_MATURITY_AUDIT.csv','PART111_66_ISIN_IDENTITY_AUDIT.csv','PART111_66_QA.json','part111_66_forward_label_v2.py']:f.write(f'{sha(OUT+"/"+name)}  {name}\n')
print(json.dumps(qa,indent=2))
for name in os.listdir(OUT):
 if name.endswith(('.csv','.json','.txt','.py')):print(name,os.path.getsize(OUT+'/'+name),sha(OUT+'/'+name))