from more import *
import json,fast_simplification
AIRPTS=((1498,704),(1498,599),(1769,664),(1756,592))   # clip nuts, printed by more.py
ins=trimesh.load('work/w/m/Door_sound_insulation_left.stl'); ins.merge_vertices(); ins=ins.subdivide_to_size(30); ins.merge_vertices(); v_=ins.vertices.copy(); v_[:,0]-=__import__('geo').ease(v_[:,1]); v_[:,0]+=OUTB-16-.054*(v_[:,2]-400); ins.vertices=v_;   # leans with the steel
def pocket_press(t):      # the sheet lies back against the steel behind the card's map pocket (Y 974 to 1280, Z 404 to 532)
    from scipy.ndimage import minimum_filter,gaussian_filter; from scipy.interpolate import RegularGridInterpolator as RI
    for _ in range(4): e=t.edges_unique_length[t.edges_unique_inverse].reshape(-1,3).max(1); k=(e>9)&(t.triangles[:,:,1].max(1)>1085)&(t.triangles[:,:,1].min(1)<1305)&(t.triangles[:,:,2].min(1)<556); t=split(t,k)
    gy=np.arange(1080.,1302,3);gz=np.arange(396.,561,3);A,B=np.meshgrid(gy,gz,indexing='ij'); s=trimesh.load('work/w/out/door_shell.stl'); O=np.c_[np.full(A.size,600.),A.ravel()+.01,B.ravel()+.01]
    loc,ri,_=s.ray.intersects_location(O,np.tile([1.,0,0],(len(O),1)),multiple_hits=False); f=(702.3-.054*(B-470)).ravel(); h=f.copy(); h[ri]=loc[:,0]; h=np.minimum(h,f+1.).reshape(A.shape)
    P=np.c_[np.full(A.size,760.),A.ravel()+.01,B.ravel()+.01]; loc,ri,_=t.ray.intersects_location(P,np.tile([-1.,0,0],(len(P),1)),multiple_hits=False); o=np.full(A.size,np.nan); o[ri]=loc[:,0]; C=np.c_[np.ones(A.size),A.ravel()-1180,B.ravel()-470,(A.ravel()-1180)*(B.ravel()-470)]; k=~np.isnan(o); o=(C@np.linalg.lstsq(C[k],o[k],rcond=None)[0]).reshape(A.shape)      # where the sheet's outer side lies now
    d=np.maximum(gaussian_filter(minimum_filter(h,5),1.)-.5-o,0); g=RI((gy,gz),d,bounds_error=False,fill_value=None); v=t.vertices.copy(); sm=SH.sm; y,z=v[:,1],v[:,2]
    w=sm((1292-y)/14)*sm((552-z)/16); u=w*g(np.c_[np.clip(y,1080,1299),np.clip(z,396,558)]); v[:,0]+=u; t.vertices=v; print('foam pressed back, most',u.max().round(1)); return t
def split(t,k):           # halves every edge longer than 9 mm that belongs to a marked triangle, both sides alike
    L=set(); E=np.sort(t.faces[k][:,[0,1,1,2,2,0]].reshape(-1,2),1); E=np.unique(E,axis=0); E=E[np.linalg.norm(t.vertices[E[:,0]]-t.vertices[E[:,1]],axis=1)>9]
    V=list(t.vertices); mid={}
    for a,b in E: mid[(a,b)]=len(V); V.append((t.vertices[a]+t.vertices[b])/2)
    F=[]; q=lambda a,b:mid.get((min(a,b),max(a,b)))
    for a,b,c in t.faces:
        m=[q(a,b),q(b,c),q(c,a)]; n=sum(x is not None for x in m)
        if n==0: F.append((a,b,c)); continue
        if n==3: F+=[(a,m[0],m[2]),(m[0],b,m[1]),(m[2],m[1],c),(m[0],m[1],m[2])]; continue
        P=[a,b,c]
        if n==1:
            i=[x is not None for x in m].index(True); A_,B_,C_=P[i],P[(i+1)%3],P[(i+2)%3]; F+=[(A_,m[i],C_),(m[i],B_,C_)]
        else:
            i=[x is None for x in m].index(True); A_,B_,C_=P[i],P[(i+1)%3],P[(i+2)%3]; u,v=m[(i+1)%3],m[(i+2)%3]; F+=[(u,C_,v),(A_,B_,u),(A_,u,v)]
    return trimesh.Trimesh(np.array(V),np.array(F),process=False)
ins=pocket_press(ins)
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
