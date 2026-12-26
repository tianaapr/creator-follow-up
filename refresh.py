"""Rebuild a dated local Power BI project from the supplied fictional SQLite fixture."""
from pathlib import Path
from datetime import date
import argparse, csv, json, sqlite3, tempfile, shutil, time, hashlib

ROOT=Path(__file__).resolve().parent
SRC=ROOT/'report'
MODEL='CreatorOps.SemanticModel'
AUDIT='DAXQueries/CreatorOps-Audit.dax'

def literal(v):
    if v is None: return 'BLANK()'
    if isinstance(v,int): return str(v)
    if not isinstance(v,str) or any(ord(c)<32 for c in v): raise ValueError('Unsupported value')
    return '"'+v.replace('"','""')+'"'

def records(rows):
    return ',\n'.join('{ '+', '.join(map(literal,row))+' }' for row in rows)

def put(p,doc):
    p.write_text(json.dumps(doc,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

def audit(text,day,visits,brands):
    for start,stop,entries in [('ExpectedVisits','ActualVisits',[(r[0],r[1],r[-1]) for r in visits]),
                              ('ExpectedBrands','ActualBrands',brands)]:
        a=text.index('            {\n',text.index('VAR '+start))
        b=text.rindex('            }',a,text.index('VAR '+stop))
        text=text[:a]+'            {\n        '+records(entries).replace('\n','\n        ')+'\n'+text[b:]
    n=len(visits)
    due,done,review=[sum(r[i] for r in brands) for i in (2,3,5)]
    a=text.index('    VAR IsMatch')
    b=text.index('\nEVALUATE',a)
    body=f"""    VAR IsMatch =
        [Total visits] == {n} && DISTINCTCOUNT ( Visits[Visit] ) == {n}
        && COUNTROWS ( Brands ) == {len(brands)} && [Due now] == {due} && [Completed] == {done}
        && [To review] == {review} && [SQL differences] == 0
        && ABS ( [Completion rate] - DIVIDE ( {done}, {n} ) ) < 0.0000001
        && MissingCount == 0 && ExtraCount == 0 && BrandErrors == 0"""
    return (text[:a]+body+text[b:]).replace('10 Dec 2026',day).replace('CreatorLocal.pbip','CreatorRun.pbip')

def build(day,out,source=None):
    if date.fromisoformat(day).isoformat()!=day: raise ValueError('Use YYYY-MM-DD')
    out=Path(out).resolve()
    if out.exists() or SRC in out.parents: raise FileExistsError('Choose a fresh folder outside report/')
    db=sqlite3.connect(':memory:')
    db.executescript(source if source is not None else (SRC/'creator.sql').read_text(encoding='utf-8'))
    if db.execute('update snapshot set as_of=?',(day,)).rowcount!=1: raise ValueError('Expected one reporting date')
    visits=db.execute('select visit_id,brand,visit_date,confirmed,published,age_days,action from decisions order by visit_id').fetchall()
    brands=db.execute('select brand,visits,due,complete,waiting,review from brand_summary order by priority,brand').fetchall()
    if not visits or len({v[0] for v in visits})!=len(visits) or sum(b[1] for b in brands)!=len(visits):
        raise ValueError('Invalid visit grain or total')
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        run=Path(tmp)/'run'
        run.mkdir()
        shutil.copyfile(SRC/'CreatorLocal.pbip',run/'CreatorRun.pbip')
        for folder in (MODEL,'CreatorOps.Report'):
            shutil.copytree(SRC/folder,run/folder,ignore=shutil.ignore_patterns('.*','*.abf','*.bak','*.log'))
        modelpath=run/MODEL/'model.bim'
        doc=json.loads(modelpath.read_text(encoding='utf-8'))
        doc['name']='CreatorRun'
        for t in doc['model']['tables']:
            data={'Visits':visits,'Brands':[(b[0],) for b in brands]}[t['name']]
            src=t['partitions'][0]['source']
            head=src['expression'].split(', {\n')[0]
            if not head.startswith('DATATABLE ( '): raise ValueError('Use the original model template')
            src['expression']=head+', {\n'+records(data)+'\n} )'
        put(modelpath,doc)
        page,=(run/'CreatorOps.Report').rglob('page.json')
        data=json.loads(page.read_text(encoding='utf-8'))
        data['displayName']='Creator follow-up | '+day
        put(page,data)
        for p in (run/'CreatorOps.Report').rglob('visual.json'):
            p.write_text(p.read_text(encoding='utf-8').replace('10 Dec 2026',day),encoding='utf-8')
        q=run/MODEL/AUDIT
        q.write_text(audit(q.read_text(encoding='utf-8'),day,visits,brands),encoding='utf-8')
        for name,query in [('creator-visits','decisions order by visit_id'),('brands','brand_summary order by priority,brand'),('queue','work_queue order by position'),('unmatched','unmatched order by event_id')]:
            cur=db.execute('select * from '+query)
            with (run/(name+'.csv')).open('w',newline='',encoding='utf-8') as f:
                w=csv.writer(f,lineterminator='\n')
                w.writerow([d[0] for d in cur.description])
                w.writerows(cur)
        totals=dict(zip(['visits','due','complete','waiting','review'],[sum(b[i] for b in brands) for i in range(1,6)]))
        put(run/'totals.json',dict(as_of=day,**totals))
        run.rename(out)
    db.close()
    return totals

def watch(day,base):
    previous=None
    while True:
        try:
            sql=(SRC/'creator.sql').read_text(encoding='utf-8')
            key=hashlib.sha256(sql.encode()).hexdigest()[:12]
            if previous!=key:
                dest=base/(day+'-'+key)
                if not dest.exists(): print(build(day,dest,sql),flush=True)
                print('Project:',dest/'CreatorRun.pbip',flush=True)
                previous=key
        except (ValueError,OSError,sqlite3.Error) as err:
            print('No new output:',err,flush=True)
        time.sleep(3)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--date',default='2026-12-10')
    parser.add_argument('--out',type=Path,default=ROOT/'runs')
    parser.add_argument('--watch',action='store_true',help='Rebuild on local SQL file changes until Ctrl+C')
    args=parser.parse_args()
    if args.watch: watch(args.date,args.out)
    else: print(build(args.date,args.out/args.date))
