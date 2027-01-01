"""upper timing case and camshaft adjuster of the S52 after photo 6 (seen from below, camera on four bolt lugs) and photo 2 (the head's front rim). Engine coordinates."""
import sys,os;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','work']
import numpy as np,trimesh
from sdfkit import *
from pan5 import tocar
CQ,CH=61.5,342.3;UB,UF,TOP=283.8,294.5,351.4
RIM=[(-137,360),(-137.5,340),(-130,333),(-122,331),(-104.5,295.5),(-92,294),(-60,289.5),(-46,294.5),(-3,294.5),(0,284),(5,282.6),(10,284),(14,293.5),(54,293.5),(62,290),(70,293),(90,294),(112,304),(124,308),(146,334),(158,340),(164,352),(164,360)]
LUG=[(-128,343),(-97,304),(-54,295),(5,290.5),(62,297),(115.9,313)]
PLUG=[(-84,327),(-48.5,325)]
JOG=[(0,300),(-34,300),(-16,302),(4,311),(12,320),(22,323.5),(60,324),(84,321),(100,312),(114,300),(122,290),(122,280),(0,280)]      # (q,u) plan of the sealing face
def C(u0,r,L,q=CQ,h=CH,r2=None,n=128):return M.Manifold.cylinder(L,r,r2 or r,n).rotate((0,90,0)).translate((u0,q,h))
def case(h=.8):
    P,lo,n=grid((UB-3,-141,279),(302,168,TOP+3),h);u,q,z=P[...,0],P[...,1],P[...,2];Q2,Z2=q[0],z[0];B=lambda f:np.broadcast_to(f.astype('f4'),u.shape)
    d=B(inpoly(Q2,Z2,RIM));A=smax(smax(d,UB-u,.7),u-UF,1.6)
    for a,b in LUG:A=smin(A,smax(np.hypot(q-a,z-b)-9.6,np.maximum(UB-u,u-UF-.9),1.),3.)
    A=smin(A,seg(P,(290,-15,322),(299.5,-15,322),8.2,7.2),2.)
    for a,b in PLUG:A=smin(A,smax(np.hypot(q-a,z-b)-17.,np.maximum(290-u,u-UF-1.2),1.),3.)
    I=smax(d+9.5,u-289.6,2.5);I=np.maximum(I,-9e2)
    for a,b in PLUG:I=smax(I,-(np.hypot(q-a,z-b)-14.5),2.)
    I=smax(I,-(np.hypot(q-CQ,z-CH)-47.),2.)                                                        # thick round the adjuster's seat
    for a,b in LUG:I=smax(I,-(np.hypot(q-a,z-b)-8.6),2.)
    A=smax(A,-np.maximum(I,z-(TOP-6)),.8)                                                          # wide top face for the cover's gasket
    A=np.maximum(A,z-TOP)
    k=man(polish(mesh(A,lo,h,n),A,lo,h,n))-C(270,34.3,40)
    for a,b in LUG:k=k-C(270,3.4 if (a,b) in((62,297),(-128,343)) else 4.25,40,a,b,n=32)
    for a,b in((-128,343),(148.4,345.4)):k=k-C(270,5.65,17.6,a,b,n=40)-C(270,3.4,40,a,b,n=32)
    for a,b in PLUG:k=k-C(270,10.6,40,a,b,n=48)
    # groove of the cover's gasket in the top face
    return big(unman(k))
def unit(arm,h=.75):
    P,lo,n=grid((UF-2.5,-48,284),(342,156,TOP+3),h);u,q,z=P[...,0],P[...,1],P[...,2];r=np.hypot(q-CQ,z-CH)
    A=smax(r-40.4,u-321.4,2.6)                                                                       # cup
    A=smin(A,smax(np.hypot(q-57,z-326)-21.5,u-326.2,3.4),1.6)                                       # raised oval cap in its front
    A=smin(A,smax(r-46.5,u-UF-4.6,1.2),2.5)                                                       # foot
    # level web with its edge band, seen behind the cup in the photo
    B=lambda f:np.broadcast_to(f.astype('f4'),u.shape);WEB=[(-40,UF-6),(15,331),(24,333.4),(94,333.4),(108,329),(127,321),(138,316),(138,UF-6)]
    w=np.broadcast_to(inpoly(q[:,:,0],u[:,:,0],WEB).astype('f4')[...,None],u.shape);full=smax(w,np.abs(z-341)-2.,.8);hole=np.maximum(np.maximum(w+6.,q-13),np.maximum(-(np.abs(q+1.5+(u-UF)*.16)-2.),UF+2-u));full=smax(full,-hole,1.);A=smin(A,full,2.)
    A=smin(A,smax(np.maximum(w,-(w+4.2)),np.abs(z-339.5)-4.6,1.),2.)
    # sealing face at the top, running forward round the cup
    j=np.broadcast_to(inpoly(q[:,:,0],u[:,:,0],JOG).astype('f4')[...,None],u.shape);A=smin(A,smax(j,(TOP-7.5)-z,2.),4.)
    for a,b,l,rr in((37,304.5,308,6.8),(27,346,331,6.6),(92,346,331,6.6)):A=smin(A,seg(P,(UF,a,b),(l-rr,a,b),rr+.6,rr),2.5)
    for a,c in((-2,314),(14,322)):A=smin(A,np.maximum(np.maximum(np.abs(q-a-(338-z)*.25)-1.5,np.abs(z-322)-19),u-(UF+(a+38)*.62)),1.5) if 0 else A
    # bars that carry the solenoid's arm
    A=smin(A,smax(np.maximum(np.abs(u-316)-6.5,np.abs(z-327)-10.5),np.maximum(92-q,q-152),3.),3.);A=smin(A,smax(np.maximum(np.abs(u-299.5)-4.2,np.abs(z-326)-11.),np.maximum(92-q,q-152),2.),3.);A=smin(A,smax(np.maximum(np.abs(u-308)-14,np.abs(z-333)-3.),np.maximum(92-q,q-152),2.),3.)
    A=np.maximum(np.maximum(A,UF+.25-u),z-TOP)
    t=polish(mesh(A,lo,h,n),A,lo,h,n);k=man(t)-C(290,34.2,25.4)
    k=k+(man(arm)-M.Manifold.cube((60,120,140)).translate((UF+.25-60,20,260)))
    k=k-C(290,34.2,25.4)
    return big(unman(k))
