from more import *
import json,fast_simplification
AIRPTS=((1498,704),(1498,599),(1769,664),(1756,592))   # clip nuts, printed by more.py
ins=trimesh.load('work/w/m/Door_sound_insulation_left.stl'); ins.merge_vertices(); ins=ins.subdivide_to_size(30); ins.merge_vertices(); v_=ins.vertices.copy(); v_[:,0]-=__import__('geo').ease(v_[:,1]); v_[:,0]+=OUTB-16-.054*(v_[:,2]-400); ins.vertices=v_;   # leans with the steel
print("ins",ins.is_watertight)
M=man(ins); M=M^prism(SH.RC.buffer(-9),600,800)
hc=SH.HANDLE.buffer(4); M=M-prism(hc,600,800)-prism(Point(*map(float,pt(1278,682))).buffer(16),600,800)
for (y,z) in((float(a),float(b)) for a,b in AIRPTS): M=M-prism(box(y-13,z-13,y+13,z+13),600,800)
M=max(M.decompose(),key=lambda k:k.volume()); o=M.to_mesh(); m=trimesh.Trimesh(o.vert_properties[:,:3],o.tri_verts,process=False); m.export('work/w/out/stl/door_insulation.stl'); print(m.is_watertight,len(m.faces),m.bounds.round())
sh=trimesh.load('work/w/out/door_shell.stl'); sh.export('work/w/out/stl/door_shell.stl')
# front rubber cap: closes the front end of the window ledge, seen in both door photos
CO=[(880,775),(880,798),(882.5,804),(889,808),(939,806.5),(934,790),(918.5,757),(911,757),(910,767),(885,767.5)]     # both yellow doors with cameras solved from the steel (source/front_edge.py), the owner's scan 5 to 10 mm higher
def wedge(o): return cq.Workplane('XY',origin=(0,0,740)).polyline([(672-.24*(860-870)+o,860),(672-.24*(950-870)+o,950),(679.,950),(679.,860)]).close().extrude(90)      # inner face: X 669 in front, 655 at the rear
cap=yz(CO,640.,679.).edges('|X').fillet(1.8).intersect(wedge(0.)).cut(cq.Workplane('YZ',origin=(640,0,0)).polyline([tuple(map(float,q)) for q in CO]).close().offset2D(-1.8).extrude(60).intersect(wedge(1.8)))
cr_=[(672-.24*(y-870)-.25,y,q) for y,q in((903,803),(897,786),(893,772))]
for a_,b_ in zip(cr_,cr_[1:]): cap=cap.cut(cyl(a_,b_,.9))
cq.exporters.export(cap,'work/w/out/step/door_front_cap.step'); v,f=cap.val().tessellate(.08,.2); c=trimesh.Trimesh([p.toTuple() for p in v],f); c.export('work/w/out/stl/door_front_cap.stl')
from OCP.BRep import BRep_Builder as B; from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing,BRepBuilderAPI_MakePolygon,BRepBuilderAPI_MakeFace,BRepBuilderAPI_MakeSolid; from OCP.gp import gp_Pnt; from OCP.TopoDS import TopoDS
from OCP.StlAPI import StlAPI_Reader
def solid(m,n,tol):
    k=man(m).simplify(tol); 
    o=k.to_mesh(); t=trimesh.Trimesh(o.vert_properties[:,:3],o.tri_verts,process=False); print(n,'step triangles',len(t.faces),t.is_watertight)
    s=BRepBuilderAPI_Sewing(1e-4)
    for a in t.triangles:
        p=BRepBuilderAPI_MakePolygon(*[gp_Pnt(*map(float,q)) for q in a],True); f=BRepBuilderAPI_MakeFace(p.Wire(),True)
        if f.IsDone(): s.Add(f.Face())
    s.Perform(); q=s.SewedShape(); sd=BRepBuilderAPI_MakeSolid(TopoDS.Shell_s(q)).Solid(); sd=cq.Shape.cast(sd); print(sd.isValid(),round(sd.Volume()/1e3,1)); cq.exporters.export(W(sd),f'work/w/out/step/{n}.step')
solid(m,'door_insulation',.06)
# wiring boot: swept by hand, its root spreads to an oval over the rectangular opening
def boot(NS=122,NA=40):
    import hw; e=hw.e_; ps=np.linspace(0,1,NS); O=[];I=[]
    for s in ps:
        c=np.array(e.positionAt(s).toTuple()); t=np.array(e.tangentAt(s).toTuple()); t/=np.linalg.norm(t); u=np.array([1.,0,0]); u-=t*(u@t); u/=np.linalg.norm(u); v=np.cross(t,u); k=np.clip((s-.80)/.17,0,1); k=k*k*(3-2*k)
        for L_,r in((O,14.2+1.9*np.cos(2*np.pi*11*min(s,.82))),(I,11.4)):
            a=np.linspace(0,2*np.pi,NA,endpoint=False); ru=r*(1-k)+(12.6 if L_ is O else 9.8)*k; rv=r*(1-k)+(24. if L_ is O else 21.2)*k; L_.append(c+np.outer(ru*np.cos(a),u)+np.outer(rv*np.sin(a),v))
    V=np.r_[np.concatenate(O),np.concatenate(I)]; n=NS*NA; F=[]
    for i in range(NS-1):
        for j in range(NA):
            p,q,r_,s_=i*NA+j,i*NA+(j+1)%NA,(i+1)*NA+(j+1)%NA,(i+1)*NA+j; F+=[(p,q,r_),(p,r_,s_),(n+p,n+r_,n+q),(n+p,n+s_,n+r_)]
    for j in range(NA):
        j2=(j+1)%NA; m_=(NS-1)*NA; F+=[(j,n+j2,j2),(j,n+j,n+j2),(m_+j,m_+j2,n+m_+j2),(m_+j,n+m_+j2,n+m_+j)]
    t=trimesh.Trimesh(V,F,process=False)
    if t.volume<0:t.invert()
    return t
b=boot(); print('boot',b.is_watertight,b.bounds.round(1).tolist()); b.export('work/w/out/stl/door_loom_boot.stl'); solid(b,'door_loom_boot',.01)
