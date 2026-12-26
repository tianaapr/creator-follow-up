"""Rebuild the feed and validate the PBIP contract. This does not emulate Desktop."""
import csv
from collections import Counter
from datetime import date
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from feed import publish, HEADER, HERE

model_path = HERE / 'CreatorOps.SemanticModel' / 'model.bim'
before = model_path.read_bytes()
model = json.loads(before)['model']
visits = next(t for t in model['tables'] if t['name'] == 'Visits')
source = visits['partitions'][0]['source']
assert source['type'] == 'm' and 'File.Contents(' in '\n'.join(source['expression'])
assert [c['sourceColumn'] for c in visits['columns'] if 'sourceColumn' in c] == HEADER
refs = {t['name'] + '.' + c['name'] for t in model['tables']
        for kind in ('columns','measures') for c in t.get(kind, [])}
visuals = list(HERE.glob('CreatorOps.Report/definition/pages/*/visuals/*/visual.json'))
assert len(visuals) == 10
for f in visuals:
    visual = json.loads(f.read_text())['visual']
    for projection in visual['query']['queryState'].values():
        for item in projection['projections']:
            assert item['queryRef'] in refs, item
with TemporaryDirectory() as tmp:
    path = Path(tmp) / 'visits.csv'
    previous = {}
    for day, totals in [(10,[11,14,7,4]),(11,[12,15,5,4]),(10,[11,14,7,4])]:
        stamp = f'2026-12-{day}'
        assert publish(stamp,path) == 36
        assert path.read_text() == (HERE / f'day{day}.csv').read_text()
        with path.open() as stream:
            rows = list(csv.DictReader(stream))
        assert len({r['Visit'] for r in rows}) == len(rows) == 36
        assert {r['As of'] for r in rows} == {stamp}
        current = {}
        for r in rows:
            days = (date.fromisoformat(stamp)-date.fromisoformat(r['Visit date'])).days if r['Visit date'] else None
            assert r['Days'] == (str(days) if days is not None else '')
            decision = ('Review' if r['Confirmed']=='0' or days is None or days<0 else
                        'Complete' if r['Published']=='1' else 'Follow up' if days>=7 else 'Wait')
            assert decision == r['SQL result']
            current[r['Visit']] = decision
        counts = Counter(current.values())
        assert [counts[k] for k in ('Follow up','Complete','Wait','Review')] == totals
        if previous:
            assert {k for k,v in current.items() if previous[k]!=v} == {'V01','V12','V29'}
        previous = current
        print(stamp,totals)
    try:
        publish('2026-02-30',path)
        raise AssertionError('Accepted invalid day')
    except ValueError:
        assert path.read_text() == (HERE / 'day10.csv').read_text()
assert before == model_path.read_bytes()
print('PASS 10 visuals, 3 runs, invalid date protection and stable model')
