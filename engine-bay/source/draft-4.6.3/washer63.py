"""4.6.3: the two hoses toward the nozzles in the hood keep clear of valve cover, cowl cover and cable duct and pass the cowl panel through two holes. Their path stays a guess. Car axes, writes work/p463/car/{stl,light,step}"""
import sys,os;sys.path[:0]=['project/w/cad3']
import numpy as np
from p3_zg import WL,WR,WT,barb,elbow,rev,unit,big,compound
from p3_zr import rev as rev2
WR=np.array((-178.,466.,788.));WL=np.array((114.,474.,776.));WT=np.array((-64.,460.,764.))                                         # all three now lie under the cowl cover
an=lambda a:unit(np.array((0,-np.cos(np.radians(a)),np.sin(np.radians(a)))))
DD={id(WL):an(42),id(WR):an(45)};DT=unit(np.array((-.5,1,-.5)))
def hose():
    o=[]
    def h(a,b,s0=7,s1=7):
        a,b=np.array(a,float),np.array(b,float);d=unit(b-a);p,q=a+d*s0,b-d*s1;n=float(np.linalg.norm(q-p));return big(rev(p,d,[(3.12,0),(3.9,0),(3.9,n),(3.12,n)]))
    for p in(WL,WR):o.append(h(WT,p));o.append(h(p,p+DD[id(p)]*46,7,0))
    o.append(h(WT,WT+DT*42,7,0));return compound(o)
def tee():
    from p3_zg import fuse,rbox,cut,bore,P3
    l=[WL-WT,WR-WT,DT];b=fuse(rbox(11,9,7,2).translate(P3(WT-np.array((0,0,3.5)))),*[q for d in l for q in barb(WT,d,17)]);return big(cut(b,*[bore(WT,d) for d in l]))
def valves():return compound([big(rev2(np.array(p,float)+DD[id(p)]*37,DD[id(p)],[(0,0),(2.2,0),(3,2),(2.3,5),(2.3,9.2),(6.2,9.2),(7,10),(7,18),(6,19),(6,26),(2.3,28),(2.3,31),(3,34),(2.2,36),(0,36)])) for p in(WL,WR)])
S={'washer-hose':hose(),'washer-valves':valves(),'washer-hose-elbow-left':elbow(WL,WT-WL,tuple(DD[id(WL)])),'washer-hose-elbow-right':elbow(WR,WT-WR,tuple(DD[id(WR)])),'washer-hose-tee':tee()}
import trimesh
from cadquery import exporters,Shape
for n,s in S.items():
    w=s.val() if hasattr(s,'val') else s
    for d,t,a in(('stl',.05,.25),('light',.02,.12)):
        os.makedirs('work/p463/car/'+d,exist_ok=True);p='work/p463/car/%s/%s.stl'%(d,n);w.exportStl(p,t,a);m=trimesh.load(p);m.merge_vertices();m.export(p);print(n,d,len(m.faces),m.is_watertight,m.bounds.round(0).tolist())
    os.makedirs('work/p463/car/step',exist_ok=True);w.exportStep('work/p463/car/step/%s.step'%n)

# holes for the two hoses in the painted panel under the cowl cover
sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
from wt_ import tube
from sdfkit import man
from dec63 import closed,good
for d in('stl','light'):
    t=trimesh.load('project/w/d3/%s/cowl-panel.stl'%d);k=man(t);v=k.volume()
    for p in(WL,WR):k=k-tube(p,DD[id(p)],7,60,5.2)
    k=k-tube(WT,DT,7,50,5.2);k=max(k.decompose(),key=lambda x:x.volume());q=closed(k);q=q if len(q.faces)<=max(19400,len(t.faces)) else good(q,max(19400,len(t.faces)));q.export('work/p463/car/%s/cowl-panel.stl'%d);print('cowl-panel',d,len(t.faces),len(q.faces),q.is_watertight,'taken',round(v-k.volume()))
