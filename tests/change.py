"""Run CR01 in memory. Check the baseline independently and export evidence."""
from pathlib import Path
import csv,sqlite3
root=Path(__file__).resolve().parents[1]
db=sqlite3.connect(':memory:')
db.executescript((root/'report/creator.sql').read_text())
def rows(sql):
    return db.execute(sql).fetchall()
def extract():
    return [rows(f'select * from {table} order by 1') for table in ('decisions','brand_summary','work_queue','unmatched')]
before=extract()
db.executescript((root/'change/compare.sql').read_text())
log=[]
def check(case,expected,observed):
    log.append([f'C{len(log)+1:02}',case,expected,observed,'PASS' if expected==observed else 'FAIL'])
    if observed!=expected:
        raise AssertionError(log[-1])
check('Day seven matches every official visit',rows('select visit_id,action from decisions order by 1'),rows('select visit_id,outcome from cr01 where days=7 order by 1'))
check('One decision per visit per option',[(5,36,36),(7,36,36)],rows('select days,count(*),count(distinct visit_id) from cr01 group by days order by days'))
check('Due, complete, wait, review',[(5,13,14,5,4),(7,11,14,7,4)],rows("""select days,sum(outcome='Follow up'),sum(outcome='Complete'),sum(outcome='Wait'),sum(outcome='Review') from cr01 group by days order by days"""))
delta=rows('select * from cr01_delta order by visit_id')
check('Entire change set',[('V01','Cedar',6,'Wait','Follow up'),('V29','Marlow',6,'Wait','Follow up')],delta)
check('Brand allocation by volume',[('Kite',4),('Cedar',3),('Harbour',3),('Vale',2),('Marlow',1),('Juniper',0)],rows("""select brand,sum(outcome='Follow up') from cr01 where days=5 group by brand order by 2 desc,1"""))
check('Oldest first stays the same',[('V36',21)],rows("select visit_id,age_days from cr01 where days=5 and outcome='Follow up' order by age_days desc, visit_id limit 1"))
check('Orphan remains outside the queue',[],rows("select * from cr01 where visit_id='V99'"))
db.execute('savepoint probes')
for age,outcomes in [(4,('Wait','Wait')),(5,('Follow up','Wait')),(6,('Follow up','Wait')),(7,('Follow up','Follow up'))]:
    db.execute("update visit set visit_date=date('2026-12-10',?) where visit_id='V01'",(f'-{age} days',))
    check(f'Age {age} at thresholds 5 and 7',outcomes,tuple(r[0] for r in rows("select outcome from cr01 where visit_id='V01' order by days")))
db.execute("update visit set visit_date='2026-12-05' where visit_id='V01'")
db.execute("insert into post_event values(24,'V01','2026-12-10 09:00','live')")
def probe():
    return tuple(r[0] for r in rows("select outcome from cr01 where visit_id='V01' order by days"))
check('Live day five',('Complete','Complete'),probe())
db.execute("update visit set confirmed=0 where visit_id='V01'")
check('Unconfirmed overrides live',('Review','Review'),probe())
db.execute("update visit set confirmed=1 where visit_id='V01'")
db.execute("insert into post_event values(25,'V01','2026-12-10 09:00','removed')")
check('Removal at same time wins by ID',('Follow up','Wait'),probe())
db.execute("insert into post_event values(26,'V01','2026-12-11 00:00','live')")
check('Next midnight excluded',('Follow up','Wait'),probe())
for date in [None,'2026-12-11']:
    db.execute("update visit set visit_date=? where visit_id='V01'",(date,))
    check('Missing date' if date is None else 'Future date',('Review','Review'),probe())
db.execute('rollback to probes')
db.execute('release probes')
db.execute('drop view cr01_delta')
db.execute('drop view cr01')
check('Restore all four official outputs',True,before==extract())
db.close()
for name,header,data in [('change',['Test','Check','Expected','Observed','Result'],log),('delta',['Visit','Brand','Age','Baseline','Proposed'],delta)]:
    with (root/f'evidence/{name}.csv').open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(header)
        writer.writerows(data)
print(len(log),'change checks passed',delta)
