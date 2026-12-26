"""Write equivalent BPMN 2.0 interchange and GitHub preview from one graph."""
from xml.etree import ElementTree as ET
from pathlib import Path
D=Path(__file__).resolve().parent
lanes=['Analyst','Support','Supervisor','Coordinator']
# id, type, name, lane, centre x/y
nodes=[
 ('Open','startEvent','Cut-off',0,148,131),
 ('Match','task','Match ID|at cut-off',0,265,131),
 ('Found','exclusiveGateway','Visit found?',0,400,131),
 ('Latest','task','Select latest|event if any',0,532,131),
 ('Valid','exclusiveGateway','Confirmed with|valid date?',0,676,131),
 ('Live','exclusiveGateway','Live post?',0,857,131),
 ('Done','endEvent','Complete',0,1060,131),
 ('Log','task','Log orphan|outside total',1,400,287),
 ('Orphan','endEvent','Excluded',1,552,287),
 ('Check','task','Hold and|verify visit',2,676,432),
 ('Held','endEvent','Review',2,505,432),
 ('Age','exclusiveGateway','Day 7 or later?',3,857,594),
 ('Wait','endEvent','Wait',3,685,594),
 ('Queue','task','Rank oldest|visit first',3,1040,594),
 ('Due','endEvent','Follow up',3,1180,594)]
edges=[('Open','Match',''),('Match','Found',''),('Found','Latest','Yes'),('Found','Log','No'),('Log','Orphan',''),('Latest','Valid',''),('Valid','Check','No'),('Check','Held',''),('Valid','Live','Yes'),('Live','Done','Yes'),('Live','Age','No'),('Age','Wait','No'),('Age','Queue','Yes'),('Queue','Due','')]
dims={'task':(120,66),'startEvent':(30,30),'endEvent':(30,30),'exclusiveGateway':(46,46)}
ns=dict(bpmn='http://www.omg.org/spec/BPMN/20100524/MODEL',bpmndi='http://www.omg.org/spec/BPMN/20100524/DI',dc='http://www.omg.org/spec/DD/20100524/DC',di='http://www.omg.org/spec/DD/20100524/DI')
for key,val in ns.items(): ET.register_namespace(key,val)
def add(parent,tag,**kwargs):
    a,b=tag.split(':') if ':' in tag else ('bpmn',tag)
    return ET.SubElement(parent,'{'+ns[a]+'}'+b,{k:str(v) for k,v in kwargs.items()})
root=ET.Element('{'+ns['bpmn']+'}definitions',id='Definitions',targetNamespace='urn:creatorops:followup')
pool=add(root,'collaboration',id='Operations')
add(pool,'participant',id='Team',processRef='Decision',name='Creator operations')
proc=add(root,'process',id='Decision',isExecutable='false')
ls=add(proc,'laneSet',id='Roles')
diagram=add(root,'bpmndi:BPMNDiagram',id='Diagram')
plane=add(diagram,'bpmndi:BPMNPlane',id='Plane',bpmnElement='Operations')
def shape(key,x,y,w,h,**kw):
    sh=add(plane,'bpmndi:BPMNShape',id=key+'_di',bpmnElement=key,**kw)
    add(sh,'dc:Bounds',x=x,y=y,width=w,height=h)
    return sh
shape('Team',0,36,1240,640,isHorizontal='true')
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 690" width="1240" height="690" role="img" aria-labelledby="t d"><title id="t">Creator follow-up at day seven</title><desc id="d">Support logs unmatched posts. Supervisors hold uncertain visits. Coordinators rank overdue visits. Live posts complete eligible visits.</desc><rect width="1240" height="690" fill="#fff"/><defs><marker id="a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7Z" fill="#405567"/></marker></defs>']
def text(x,y,msg,size=16,colour='#18344a',weight=500):
    svg.append(f'<text x="{x}" y="{y}" fill="{colour}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="middle">{msg}</text>')
text(620,24,'CREATOR OPERATIONS    /    ONE DECISION PER VISIT    /    FIXED SEVEN-DAY RULE',16,'#11675d',700)
for i,name in enumerate(lanes):
    l=add(ls,'lane',id='Role'+str(i),name=name)
    for k,_,_,row,_,_ in nodes:
        if row==i:add(l,'flowNodeRef').text=k
    top=[36,222,356,501][i]
    ht=[186,134,145,175][i]
    shape('Role'+str(i),30,top,1210,ht,isHorizontal='true')
    bg=['#edf5f8','#fcf5e9','#f7f0ee','#eaf7f3'][i]
    svg.append(f'<rect x="0" y="{top}" width="1240" height="{ht}" fill="{bg}" stroke="#bed0d5"/><rect x="0" y="{top}" width="116" height="{ht}" fill="#17374a" stroke="#81949e"/>')
    text(58,top+ht/2+5,name,15,'white',700)
centres={}
for k,kind,label,row,x,y in nodes:
    w,h=dims[kind]
    centres[k]=x,y,w//2,h//2
    el=add(proc,kind,id=k,name=label.replace('|',' '))
    for mode,col in [('incoming',1),('outgoing',0)]:
        for j,e in enumerate(edges):
            if e[col]==k:add(el,mode).text='Flow'+str(j)
    sh=shape(k,x-w//2,y-h//2,w,h)
    if kind=='task':
        svg.append(f'<rect x="{x-w//2}" y="{y-h//2}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="#156b66" stroke-width="2"/>')
        ty=y-3
    else:
        if kind=='exclusiveGateway':
            svg.append(f'<path d="M{x} {y-23}l23 23-23 23-23-23Z" stroke="#9a5417" fill="#fff8dc" stroke-width="2"/><path d="M{x-7} {y-7}l14 14m0 -14l-14 14" stroke="#9a5417" stroke-width="3"/>')
            ty=y+49 if k=='Age' else y-35-18*label.count('|')
        else:
            width=4 if kind=='endEvent' else 2
            svg.append(f'<circle cx="{x}" cy="{y}" r="14" fill="#fff" stroke="#146456" stroke-width="{width}"/>')
            ty=y+40
        add(add(sh,'bpmndi:BPMNLabel'),'dc:Bounds',x=x-46,y=ty-14,width=92,height=34)
    for z,line in enumerate(label.split('|')):text(x,ty+z*18,line,15,'#15374c',600)
for j,(a,b,label) in enumerate(edges):
    k='Flow'+str(j)
    add(proc,'sequenceFlow',id=k,sourceRef=a,targetRef=b,**({'name':label} if label else {}))
    edge=add(plane,'bpmndi:BPMNEdge',id=k+'_di',bpmnElement=k)
    x,y,w,h=centres[a]
    X,Y,W,H=centres[b]
    dx,dy=(X>x)-(X<x),(Y>y)-(Y<y)
    assert (x==X)!=(y==Y)
    x+=dx*w;y+=dy*h;X-=dx*W;Y-=dy*H
    for u,v in [(x,y),(X,Y)]:add(edge,'di:waypoint',x=u,y=v)
    svg.append(f'<path d="M{x} {y}L{X} {Y}" fill="none" stroke="#405567" stroke-width="2" marker-end="url(#a)"/>')
    if label:
        tx,ty=((X+x)//2,y-9) if dx else (x+22,y+31)
        text(tx,ty,label,14,'#455364',700)
        add(add(edge,'bpmndi:BPMNLabel'),'dc:Bounds',x=tx-14,y=ty-13,width=28,height=16)
ET.indent(root)
ET.ElementTree(root).write(D/'follow-up.bpmn',encoding='utf-8',xml_declaration=True)
(D/'follow-up.svg').write_text('\n'.join(svg+['</svg>'])+'\n')
