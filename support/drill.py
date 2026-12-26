"""Replay fictional reporting incidents in memory. No live connections or messages."""
from contextlib import closing
import csv
from datetime import datetime, timedelta, time
from pathlib import Path
import sqlite3
import sys

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "report"
GUARD = "CREATE UNIQUE INDEX one_snapshot ON snapshot((1));"
VIEWS = {
    "creator-visits": "SELECT * FROM decisions ORDER BY visit_id",
    "queue": "SELECT * FROM work_queue ORDER BY position",
    "brands": "SELECT * FROM brand_summary ORDER BY priority,brand",
    "unmatched": "SELECT * FROM unmatched ORDER BY event_id",
}


def deadline(start, minutes=30):
    """Local Sydney wall time. Staffed weekdays only, no holiday exclusions."""
    if minutes <= 0:
        raise ValueError("A positive target is required")
    remaining = timedelta(minutes=minutes)
    current = start
    while True:
        opening = datetime.combine(current.date(), time(9))
        closing_time = opening + timedelta(hours=8)
        current = max(current, opening)
        if current.weekday() < 5 and current < closing_time:
            available = closing_time - current
            if remaining <= available:
                return current + remaining
            remaining -= available
        current = opening + timedelta(days=1)


def response(start, events, now):
    """A handover or internal note cannot stop or reset the timer."""
    if now < start:
        raise ValueError("Observation before ticket creation")
    limit = deadline(start)
    first = min((when for when, kind in events
                 if kind == "public" and start <= when <= now), default=None)
    if first is not None:
        return "Met" if first <= limit else "Missed"
    return "Overdue" if now > limit else "Pending"


def extract(db):
    tables = {}
    for name, query in VIEWS.items():
        cursor = db.execute(query)
        rows = [tuple(col[0] for col in cursor.description)]
        rows.extend(tuple("" if x is None else str(x) for x in row) for row in cursor)
        tables[name] = rows
    return tables


def reference():
    tables = {}
    for name in VIEWS:
        with (REPORT / (name + ".csv")).open(newline="", encoding="utf-8-sig") as f:
            tables[name] = list(map(tuple, csv.reader(f)))
    return tables


def decision(current, expected, confirmed=False):
    if current != expected:
        return "Hold"
    return "Ready for closure" if confirmed else "Await supervisor"


def run():
    checks = []

    def check(case, description, expected, observed):
        if expected != observed:
            raise RuntimeError(f"{case} {description}: expected {expected!r}, saw {observed!r}")
        checks.append([f"S{len(checks)+1:02}", case, description, expected, observed, "PASS"])

    sql = (REPORT / "creator.sql").read_text()
    baseline = reference()
    if sql.count(GUARD) != 1:
        raise ValueError("Fixture changed. Review the drill before injecting D01.")
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(sql)
        clean = extract(db)
        check("INC01", "Four exports match the fixed reference", True, clean == baseline)
        with closing(sqlite3.connect(":memory:")) as damaged:
            damaged.executescript(sql.replace(GUARD, ""))
            damaged.execute("INSERT INTO snapshot VALUES ('2026-12-11')")
            check("INC01", "Reporting dates", 2, damaged.execute("SELECT count(*) FROM snapshot").fetchone()[0])
            check("INC01", "Rows and distinct visits", (72, 36), damaged.execute(
                "SELECT count(*), count(DISTINCT visit_id) FROM decisions").fetchone())
            check("INC01", "Even with confirmation, reject duplicate rows", "Hold",
                  decision(extract(damaged), baseline, True))
            damaged.rollback()
            check("INC01", "Rollback restores data in disposable copy", True, extract(damaged) == baseline)
        try:
            db.execute("INSERT INTO snapshot VALUES ('2026-12-11')")
        except sqlite3.IntegrityError as error:
            check("INC01", "Protected copy blocks second date", True, "one_snapshot" in str(error))
        else:
            raise RuntimeError("A second reporting date was accepted")
        db.rollback()
        check("INC01", "Protected copy requires human review", "Await supervisor", decision(extract(db), baseline))
        check("INC01", "Hypothetical confirmation branch only", "Ready for closure", decision(extract(db), baseline, True))

        db.execute("""UPDATE visit SET visit_date=CASE visit_id WHEN 'V01' THEN '2026-12-03'
                   ELSE '2026-12-04' END WHERE visit_id IN ('V01','V02')""")
        bad = extract(db)
        check("INC02", "Brand totals fail to reveal swap", True, bad["brands"] == baseline["brands"])
        old, new = (set(r[1] for r in t["queue"][1:]) for t in (baseline, bad))
        check("INC02", "Queue sizes before and after", (11, 11), (len(old), len(new)))
        check("INC02", "Unexpectedly included", ["V01"], sorted(new-old))
        check("INC02", "Unexpectedly omitted", ["V02"], sorted(old-new))
        check("INC02", "Reject equal totals with different members", "Hold", decision(bad, baseline))
        db.rollback()
        check("INC02", "All four outputs restored", True, extract(db) == baseline)

        check("DQ01", "Unmatched events kept separate", ["V99"], [r[1] for r in clean["unmatched"][1:]])
        check("DQ01", "Unconfirmed visit with a live post", (0, 1, "Review"),
              db.execute("SELECT confirmed,published,action FROM decisions WHERE visit_id='V18'").fetchone())
        check("DQ01", "Neither exception enters the queue", [], sorted(old & {"V18","V99"}))
        check("DQ01", "Supervisor review population", 4, sum(r[-1]=="Review" for r in clean["creator-visits"][1:]))

    start = datetime(2026, 11, 6, 16, 50)
    due = datetime(2026, 11, 9, 9, 20)
    late = due + timedelta(minutes=1)
    notes = [(start, "internal"), (start + timedelta(minutes=5), "handover")]
    check("SLA", "Friday to Monday", due, deadline(start))
    check("SLA", "Internal note and handover only", "Pending", response(start, notes, due))
    check("SLA", "First public response on deadline", "Met", response(start, notes+[(due,"public")], late))
    check("SLA", "First public response one minute late", "Missed", response(start, notes+[(late,"public")], late))
    check("SLA", "No reply after deadline", "Overdue", response(start, notes, late))
    check("SLA", "Weekend intake", due.replace(minute=30), deadline(start + timedelta(days=1)))
    check("SLA", "Exactly at shift close", start.replace(hour=17,minute=0), deadline(start.replace(minute=30)))
    return checks


if __name__ == "__main__":
    results = run()
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["Check","Case","Scenario","Expected","Observed","Result"])
    out.writerows(results)
