"""Exercise SQL edits and recovery in a disposable copy of the project."""
import subprocess,sys,shutil,tempfile,time,json
from pathlib import Path
src=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
    tmp=Path(d)
    shutil.copytree(src/'report',tmp/'report',ignore=shutil.ignore_patterns('.*'))
    shutil.copyfile(src/'refresh.py',tmp/'refresh.py')
    sql=tmp/'report'/'creator.sql'
    base=sql.read_text()
    child=subprocess.Popen([sys.executable,'-B',str(tmp/'refresh.py'),'--watch'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    def wait_for(n):
        for _ in range(100):
            files=list(tmp.glob('runs/*/totals.json'))
            if len(files)>=n: return files
            if child.poll() is not None: break
            time.sleep(.1)
        raise RuntimeError('Timed out waiting for build')
    try:
        first,=wait_for(1)
        before=first.read_bytes()
        assert json.loads(before)['due']==11
        sql.write_text('BROKEN QUERY')
        time.sleep(4)
        assert list(tmp.glob('runs/*/totals.json'))==[first] and child.poll() is None
        sql.write_text(base+"\nINSERT INTO post_event VALUES (24,'V02','2026-12-10 18:00','live');\n")
        new,=set(wait_for(2))-{first}
        assert json.loads(new.read_bytes())['due']==10 and first.read_bytes()==before
        print('PASS auto rebuild after SQL edit, invalid input held, previous project preserved')
    finally:
        child.terminate()
        log=child.communicate(timeout=8)[0]
        assert 'No new output' in log
