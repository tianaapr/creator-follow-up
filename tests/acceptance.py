"""Rehearse the acceptance criteria in memory. No third-party packages."""
from pathlib import Path
import sqlite3, csv, sys, subprocess
root=Path(__file__).resolve().parents[1]
sql=(root/'report/creator.sql').read_text()
def connect(text=sql):
    con=sqlite3.connect(':memory:')
    con.executescript(text)
    return con
db=connect()
def rows(statement):
    return db.execute(statement).fetchall()
def one(expr):
    return rows('select '+expr)[0][0]
def visit(key,col='action'):
    return db.execute('select '+col+' from decisions where visit_id=?',(key,)).fetchone()[0]
results=[]
def check(br,scenario,expected,actual):
    test=f'T{len(results)+1:02d}'
    ok=actual==expected
    results.append([f'BR{br:02d}',test,scenario,expected,actual,'PASS' if ok else 'FAIL'])
    if not ok:
        raise AssertionError(results[-1])
baseline=rows('select * from decisions order by visit_id')
check(1,'Count decisions and distinct IDs',(36,36),rows('select count(*),count(distinct visit_id) from decisions')[0])
check(1,'Find events with no visit',['V99'],[a for a, in rows('select visit_id from unmatched')])
check(1,'Retain V02 without a post',None,visit('V02','latest_event'))
check(2,'V04 two live updates count once',(1,2),rows("select count(*),max(latest_event) from decisions where visit_id='V04'")[0])
check(2,'V07 removed after publication',(5,'Follow up'),(visit('V07','latest_event'),visit('V07')))
check(2,'V15 simultaneous event IDs 9 and 10',(10,'Complete'),(visit('V15','latest_event'),visit('V15')))
check(2,'V33 23:59 included and V12 next day excluded',('Complete','Follow up'),(visit('V33'),visit('V12')))
check(3,'V18 unconfirmed even though live','Review',visit('V18'))
check(3,'V10 date missing','Review',visit('V10'))
db.execute("insert into visit values ('V37',4,'2026-12-11',1)")
check(3,'V37 future visit in temporary test','Review',visit('V37'))
db.rollback()
for key,age,outcome in [('V01',6,'Wait'),('V02',7,'Follow up'),('V03',8,'Follow up')]:
    check(4,key+' age in days and action',(age,outcome),(visit(key,'age_days'),visit(key)))
check(5,'Leading brand and backlog',('Kite',4),rows('select brand,due from brand_summary order by priority,brand')[0])
check(5,'Oldest visit and stable order for ties','36 07 22 08 31 03 12 19 02 23 24',' '.join(x[1:] for x, in rows('select visit_id from work_queue order by position')))
check(5,'Brand dense ranks',[1,2,3,3,4,4],[x for x, in rows('select priority from brand_summary order by priority')])
check(6,'Due / Complete / Wait / Review',(11,14,7,4),rows('select sum(due),sum(complete),sum(waiting),sum(review) from brand_summary')[0])
check(6,'Completion including all review visits',38.9,one("round(100.0*sum(action='Complete')/count(*),1) from decisions"))
db.execute('update visit set confirmed=0')
check(6,'Zero due gives blank shares',6,one('count(*) from brand_summary where share_of_due_pct is null'))
db.rollback()
db.execute("update snapshot set as_of='2026-12-11'")
check(7,'Next day V01 / V12 / V29',('Follow up','Complete','Follow up'),tuple(map(visit,['V01','V12','V29'])))
db.rollback()
check(7,'Rollback restores all rows',True,baseline==rows('select * from decisions order by visit_id'))
def rejected(stmt):
    try:
        db.execute(stmt)
    except sqlite3.IntegrityError:
        return True
    finally:
        db.rollback()
    return False
check(7,'Reject second reporting date',True,rejected("insert into snapshot values('2026-12-11')"))
check(7,'Reject removal of the only date',True,rejected('delete from snapshot'))
check(7,'Reject impossible date',True,rejected("update snapshot set as_of='2026-02-30'"))
check(3,'List all held visits',['V05','V10','V18','V27'],[x for x, in rows("select visit_id from decisions where action='Review' order by visit_id")])
check(5,'Juniper still needs review',(0,1),rows("select due,review from brand_summary where brand='Juniper'")[0])
check(4,'Live post wins on day seven','Complete',visit('V04'))
db.execute("insert into post_event values (24,'V02','2026-12-11 00:00','live')")
check(2,'Exclude exact next midnight','Follow up',visit('V02'))
db.rollback()
with (root/'evidence/uat.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['Requirement','Test','Scenario','Expected','Actual','SQLite result'])
    w.writerows(results)
print(len(results),'SQLite acceptance scenarios passed')
subprocess.run([sys.executable,'-B',str(root/'report/check_results.py'),'--verify'],check=True)
