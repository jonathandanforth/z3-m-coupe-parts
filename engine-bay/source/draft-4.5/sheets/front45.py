"""4.5, top of the radiator after the straight-down photo of a clean S52 M Coupe, checked with the scan of this car and a third photo:
straight aluminum top plate with two barred windows, white plastic bar with a spring clip at each end, rubber seal with five clips, condenser mounts"""
import sys,os;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','project/w/s2'];os.chdir('project/w/cad3')
from hlp import *
import trimesh,manifold3d as M
from sdfkit import man,unman,decimate
N='work/n45/'
XC=1.;W=263.;BX=283.
def yz_(pr,x0,x1):return cq.Workplane('YZ',origin=(x0,0,0)).polyline(pr).close().extrude(x1-x0)
def bx(a,b,c,d,e,f,r=0,w=None):
    q=cq.Workplane('XY').box(b-a,d-c,f-e,centered=False).translate((a,c,e));return q.edges(w).fillet(r) if r and w else q.edges().fillet(r) if r else q
def cy(p,r,h,ax='Z'):return cq.Workplane('XY').circle(r).extrude(h).translate(p)
def tight(v,t,a):
    """tessellate a CAD solid into closed bodies"""
    R=[]
    for q in v.Solids():
        p,f=q.tessellate(t,a);m=trimesh.Trimesh([(c.x,c.y,c.z) for c in p],f,process=False);m.merge_vertices(digits_vertex=4);m.update_faces(m.nondegenerate_faces(height=1e-7));m.remove_unreferenced_vertices()
        if not m.is_watertight:
            try:g=man(m);m=unman(g) if g.status()==M.Error.NoError else m
            except Exception:
                for t2,a2 in((t*.7,a*.8),(t*1.4,a*1.1),(t*.45,a*.6),(t*2,a*1.3)):
                    q.mesh(t2,a2) if 0 else None
                    q2=q.copy();p,f=q2.tessellate(t2,a2);m=trimesh.Trimesh([(c.x,c.y,c.z) for c in p],f,process=False);m.merge_vertices(digits_vertex=4);m.update_faces(m.nondegenerate_faces(height=1e-7));m.remove_unreferenced_vertices()
                    if m.is_watertight:break
                else:
                    import pymeshlab as pl
                    ms=pl.MeshSet();ms.add_mesh(pl.Mesh(m.vertices,m.faces));ms.meshing_repair_non_manifold_edges();ms.meshing_close_holes(maxholesize=60);k=ms.current_mesh();m=trimesh.Trimesh(k.vertex_matrix(),k.face_matrix(),process=False);print('   repaired',m.is_watertight)
        R.append(m)
    return trimesh.util.concatenate(R)
def out(n,w,tol=.05,ang=.22,fine=None):
    v=w.val() if len(w.vals())==1 else cq.Compound.makeCompound(w.vals());cq.exporters.export(cq.Workplane(obj=v),N+'step/'+n+'.step',opt={'write_pcurves':False})
    for t,a,d in((tol,ang,''),(tol/2.5,ang/1.7,'fine/')):m=tight(v,t,a);m.export(N+d+n+'.stl');m=trimesh.load(N+d+n+'.stl')
    print(n,len(m.faces),m.is_watertight,m.bounds.round(1).tolist(),round(m.volume/1e3,2),v.isValid())
# ---- top plate: flat, a fold, then a stretch that falls to the front edge
T=1.4
def plate():
    U=[(-364.6,690),(-364.6,712.6),(-366.6,714.8),(-396.5,717.6),(-406.6,713.6),(-408.4,711.4),(-408.4,690)]
    a=cq.Workplane('YZ',origin=(XC-W,0,0)).polyline([(y,z) for y,z in U]).close().extrude(2*W);a=a.edges('|X').edges('>Z or <Y').fillet(1.4) if 0 else a
    inn=[(y+(T if y<-380 else -T),z) if z<713 and y not in(-396.5,) else (y,z-T) for y,z in U];inn=[(-366,680),(-366,712),(-367.4,713.3),(-396.4,716.1),(-405.8,712.4),(-407,710.8),(-407,680)]
    b=cq.Workplane('YZ',origin=(XC-W+T,0,0)).polyline(inn).close().extrude(2*W-2*T);a=a.cut(b)
    for x in(-162.,162.):                                            # window with bars
        c=cy((XC+x,-387.6,690),5.8,40);a=a.cut(c)
        z=714.4
        for k in(-1,0,1):a=a.union(bx(XC+x+k*3.3-.75,XC+x+k*3.3+.75,-394.6,-380.6,z,z+1.2))
        ring=cy((XC+x,-387.6,714.2),7.2,1.1).cut(cy((XC+x,-387.6,700),5.8,40));a=a.union(ring)
    # end cheeks with two slots for the prongs of the spring clip
    for s in(-1,1):
        for y in(-388.4,-398.2):a=a.cut(bx(*sorted((XC+s*(W-8.5),XC+s*(W+2))),y-1.9,y+1.9,707,730))
    return a
