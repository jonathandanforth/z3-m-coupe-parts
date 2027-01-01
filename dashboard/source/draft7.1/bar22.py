"""Draft 7.1: bar and slot under the gauges redrawn from the bare dash photo (outline projected on the cover's own surface)."""
from surf22 import *; import shapely,manifold3d as md
from shapely.geometry import Polygon as PG, box
def M3(t): t=t.copy(); t.merge_vertices(digits_vertex=5); return md.Manifold(md.Mesh(np.asarray(t.vertices,np.float32),np.asarray(t.faces,np.uint32)))
def T3(s): q=s.to_mesh(); return trimesh.Trimesh(np.asarray(q.vert_properties)[:,:3],np.asarray(q.tri_verts))
sl=[(471.5,758.5),(413,765.5),(413.8,738.3),(471.5,714)]; SL=PG(sl).buffer(-4).buffer(4,quad_segs=10)
edge=[(236,719),(244,720.5),(249.5,722.5),(253.4,728),(258.7,739.4),(266,747.6),(277,749.2),(300,749.6),(330,749.8),(360,750),(378,749.4),(385,745.5),(388,738),(390,730),(395,727.4),(403,727),(409.5,724.5),(410,690)]
CUTP=PG([(243.5,769.5),(477.5,769.5),(477.5,706.5),(410,706.5),(410,680),(243.5,680)])
OP=PG(edge+[(236,690)]).buffer(-2.5).buffer(2.5,quad_segs=8).buffer(3,quad_segs=8).buffer(-3)
R=CUTP.buffer(.6,join_style=2).difference(OP.union(box(236,600,410,690))).difference(SL); R=max(R.geoms,key=lambda q:q.area) if R.geom_type!='Polygon' else R
R=R.intersection(box(240,705.6,480,790)).union(R.intersection(box(407.6,690,412,706))) if 0 else R.intersection(box(200,705.9,480,790)); print('patch',R.geom_type,R.bounds)
def slab(R,th=3.2):
    r=shapely.segmentize(R,1.2); V,F=trimesh.creation.triangulate_polygon(r); m=trimesh.Trimesh(np.c_[V,np.zeros(len(V))],F)
    v,f=trimesh.remesh.subdivide_to_size(m.vertices,m.faces,2.2,max_iter=14); m=trimesh.Trimesh(v,f); m.merge_vertices(); v=m.vertices[:,:2]; f=m.faces
    y=S(v); e=.05; gx=(S(v+[e,0])-S(v-[e,0]))/(2*e); gz=(S(v+[0,e])-S(v-[0,e]))/(2*e); n=np.c_[-gx,np.ones(len(v)),-gz]; n/=np.linalg.norm(n,axis=1,keepdims=True); A=np.c_[v[:,0],y,v[:,1]]; B=A-n*th
    # hold the outline's place at the back so the slot walls stay straight
    ed=np.sort(m.edges,axis=1); u,ix,ct=np.unique(ed,axis=0,return_index=True,return_counts=True); be=m.edges[ix[ct==1]]; N=len(v)
    t=trimesh.Trimesh(np.r_[A,B],np.r_[f,f[:,::-1]+N,np.c_[be[:,1],be[:,0],be[:,0]+N],np.c_[be[:,1],be[:,0]+N,be[:,1]+N]],process=False); t.invert() if t.volume<0 else 0; return t
if __name__=='__main__':
    p_=slab(R); print('slab',p_.is_watertight,p_.volume/1000)
    c=trimesh.creation.extrude_polygon(CUTP,120); v=c.vertices.copy(); c.vertices=np.c_[v[:,0],1040+v[:,2],v[:,1]]; c.invert() if c.volume<0 else 0
    old=M3(d); a=old-M3(c); extra=trimesh.creation.box(bounds=[[380,1030,690],[410,1112,724.5]]); a=a-M3(extra); n=a+M3(p_); q=n.decompose(); print(n.status(),[round(x.volume()/1000,3) for x in q],old.volume()/1000); n=max(q,key=lambda x:x.volume()); t=T3(n); t.export('work/dc71b.stl'); print('closed',t.is_watertight,n.genus(),old.genus())
    def off(R,y1,y2):
        """solid that follows the cover's surface, from y1 to y2 behind it"""
        r=shapely.segmentize(R,1.2); V,F=trimesh.creation.triangulate_polygon(r); v,f=trimesh.remesh.subdivide_to_size(np.c_[V,np.zeros(len(V))],F,2.5,max_iter=14); q=trimesh.Trimesh(v,f); q.merge_vertices(); v,f=q.vertices[:,:2],q.faces; y=S(v); N=len(v)
        ed=np.sort(q.edges,axis=1); u,ix,ct=np.unique(ed,axis=0,return_index=True,return_counts=True); be=q.edges[ix[ct==1]]
        o=trimesh.Trimesh(np.r_[np.c_[v[:,0],y+y1,v[:,1]],np.c_[v[:,0],y+y2,v[:,1]]],np.r_[f,f[:,::-1]+N,np.c_[be[:,1],be[:,0],be[:,0]+N],np.c_[be[:,1],be[:,0]+N,be[:,1]+N]],process=False); o.invert() if o.volume<0 else 0; return o
    for f in('aim_control_cover','switch_pocket_1'):
        m=trimesh.load(f'n8old/{f}.stl'); v=m.vertices; h=v[:,1]-S(v[:,[0,2]]); print(f,'old depth',np.percentile(h,[0,5,50,95,100]).round(1),'faces',len(m.faces),'cm3',round(m.volume/1000,2))
    lid=M3(off(SL.buffer(-.7),-3.5,-6.)); pk=M3(off(SL.buffer(2.),-3.9,-26.))-M3(off(SL.buffer(-.1),5.,-24.)); lid=lid+M3(off(SL.buffer(-.9).difference(SL.buffer(-2.6)),-5.9,-12.))
    pk=pk-n; lid=lid-pk-n
    for f,x in(('aim_control_cover',lid),('switch_pocket_1',pk)): x=max(x.decompose(),key=lambda q:q.volume()); m=T3(x); m.export(f'work/{f}.stl'); print(f,m.is_watertight,round(m.volume/1000,2),m.bounds.round(1).tolist(),'overlap',round((x^n).volume()/1000,3))
    cv=M3(trimesh.load(PV+'steering_column_cover_upper.stl'))
    for s in((0,0,0),(0,8,-3),(0,10,-3),(0,12,0)): x=n^cv.translate(s); print(s,round(x.volume()/1000,3),round(n.min_gap(cv.translate(s),15),1),np.round(x.bounding_box()) if x.volume()>0 else '')
