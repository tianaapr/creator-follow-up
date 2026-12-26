"""Check generated files and their values independently of the Desktop engine."""
import sys, tempfile, csv, json, re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from refresh import SRC, MODEL, AUDIT, build

def check(cond,detail):
    if not cond: raise AssertionError(detail)
    print('PASS',detail)

def values(body):
    return [json.loads('['+r.replace('BLANK()','null')+']') for r in re.findall(r'\{ ([^{}\n]+) \}',body)]

def files(folder):
    return {str(f.relative_to(folder)): f.read_bytes() for f in folder.rglob('*') if f.is_file() and '.pbi' not in f.parts}

original=files(SRC)
with tempfile.TemporaryDirectory() as d:
    temp=Path(d)
    for day,expected in [('2026-12-10',[36,11,14,7,4]),('2026-12-11',[36,12,15,5,4])]:
        out=temp/day
        check(list(build(day,out).values())==expected,day+' totals')
        q=(out/MODEL/AUDIT).read_text()
        tables=json.loads((out/MODEL/'model.bim').read_text())['model']['tables']
        data={t['name']:values(t['partitions'][0]['source']['expression']) for t in tables}
        with (out/'creator-visits.csv').open() as f:
            visits=[[r['visit_id'],r['brand'],r['visit_date'] or None,int(r['confirmed']),int(r['published']),int(r['age_days']) if r['age_days'] else None,r['action']] for r in csv.DictReader(f)]
        with (out/'brands.csv').open() as f:
            brands=[[r['brand']]+[int(r[k]) for k in ('visits','due','complete','waiting','review')] for r in csv.DictReader(f)]
        check(data=={'Visits':visits,'Brands':[[b[0]] for b in brands]},day+' Power BI rows vs SQLite export')
        check(values(q)==[[v[0],v[1],v[-1]] for v in visits]+brands,day+' audit query constants')
        refs={t['name']+'.'+c['name'] for t in tables for c in t['columns']+t.get('measures',[])}
        visuals=list(out.rglob('visual.json'))
        check(len(visuals)==9 and all(set(re.findall('"queryRef": "([^"]+)"',p.read_text()))<=refs for p in visuals),day+' nine visuals')
        check(day in next(out.rglob('page.json')).read_text() and (out/'CreatorRun.pbip').is_file(),day+' dated project')
        if day.endswith('10'):
            check(all((out/f).read_bytes()==original[f] for f in ('creator-visits.csv','brands.csv','queue.csv','unmatched.csv')),'four baseline files')
            check(tables==json.loads((SRC/MODEL/'model.bim').read_text())['model']['tables'],'exact baseline table definitions')
        else:
            check([r[0] for r in visits if r[-1]=='Follow up' and r[0] in ('V01','V12','V29')]==['V01','V29'],'changed queue')
    try: build(day,out)
    except FileExistsError: check(True,'existing run protected')
    else: raise AssertionError('output replaced')
    check(files(SRC)==original,'source untouched')