def bars():
    """white plastic bar at each end of the plate, narrower at the rear, with a nub that the clip snaps over"""
    o=[]
    for s in(-1,1):
        x=XC*0+s*BX;w=cq.Workplane('XY',origin=(0,0,690)).polyline([(x-4.6,-359.6),(x+4.6,-359.6),(x+5.6,-380),(x+6.4,-428.6),(x-6.4,-428.6),(x-5.6,-380)]).close().extrude(15.5).edges('|Z').fillet(2.4).edges('>Z').fillet(1.6)
        nub=bx(x-4.1,x+4.1,-398.6,-388.4,703,709.4,1.1);o.append(w.union(nub))
    return cq.Workplane(obj=cq.Compound.makeCompound([q.val() for q in o])),o
def clips():
    """bright spring clip: lies over the bar and hooks into the end of the plate with two prongs"""
    o=[]
    for s in(-1,1):
        m=lambda a,b:tuple(sorted((s*a,s*b)));t=1.
        c=bx(*m(BX+8.,W-1.5),-407.6,-378.4,705.7,705.7+t)
        for y in(-378.4,-407.6+t):c=c.union(bx(*m(BX+8.,BX-8.4),y-t,y,698.5,705.7+t))          # side lips
        c=c.union(bx(*m(BX+8.+t,BX+8.),-407.6,-378.4,694,705.7+t)).union(bx(*m(BX+8.+t,BX+5.2),-407.6,-378.4,694,695))
        c=c.cut(bx(*m(BX+5.,BX-5.),-399.6,-387.4,690,720))                                       # window for the nub
        c=c.union(bx(*m(W-1.5+t,W-1.5),-407.6+3,-378.4-3,705.7,714.5))                               # step up beside the plate
        for y in(-388.4,-398.2):c=c.union(bx(*m(W-1.5+t,W-7.5),y-1.5,y+1.5,713.6,714.5)).union(bx(*m(W-6.5,W-7.5),y-1.5,y+1.5,710.4,714.5))
        c=c.cut(bx(*m(W+4.5,W+12.),-386.,-383.,700,712)).cut(bx(*m(W+4.5,W+12.),-403.,-400.,700,712));o.append(c)
    return cq.Workplane(obj=cq.Compound.makeCompound([q.val() for q in o])),o
TAB=(254,153.5,31.7,-107.5,-249.5)
def seal():
    """rubber seal in front of the radiator: 17 mm wide lip with two beads, five clips that hook into the notches of the front panel"""
    P=[(-408.8,694),(-408.8,711.6),(-410.4,714.6),(-413.2,716.2),(-416,716.),(-417.6,714.6),(-419,715.2),(-421.6,714.4),(-424,711.6),(-425.2,706.5),(-424.8,700),(-422.6,696.4),(-419,694)]
    I=[(-411.2,690),(-411.2,711),(-412.4,712.8),(-414.4,713.6),(-416,713.3),(-417.6,712.),(-419.4,712.3),(-420.8,711.8),(-422,710),(-422.9,706.3),(-422.5,701),(-421,698),(-418,696.2),(-416,690)]
    a=cq.Workplane('YZ',origin=(-272,0,0)).polyline(P).close().extrude(544).cut(cq.Workplane('YZ',origin=(-273,0,0)).polyline(I).close().extrude(546))
    for x in TAB:
        b=cq.Workplane('XY',origin=(0,0,690.2)).polyline([(x-6.2,-420),(x-7.6,-436.6),(x+7.6,-436.6),(x+6.2,-420)]).close().extrude(9.6).edges('|Z').fillet(1.4);b=b.edges('>Z and <Y').fillet(2.4)
        g=[bx(x-20,x+20,-434.9,-423.5,693.1,695.9)] if 0 else [];b=b.cut(*g) if g else b;a=a.union(b)
    return a
