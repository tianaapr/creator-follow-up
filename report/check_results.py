from pathlib import Path
import csv,sqlite3,json,io,sys,os
os.chdir(Path(__file__).resolve().parent)
root=Path('.')
def get():
 db=sqlite3.connect(':memory:')
 db.row_factory=sqlite3.Row
 db.executescript((root/'creator.sql').read_text())
 def collect(q):return [dict(row) for row in db.execute(q)]
 rows=collect('select * from decisions order by visit_id')
 expect={'Follow up':'02 03 07 08 12 19 22 23 24 31 36','Complete':'04 06 11 14 15 16 17 20 25 26 30 32 33 35','Wait':'01 09 13 21 28 29 34','Review':'05 10 18 27'}
 truth={'V'+v:k for k,vs in expect.items() for v in vs.split()}
 assert len(rows)==len(truth)==36 and {r['visit_id']:r['action'] for r in rows}==truth
 orig=Path('baseline.csv')
 if orig.exists():
  for e,r in zip(csv.DictReader(orig.open()),rows):
   assert all(str(r[k])==v if k!='expected' else r['action']==v for k,v in e.items())
 brands=collect('select * from brand_summary order by priority,brand')
 queue=collect('select * from work_queue order by position')
 assert [x['due'] for x in brands]==[4,3,2,2,0,0] and [x['priority'] for x in brands]==[1,2,3,3,4,4]
 assert [x['visit_id'] for x in queue]==['V'+v for v in '36 07 22 08 31 03 12 19 02 23 24'.split()]
 exceptions=collect('select * from unmatched')
 assert len(exceptions)==1 and exceptions[0]['visit_id']=='V99'
 assert rows[14]['latest_event']==10 and rows[11]['latest_event']==None and rows[6]['latest_event']==5
 db.execute('BEGIN')
 db.execute("insert into visit values ('V37',4,'2026-12-11',1)")
 assert db.execute("select action from decisions where visit_id='V37'").fetchone()[0]=='Review'
 db.execute("update snapshot set as_of='2026-12-11'")
 assert db.execute("select action from decisions where visit_id='V12'").fetchone()[0]=='Complete'
 db.execute('update visit set confirmed=0')
 assert db.execute("select count(*) from brand_summary where share_of_due_pct is null").fetchone()[0]==6
 db.rollback()
 assert collect('select * from decisions order by visit_id')==rows
 def output(n,records):
  f=io.StringIO();w=csv.DictWriter(f,fieldnames=list(records[0]),lineterminator='\n');w.writeheader();w.writerows(records)
  if '--verify' in sys.argv:assert (root/n).read_text()==f.getvalue(),n
  else:(root/n).write_text(f.getvalue())
 output('creator-visits.csv',rows);output('brands.csv',brands);output('unmatched.csv',exceptions);output('queue.csv',queue)
 print('SQLite | 36/36 decisions matched, 6 brands, 1 unmatched event excluded')
 print('11 follow up | 14 complete | 7 wait | 4 review | oldest V36 (21 days)')
 print('Day 6/7/8, tie-break, retraction, cut-off, future visit, zero denominator and rollback passed')
 return rows,brands,queue
if __name__=='__main__':
 sys.argv.append('--verify')
 get()
