"""Publish a single Sydney business day's fictional visit queue, without editing the PBIP."""
from datetime import date, datetime
from pathlib import Path
import argparse
import csv
import os
import sqlite3
import tempfile
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
SQL = HERE.parent / 'report' / 'creator.sql'
HEADER = ['Visit', 'Brand', 'Visit date', 'Confirmed', 'Published', 'Days', 'SQL result', 'As of']


def publish(day, target):
    if date.fromisoformat(day).isoformat() != day:
        raise ValueError('Expected YYYY-MM-DD')
    db = sqlite3.connect(':memory:')
    try:
        db.executescript(SQL.read_text(encoding='utf8'))
        db.execute('UPDATE snapshot SET as_of=?', (day,))
        rows = db.execute('''SELECT visit_id, brand, visit_date, confirmed, published,
                             age_days, action, as_of FROM decisions ORDER BY visit_id''').fetchall()
        count = db.execute('SELECT count(*) FROM visit').fetchone()[0]
        if not rows or len(rows) != count or len({r[0] for r in rows}) != count:
            raise ValueError('Incomplete or duplicate visits')
    finally:
        db.close()
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=target.parent, delete=False, mode='w',
                                     newline='', encoding='utf8') as stream:
        temp = Path(stream.name)
        try:
            csv.writer(stream, lineterminator='\n').writerows([HEADER, *rows])
        except Exception:
            stream.close()
            temp.unlink()
            raise
    try:
        os.replace(temp, target)
    finally:
        temp.unlink(missing_ok=True)
    return len(rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('day', help='YYYY-MM-DD or today (requires Sydney timezone data)')
    parser.add_argument('--output', type=Path, default=Path('C:/Users/Public/Documents/CreatorOpsLab/visits.csv')
                        if os.name == 'nt' else HERE / 'runs' / 'visits.csv')
    args = parser.parse_args()
    day = datetime.now(ZoneInfo('Australia/Sydney')).date().isoformat() if args.day == 'today' else args.day
    print(day, publish(day, args.output), 'visits written to', args.output)