if __name__=='__main__':
    from pump5 import many
    import cadquery as cq
    h=float(sys.argv[1]);t=case(h);print('case',t.is_watertight,len(t.faces),t.bounds.round(1).tolist(),round(t.volume/1e3,1));t.export('work/lo_chain-housing-nose.stl')
    if not os.path.exists('work/arm_old.stl'):import shutil;shutil.copyfile('work/lo_cam-adjuster.stl','work/arm_old.stl')
    v=unit(trimesh.load('work/arm_old.stl'),h*.95);print('unit',v.is_watertight,len(v.faces),v.bounds.round(1).tolist(),round(v.volume/1e3,1),len(v.split()));v.export('work/lo_cam-adjuster.stl')
    # screw plugs, stud nuts, bolts of the adjuster from behind
    X=[]
    for a,b in PLUG:
        w=cq.Workplane('YZ',origin=(UF+1.3,a,b));o=w.circle(14.6).extrude(2.2).faces('>X').workplane().circle(13.2).extrude(1.2).faces('>X').workplane().polygon(6,20.8).extrude(8.6).faces('>X').chamfer(.8).union(cq.Workplane('YZ',origin=(287.,a,b)).circle(10.5).extrude(14.5)).cut(cq.Workplane('YZ',origin=(286,a,b)).circle(7).extrude(12));X.append(o)
    many(X,'upper-timing-case-plugs',9000);X=[]
    for a,b in LUG:
        bolt=(a,b) in((62,297),(-128,343));w=cq.Workplane('YZ',origin=(UF+.95,a,b));o=w.circle(7.5 if bolt else 8.6).extrude(1.5).faces('>X').workplane().polygon(6,11.5 if bolt else 14.6).extrude(5.6 if bolt else 6.6).faces('>X').chamfer(.5);o=o.cut(cq.Workplane('YZ',origin=(280,a,b)).circle(3.98).extrude(40)) if not bolt else o.union(cq.Workplane('YZ',origin=(264,a,b)).circle(3.).extrude(33));X.append(o)
    many(X,'upper-timing-case-nuts',9000)
    def lo(n):
        from ef2 import W,Fw,Q,H;f=f'work/n45/{n}.stl';m=trimesh.load(f);m.vertices=(m.vertices-W(0.,0,0))@np.c_[Fw,Q,H];m.invert() if m.volume<0 else None;return m
    m=lo('cam-adjuster-cylinder');print('cyl',m.bounds.round(1).tolist());p=lo('cam-adjuster-piston');print('piston',p.bounds.round(1).tolist())
    if m.bounds[0][0]<270:
        m.vertices[:,0]+=17.;R=C(200,33.9,200);k=man(m);k=k-(M.Manifold.cube((60,200,200)).translate((283.5,-40,240))-R);m=big(unman(k));m.export('work/lo_cam-adjuster-cylinder.stl')
        p.vertices[:,0]=np.interp(p.vertices[:,0],[249,262,277.4,293.5],[249,262,295,310.6]);p.export('work/lo_cam-adjuster-piston.stl')
        for x,nm in((m,'cam-adjuster-cylinder'),(p,'cam-adjuster-piston')):print(nm,x.is_watertight,x.bounds.round(1).tolist());save(tocar(x),nm,12000,fine=30000)
    if len(sys.argv)>2:save(tocar(t),'chain-housing-nose',16000,fine=60000);save(tocar(v),'cam-adjuster',19000,fine=80000)
