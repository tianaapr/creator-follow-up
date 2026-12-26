"""Build a traceability matrix, checking issue references, tests and BPMN routes."""
import csv,re
from pathlib import Path
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parents[1]
def read(path):
    with (root/path).open() as f:return list(csv.DictReader(f))
tickets=read('change/jira-import.csv')
assert len(tickets)==8 and all(t['Parent']=='1' for t in tickets[1:])
labels=[re.search(r'\[(\w+)\]',t['Summary'])[1] for t in tickets]
assert labels==['EP01','US01','US02','US03','D01','U05','CR01','QA01']
xml=ET.parse(root/'change/follow-up.bpmn')
ns='{http://www.omg.org/spec/BPMN/20100524/MODEL}'
items=xml.findall('.//'+ns+'flowNodeRef')
names={x.text for x in items}
assert len(names)==len(items)==15 and len(xml.findall('.//'+ns+'lane'))==4
edges=xml.findall('.//'+ns+'sequenceFlow')
assert len(edges)==14 and len(xml.findall('.//{*}BPMNEdge'))==14
def walk(key,path):
    assert key not in path
    out=[e for e in edges if e.get('sourceRef')==key]
    node=xml.find(f".//*[@id='{key}']")
    if node.tag==ns+'exclusiveGateway':assert sorted(x.get('name') for x in out)==['No','Yes']
    for edge in out:walk(edge.get('targetRef'),path+[key])
    if not out:
        assert node.tag==ns+'endEvent'
        ends.add(key)
    seen.add(key)
seen=set(); ends=set()
walk('Open',[])
assert seen==names and ends=={'Orphan','Done','Held','Wait','Due'}
ET.parse(root/'change/follow-up.svg')
tests=read('evidence/uat.csv')
changes=read('evidence/change.csv')
refresh=(root/'evidence/refresh.txt').read_text().splitlines()
assert [x['Test'] for x in tests]==[f'T{i:02}' for i in range(1,29)]
assert [x['Test'] for x in changes]==[f'C{i:02}' for i in range(1,19)]
assert all(x['SQLite result']=='PASS' for x in tests) and all(x['Result']=='PASS' for x in changes)
assert len(refresh)==16 and all(x.startswith('PASS') for x in refresh)
mapping=[
 ('US01','Analyst','Match','One row per visit and quarantine V99','U04','decisions / unmatched',''),
 ('US01','Analyst','Latest','Keep the last eligible update by time then ID','U01','ranked',''),
 ('US02','Supervisor','Check','Hold doubtful visits even when live','U02 U04','Review',''),
 ('US02','Coordinator','Age','Follow up from day seven inclusive','U01','decisions','CR01'),
 ('US03','Supervisor','Queue','Rank by volume and work oldest first','U03','brand_summary / work_queue','CR01'),
 ('US03','Analyst','Done','Count all visits in the completion denominator','U05','brand_summary / measures','CR01'),
 ('D01','Support','Open','Reject multiple dates and replay safely','U06','snapshot','D01 fixed'),
 ('U05','Reporting','Open','Rebuild a separate dated local model','U05 U06','refresh.py / model.bim','D02 mitigated'),
 ('CR01','Operations owner','Age','Only V01 and V29 move to Follow up','QA01','change/compare.sql','Policy pending')]
rows=[]
for i,(item,owner,node,criterion,uat,target,issue) in enumerate(mapping,1):
    br=f'BR{i:02}' if i<9 else 'CR01'
    assert item in labels and node in names
    assert all(u=='QA01' or u in (root/'docs/acceptance.md').read_text() for u in uat.split())
    for t in [r for r in tests if r['Requirement']==br] if i<=7 else changes if i==9 else [dict(Test=f'R{n:02}',Check=x[5:]) for n,x in enumerate(refresh,1)]:
        rows.append([br,"COL-"+str(labels.index(item)+1),item,owner,node,criterion,target,t['Test'],t.get('Scenario') or t['Check'],'PASS',uat,issue or 'None','Pending'])
assert len(rows)==len({r[7] for r in rows})==62
with (root/'evidence/traceability.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['Requirement','Jira key','Reference','Owner role','BPMN node','Acceptance criterion','Implementation','Test','Scenario','Technical result','Rehearsal','Change or defect','Operational approval'])
    w.writerows(rows)
print('62 checks mapped. Four lanes and five terminal outcomes reachable.')