CM=(268.,-452.)
def rv(P):return cq.Workplane('XZ').polyline(P).close().revolve(360,(0,0,0),(0,1,0))
def both(f):return cq.Workplane(obj=cq.Compound.makeCompound([f.val().moved(cq.Location(cq.Vector(s*CM[0],CM[1],0))) for s in(-1,1)]))
def mounts():
    # rubber: visible top ring 36 mm wide, shallow dish in the middle where the sleeve sits
    g=rv([(5.6,674.6),(8.6,674.6),(9.2,679),(11.6,688),(12.2,692.7),(17.4,692.7),(18.2,693.5),(18.2,699.4),(16.8,701.6),(12.4,702.4),(11.4,700.4),(5.6,700.4)])
    c=rv([(3.4,674.6),(5.5,674.6),(5.5,700.5),(10.4,700.5),(10.9,701.),(10.9,702.),(10.4,702.5),(3.4,702.5)])
    hx=cq.Workplane('XY',origin=(0,0,702.5)).circle(8.).extrude(1.5).union(cq.Workplane('XY',origin=(0,0,703.9)).polygon(6,11.55).extrude(5.).intersect(rv([(0,703.9),(5.9,703.9),(5.9,707.6),(4.6,708.9),(0,708.9)])))
    th=rv([(0,657.8),(.5,658.3),(2.2,663.4)]+[q for k in range(6) for q in((2.3,664+k*1.8),(3.05,664.9+k*1.8),(2.3,665.8+k*1.8-.01))]+[(2.9,675.4),(2.9,703.4),(0,703.4)])
    return both(g),both(c),both(hx.union(th))
def nuts():
    x=y=0;b=bx(-8,8,-13,9,668.6,669.5).union(bx(-8,8,-13,9,672.8,673.7)).union(bx(-8,8,-13.9,-13,668.6,673.7)).cut(cy((0,0,660),2.45,12)).cut(cy((0,0,672),4.6,4)).cut(bx(-4,4,5,10,672,675));return both(b)
if __name__=='__main__':
    w=sys.argv[1:]
    if not w or 'r' in w:
        o=man(trimesh.load('project/w/d3_44/stl/radiator.stl'));b=np.array(o.bounding_box()).round(0);print(b)
        k=o.trim_by_plane((0,0,-1),-696.5);p=plate();cq.exporters.export(p,'work/pl.stl',tolerance=.05,angularTolerance=.2);t=trimesh.load('work/pl.stl');t.merge_vertices();print('plate',t.is_watertight,len(t.faces))
        # the core below stays; its top edge ran 3 to 5 mm askew after the scan, turned straight
        q=unman(k);v=q.vertices.copy();v[:,1]+=-.0172*v[:,0];print('core y',[(x0,v[(v[:,0]>x0)&(v[:,0]<x1)][:,1].min().round(1),v[(v[:,0]>x0)&(v[:,0]<x1)][:,1].max().round(1)) for x0,x1 in((-280,-200),(200,285))])
        q=trimesh.Trimesh(v,q.faces);u=man(q)+man(t);u=max(u.decompose(),key=lambda a:a.volume());m=unman(u);[m.export(N+s+'radiator.stl') for s in('','fine/')];print('radiator',len(m.faces),m.is_watertight,m.bounds.round(1).tolist())
    if not w or 'b' in w:out('radiator-end-bars',bars()[0])
    if not w or 'c' in w:out('radiator-end-clips',clips()[0])
    if not w or 's' in w:out('radiator-foam',seal(),.04,.18)
    if not w or 'm' in w:
        for n,q in zip(('condenser-grommets','condenser-spacers','condenser-mount-screws'),mounts()):out(n,q)
        out('condenser-body-nuts',nuts())
