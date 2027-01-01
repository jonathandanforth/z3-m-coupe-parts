"""Print-ready pieces: oriented for the bed, split where longer than 256 mm, grille mesh at full resolution."""
import cadquery as cq,parts as p,parts2 as q,manifold3d as mf,numpy as np,trimesh,os,sys
from parts import box
os.makedirs('print',exist_ok=True)
def save(b,n,rot=None):
    if rot: 
        for ax,a in rot: b=b.rotate((0,0,0),ax,a)
    v=b.val().BoundingBox(); b=b.translate((-v.xmin,-v.ymin,-v.zmin)); cq.exporters.export(b,f'print/{n}.stl',tolerance=.03,angularTolerance=.12); print(n,[round(x,1) for x in(v.xlen,v.ylen,v.zlen)],flush=True)
X,Y,Z=(1,0,0),(0,1,0),(0,0,1)
def vent(): save(p.vent(),'cabin-air-outlet',[(X,0)]); save(p.vent_flap(),'cabin-air-outlet-flap-print-4')
def speaker():
    b=p.speaker(mesh=True)
    for side in('left','right'):
        c=b if side=='left' else cq.Workplane(b.val().mirror('YZ'))
        c=c.rotate((0,0,0),X,180); v=c.val().BoundingBox(); c=c.translate((0,0,-v.zmin)); cq.exporters.export(c,'print/_t.stl',tolerance=.03,angularTolerance=.12)
        t=trimesh.load('print/_t.stl'); m=mf.Manifold(mf.Mesh(t.vertices.astype(np.float32),t.faces.astype(np.uint32)))
        g=p.spk_wire(-4).val() if False else None
        from shapely.geometry import Polygon,Point
        # mesh field: openings 1.5 mm on a 2.3 mm grid at 45 degrees, only through the thin face layer; full depth behind the speaker openings
        w=[(v.X,v.Y) for v in p.spk_wire(-5).val().Vertices()] if hasattr(p.spk_wire(-5).val(),'Vertices') else None
        poly=Polygon(w); s=1.5; pit=2.3; pts=[]
        xs=np.arange(-40,260,pit/2**.5)
        cs=[]
        for i in range(-150,200):
            for j in range(-150,200):
                x=(i-j)*pit/2**.5; y=(i+j)*pit/2**.5
                if poly.contains(Point(x,y)): 
                    r=s/2**.5; X0=x if side=='left' else -x
                    cs.append(np.array([[X0+r,-y],[X0,-y+r],[X0-r,-y],[X0,-y-r]])*p.S)
        cs=mf.CrossSection([c if (c[1]-c[0])[0]*(c[2]-c[0])[1]-(c[1]-c[0])[1]*(c[2]-c[0])[0]>0 else c[::-1] for c in cs])
        m2=m-cs.extrude(1.25).translate([0,0,-.02]); me=m2.to_mesh(); tt=trimesh.Trimesh(me.vert_properties[:,:3],me.tri_verts); tt.apply_translation(-tt.bounds[0]); tt.export(f'print/door-speaker-cover-{side}.stl'); print('speaker',side,tt.is_watertight,len(tt.faces),tt.extents.round(1),flush=True)
    os.remove('print/_t.stl')
def support():
    b=p.support(); save(b,'front-bumper-side-support-a'); save(cq.Workplane(b.val().mirror('YZ')),'front-bumper-side-support-b')
def plate():
    b=p.plate(); c=[0,186,372,556]
    for i in range(3): save(b.intersect(box(c[i],-10,-100,c[i+1],300,100)),f'front-plate-base-{i+1}-of-3',[(X,90)])
def strip():
    b=p.strip()
    for side in 'ab':
        c=b if side=='a' else cq.Workplane(b.val().mirror('YZ'))
        for i in range(3): save(c.intersect(box(-100,i*229.4,-50,100,(i+1)*229.4,50)),f'inner-sill-strip-{side}-{i+1}-of-3',[])
def column(): save(q.column(),'steering-column-cover-lower',[(X,90)])
def tray():
    d=q.tray_deck(); w=q.tray_wing(); b=q.tray_basin()
    ys=[195,384,577]
    for i,(a,e) in enumerate(((195,386),(386,580))): save(d.intersect(box(-10,a,-200,400,e,100)).intersect(box(-10,0,-200,161,700,100)),f'tool-tray-deck-{i+1}a',[(X,180)]); save(d.intersect(box(161,a,-200,400,e,100)),f'tool-tray-deck-{i+1}b',[(X,180)])
    for i,(a,e) in enumerate(((-10,190),(190,385),(385,580))): save(w.intersect(box(200,a,-200,600,e,100)),f'tool-tray-side-{i+1}',[(X,180)])
    save(b.intersect(box(-10,-10,-200,203,300,100)),'tool-tray-well-1'); save(b.intersect(box(203,-10,-200,500,300,100)),'tool-tray-well-2')
for n in sys.argv[1:]: globals()[n]()
