"""Rehearse the booking release decision. No writes outside the local evidence file."""
from pathlib import Path
from itertools import product
from datetime import date
import csv
import sqlite3

ROOT = Path(__file__).resolve().parent
checks = []


def read(file):
    with (ROOT / file).open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def check(label, expected, observed):
    if expected != observed:
        raise ValueError(f"{label} expected {expected}, got {observed}")
    checks.append([f"P{len(checks)+1:02}", label, expected, observed, "PASS"])


def permit(gates):
    return set(gates) == set(range(1, 7)) and all(value is True for value in gates.values())


def run():
    sql = (ROOT / "evidence/reconcile.sql").read_text()
    setup, changes = sql.split("-- Simulate corrections in this example only.")
    db = sqlite3.connect(":memory:")
    db.executescript(setup)

    def query(sql):
        return db.execute(sql).fetchall()

    def export():
        return query("SELECT * FROM calendar ORDER BY event_id")

    def findings():
        return dict(query("SELECT booking_id, finding FROM audit WHERE finding <> 'ok'"))

    def orphan_count():
        return query("SELECT count(*) FROM calendar LEFT JOIN bookings USING(booking_id) WHERE bookings.booking_id IS NULL")[0][0]

    def correct_move():
        return query("SELECT event_id,starts_at FROM calendar WHERE booking_id='B014'") == [('E014', '2027-02-04 12:00')]

    before = export()
    for table, file in [('calendar','calendar.csv'), ('bookings','bookings.csv')]:
        expected = sorted(tuple(row.values()) for row in read('evidence/' + file))
        check(table + ' export matches SQL', True, expected == sorted(query("SELECT * FROM " + table)))
    check("Bookings and confirmations", (24,19), query("SELECT count(*),sum(status='confirmed') FROM bookings")[0])
    check("Calendar entries",19,len(before))
    check("Exceptions by ID", {'B003':'missing','B005':'unexpected','B011':'duplicate','B014':'time mismatch','B018':'missing'},findings())
    check("Exception register", findings(), {r['booking_id']:r['finding'] for r in read('evidence/exceptions.csv')})
    check("Initial orphan count",0,orphan_count())
    tests = read("evidence/traceability.csv")
    check("Matrix coverage",7,len({r['Test'] for r in tests}))
    check("Four defects",4,len(set(r['Defect'] for r in tests)-{''}))
    check("Initial pass count",2,sum(r['Booking'] not in findings() for r in tests))
    check("T01 and T07 share D-01",['T01','T07'],[r['Test'] for r in tests if r['Defect']=='D-01'])
    check("Matrix matches first run",True,all((r['Booking'] in findings()) == (r['Baseline']=='Fail') for r in tests))
    db.executescript(changes[changes.index('BEGIN;'):changes.rindex('ROLLBACK;')])
    check("Corrected snapshot",{},findings())
    check("Snapshot passes",7,sum(r['Booking'] not in findings() for r in tests))
    check("Corrected orphan count",0,orphan_count())
    check("Move keeps E014",True,correct_move())
    db.execute("SAVEPOINT probe")
    db.execute("UPDATE calendar SET event_id='E999' WHERE booking_id='B014'")
    check("Time still matches after ID replacement",{},findings())
    check("Identity check rejects replacement",False,correct_move())
    db.execute("ROLLBACK TO probe")
    db.execute("INSERT INTO calendar VALUES('E991','B999','2027-02-01 11:00')")
    check("Unlinked event is detected separately",1,orphan_count())
    db.execute("ROLLBACK TO probe")
    db.execute("INSERT INTO calendar VALUES('E992','B011','2027-02-03 10:00')")
    check("Second copy triggers review",{'B011':'duplicate'},findings())
    db.rollback()
    check("Original events restored",True,before == export())
    db.close()

    tasks = {r['ID']:r for r in read('schedule.csv')}
    roles = {r['ID']:r for r in read('04-raci.csv')}
    check("Schedule and RACI coverage",True,set(tasks)==set(roles)=={f'W{i}' for i in range(1,9)})
    check("Base hours",36,sum(int(r['Hours']) for r in tasks.values()))
    check("All dependencies precede their task",True,all(tasks[d]['Finish'] < r['Start'] for r in tasks.values() for d in r['Dependencies'].split()))
    check("Weekday bounds",True,all(date.fromisoformat(r[k]).weekday()<5 and r['Start']<=r['Finish'] for r in tasks.values() for k in ('Start','Finish')))
    check("One accountable owner and at least one worker",True,all(list(r.values()).count('A')==1 and 'R' in r.values() for r in roles.values()))
    raid=read("03-raid.csv")
    check("RAID linked to known tasks and owners",True,all(r['Work'] in tasks and r['Owner'] in roles[r['Work']] for r in raid))
    check("RAID categories",4,len({r['Type'] for r in raid}))
    check("Only all evidence permits a hypothetical release",1,sum(permit(dict(enumerate(flags,1))) for flags in product([True,False],repeat=6)))
    check("Missing approval remains on hold",False,permit(dict.fromkeys(range(1,6),True)))
    check("Snapshot alone remains on hold",False,permit({1:True,2:False,3:False,4:False,5:False,6:False}))
    with (ROOT/'evidence/verification.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['ID','Scenario','Expected','Observed','Result'])
        writer.writerows(checks)
    print(len(checks),'local checks passed. Operational release remains on hold.')


if __name__ == '__main__':
    run()
